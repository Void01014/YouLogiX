from fastapi import FastAPI

from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.core.logging import setup_logging

setup_logging()

app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0",
    description="Plateforme intégrée de gestion logistique pour YouExpress.",
)

register_exception_handlers(app)


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    """Simple healthcheck endpoint."""
    return {"status": "ok", "env": settings.APP_ENV}
