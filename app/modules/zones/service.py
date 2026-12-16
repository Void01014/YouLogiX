import logging

from sqlalchemy.orm import Session

from app.core.exceptions import ConflictException, NotFoundException
from app.modules.zones.mapper import to_zone_response
from app.modules.zones.repository import ZoneRepository
from app.modules.zones.schemas import ZoneCreate, ZoneListResponse, ZoneResponse, ZoneUpdate

logger = logging.getLogger(__name__)


class ZoneService:
    """Business logic for managing delivery zones."""

    @staticmethod
    def create_zone(db: Session, payload: ZoneCreate) -> ZoneResponse:
        if ZoneRepository.get_by_code_postal(db, payload.code_postal):
            raise ConflictException(f"Zone with postal code '{payload.code_postal}' already exists.")

        zone = ZoneRepository.create(db, nom=payload.nom, code_postal=payload.code_postal)
        logger.info("Created zone id=%s (%s - %s)", zone.id, zone.nom, zone.code_postal)
        return to_zone_response(zone)

    @staticmethod
    def get_zone(db: Session, zone_id: int) -> ZoneResponse:
        zone = ZoneRepository.get_by_id(db, zone_id)
        if not zone:
            raise NotFoundException(f"Zone with id={zone_id} not found.")
        return to_zone_response(zone)

    @staticmethod
    def list_zones(
        db: Session,
        page: int = 1,
        size: int = 10,
        sort_by: str = "id",
        sort_order: str = "asc",
    ) -> ZoneListResponse:
        items, total = ZoneRepository.list_paginated(
            db, page=page, size=size, sort_by=sort_by, sort_order=sort_order
        )
        return ZoneListResponse(
            items=[to_zone_response(z) for z in items],
            total=total,
            page=page,
            size=size,
        )

    @staticmethod
    def update_zone(db: Session, zone_id: int, payload: ZoneUpdate) -> ZoneResponse:
        zone = ZoneRepository.get_by_id(db, zone_id)
        if not zone:
            raise NotFoundException(f"Zone with id={zone_id} not found.")

        if payload.code_postal and payload.code_postal != zone.code_postal:
            if ZoneRepository.get_by_code_postal(db, payload.code_postal):
                raise ConflictException(f"Zone with postal code '{payload.code_postal}' already exists.")

        updated = ZoneRepository.update(db, zone, nom=payload.nom, code_postal=payload.code_postal)
        logger.info("Updated zone id=%s", updated.id)
        return to_zone_response(updated)

    @staticmethod
    def delete_zone(db: Session, zone_id: int) -> None:
        zone = ZoneRepository.get_by_id(db, zone_id)
        if not zone:
            raise NotFoundException(f"Zone with id={zone_id} not found.")
        ZoneRepository.delete(db, zone)
        logger.info("Deleted zone id=%s", zone_id)
