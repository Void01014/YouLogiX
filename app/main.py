from fastapi import FastAPI

from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.core.logging import setup_logging
from app.modules.chatbot.router import router as chatbot_router
from app.modules.clients.router import router as clients_router
from app.modules.colis.router import router as colis_router
from app.modules.destinataires.router import router as destinataires_router
from app.modules.livreurs.router import router as livreurs_router
from app.modules.zones.router import router as zones_router

setup_logging()

app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0",
    description="Plateforme intégrée de gestion logistique pour YouExpress.",
)

register_exception_handlers(app)
app.include_router(zones_router)
app.include_router(clients_router)
app.include_router(destinataires_router)
app.include_router(livreurs_router)
app.include_router(colis_router)
app.include_router(chatbot_router)


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    """Simple healthcheck endpoint."""
    return {"status": "ok", "env": settings.APP_ENV}
