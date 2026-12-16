import logging

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.modules.livreurs.mapper import to_livreur_response
from app.modules.livreurs.repository import LivreurRepository
from app.modules.livreurs.schemas import LivreurCreate, LivreurListResponse, LivreurResponse, LivreurUpdate
from app.modules.zones.repository import ZoneRepository

logger = logging.getLogger(__name__)


class LivreurService:
    """Business logic for delivery drivers."""

    @staticmethod
    def create_livreur(db: Session, payload: LivreurCreate) -> LivreurResponse:
        if not ZoneRepository.get_by_id(db, payload.zone_assignee_id):
            raise NotFoundException(f"Zone with id={payload.zone_assignee_id} not found.")
        livreur = LivreurRepository.create(db, **payload.model_dump())
        logger.info("Created livreur id=%s (zone_id=%s)", livreur.id, livreur.zone_assignee_id)
        return to_livreur_response(livreur)

    @staticmethod
    def get_livreur(db: Session, livreur_id: int) -> LivreurResponse:
        livreur = LivreurRepository.get_by_id(db, livreur_id)
        if not livreur:
            raise NotFoundException(f"Livreur with id={livreur_id} not found.")
        return to_livreur_response(livreur)

    @staticmethod
    def list_livreurs(
        db: Session,
        page: int = 1,
        size: int = 10,
        zone_assignee_id: int | None = None,
        sort_by: str = "id",
        sort_order: str = "asc",
    ) -> LivreurListResponse:
        items, total = LivreurRepository.list_paginated(
            db,
            page=page,
            size=size,
            zone_assignee_id=zone_assignee_id,
            sort_by=sort_by,
            sort_order=sort_order,
        )
        return LivreurListResponse(
            items=[to_livreur_response(l) for l in items],
            total=total,
            page=page,
            size=size,
        )

    @staticmethod
    def update_livreur(db: Session, livreur_id: int, payload: LivreurUpdate) -> LivreurResponse:
        livreur = LivreurRepository.get_by_id(db, livreur_id)
        if not livreur:
            raise NotFoundException(f"Livreur with id={livreur_id} not found.")
        if payload.zone_assignee_id is not None:
            if not ZoneRepository.get_by_id(db, payload.zone_assignee_id):
                raise NotFoundException(f"Zone with id={payload.zone_assignee_id} not found.")
        updated = LivreurRepository.update(db, livreur, **payload.model_dump())
        logger.info("Updated livreur id=%s", updated.id)
        return to_livreur_response(updated)

    @staticmethod
    def delete_livreur(db: Session, livreur_id: int) -> None:
        livreur = LivreurRepository.get_by_id(db, livreur_id)
        if not livreur:
            raise NotFoundException(f"Livreur with id={livreur_id} not found.")
        LivreurRepository.delete(db, livreur)
        logger.info("Deleted livreur id=%s", livreur_id)
