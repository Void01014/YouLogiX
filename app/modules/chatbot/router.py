from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.chatbot.schemas import ChatbotAskRequest, ChatbotAskResponse
from app.modules.chatbot.service import ChatbotService

router = APIRouter(prefix="/chatbot", tags=["Chatbot Support"])


@router.post("/ask", response_model=ChatbotAskResponse)
def ask_chatbot(
    payload: ChatbotAskRequest, db: Session = Depends(get_db)
) -> ChatbotAskResponse:
    """Ask the YouExpress AI customer support chatbot a question."""
    return ChatbotService.ask(db, payload)
