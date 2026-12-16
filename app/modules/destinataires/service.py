import logging

from sqlalchemy.orm import Session

from app.core.exceptions import ConflictException, NotFoundException
from app.modules.destinataires.mapper import to_destinataire_response
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireListResponse,
    DestinataireResponse,
    DestinataireUpdate,
)

logger = logging.getLogger(__name__)


class DestinataireService:
    """Business logic for recipients."""

    @staticmethod
    def create_destinataire(db: Session, payload: DestinataireCreate) -> DestinataireResponse:
        if DestinataireRepository.get_by_email(db, payload.email):
            raise ConflictException(f"Destinataire with email '{payload.email}' already exists.")
        destinataire = DestinataireRepository.create(db, **payload.model_dump())
        logger.info("Created destinataire id=%s (%s)", destinataire.id, destinataire.email)
        return to_destinataire_response(destinataire)

    @staticmethod
    def get_destinataire(db: Session, destinataire_id: int) -> DestinataireResponse:
        destinataire = DestinataireRepository.get_by_id(db, destinataire_id)
        if not destinataire:
            raise NotFoundException(f"Destinataire with id={destinataire_id} not found.")
        return to_destinataire_response(destinataire)

    @staticmethod
    def list_destinataires(
        db: Session,
        page: int = 1,
        size: int = 10,
        sort_by: str = "id",
        sort_order: str = "asc",
    ) -> DestinataireListResponse:
        items, total = DestinataireRepository.list_paginated(
            db, page=page, size=size, sort_by=sort_by, sort_order=sort_order
        )
        return DestinataireListResponse(
            items=[to_destinataire_response(d) for d in items],
            total=total,
            page=page,
            size=size,
        )

    @staticmethod
    def update_destinataire(
        db: Session, destinataire_id: int, payload: DestinataireUpdate
    ) -> DestinataireResponse:
        destinataire = DestinataireRepository.get_by_id(db, destinataire_id)
        if not destinataire:
            raise NotFoundException(f"Destinataire with id={destinataire_id} not found.")
        if payload.email and payload.email != destinataire.email:
            if DestinataireRepository.get_by_email(db, payload.email):
                raise ConflictException(f"Destinataire with email '{payload.email}' already exists.")
        updated = DestinataireRepository.update(db, destinataire, **payload.model_dump())
        logger.info("Updated destinataire id=%s", updated.id)
        return to_destinataire_response(updated)

    @staticmethod
    def delete_destinataire(db: Session, destinataire_id: int) -> None:
        destinataire = DestinataireRepository.get_by_id(db, destinataire_id)
        if not destinataire:
            raise NotFoundException(f"Destinataire with id={destinataire_id} not found.")
        DestinataireRepository.delete(db, destinataire)
        logger.info("Deleted destinataire id=%s", destinataire_id)
