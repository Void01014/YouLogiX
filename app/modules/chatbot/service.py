import logging

import httpx
from fastapi import status
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import AppException, NotFoundException
from app.modules.chatbot.schemas import ChatbotAskRequest, ChatbotAskResponse
from app.modules.colis.repository import ColisRepository

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = (
    "Tu es l'assistant support client de YouExpress (plateforme YouLogiX au Maroc). "
    "Réponds de manière claire, concise et polie aux clients expéditeurs et destinataires. "
    "Les statuts possibles d'un colis sont : créé, collecté, en stock, en transit, livré. "
    "Si un contexte de colis est fourni, appuie-toi dessus pour répondre."
)


class ChatbotService:
    """Service consuming the deployed LoRA-tuned Qwen LLM REST API via httpx."""

    @staticmethod
    def ask(db: Session, payload: ChatbotAskRequest) -> ChatbotAskResponse:
        context_block = ""
        if payload.colis_id is not None:
            colis = ColisRepository.get_by_id(db, payload.colis_id)
            if not colis:
                raise NotFoundException(f"Colis with id={payload.colis_id} not found.")
            context_block = (
                f"\nContexte colis #{colis.id} : statut='{colis.statut}', "
                f"ville_destination='{colis.ville_destination}', "
                f"priorité='{colis.priorite}', poids={colis.poids}kg."
            )

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT + context_block},
            {"role": "user", "content": payload.question},
        ]

        headers: dict[str, str] = {"Content-Type": "application/json"}
        if settings.LLM_API_KEY and settings.LLM_API_KEY != "EMPTY":
            headers["Authorization"] = f"Bearer {settings.LLM_API_KEY}"

        body = {
            "model": settings.LLM_MODEL,
            "messages": messages,
            "temperature": 0.3,
            "max_tokens": 350,
        }

        try:
            with httpx.Client(timeout=settings.LLM_TIMEOUT_SECONDS) as client:
                response = client.post(settings.LLM_API_URL, json=body, headers=headers)
                response.raise_for_status()
                data = response.json()
        except httpx.TimeoutException as exc:
            logger.error("LLM API timeout calling %s: %s", settings.LLM_API_URL, exc)
            raise AppException(
                "Le service chatbot met trop de temps à répondre. Veuillez réessayer.",
                status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            ) from exc
        except httpx.HTTPStatusError as exc:
            logger.error(
                "LLM API error %s from %s: %s",
                exc.response.status_code,
                settings.LLM_API_URL,
                exc.response.text,
            )
            raise AppException(
                "Le service chatbot a retourné une erreur.",
                status_code=status.HTTP_502_BAD_GATEWAY,
            ) from exc
        except httpx.RequestError as exc:
            logger.error("LLM API unreachable at %s: %s", settings.LLM_API_URL, exc)
            raise AppException(
                "Le service chatbot est actuellement indisponible.",
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            ) from exc

        answer = _extract_answer(data)
        logger.info("Chatbot answered question (colis_id=%s, model=%s)", payload.colis_id, settings.LLM_MODEL)
        return ChatbotAskResponse(
            answer=answer,
            model=settings.LLM_MODEL,
            colis_id=payload.colis_id,
        )


def _extract_answer(data: dict) -> str:
    """Extract assistant reply from OpenAI/vLLM or Ollama-style JSON response."""
    choices = data.get("choices")
    if isinstance(choices, list) and choices:
        message = choices[0].get("message") or {}
        content = message.get("content")
        if isinstance(content, str) and content.strip():
            return content.strip()

    message = data.get("message")
    if isinstance(message, dict) and isinstance(message.get("content"), str):
        return message["content"].strip()

    raise AppException(
        "Réponse invalide reçue depuis l'API du chatbot.",
        status_code=status.HTTP_502_BAD_GATEWAY,
    )
