from sqlalchemy import asc, desc, func, select
from sqlalchemy.orm import Session

from app.modules.zones.models import Zone


class ZoneRepository:
    """Data-access layer for Zone entities (no business logic)."""

    @staticmethod
    def create(db: Session, nom: str, code_postal: str) -> Zone:
        zone = Zone(nom=nom, code_postal=code_postal)
        db.add(zone)
        db.commit()
        db.refresh(zone)
        return zone

    @staticmethod
    def get_by_id(db: Session, zone_id: int) -> Zone | None:
        return db.get(Zone, zone_id)

    @staticmethod
    def get_by_code_postal(db: Session, code_postal: str) -> Zone | None:
        stmt = select(Zone).where(Zone.code_postal == code_postal)
        return db.scalar(stmt)

    @staticmethod
    def list_paginated(
        db: Session,
        page: int,
        size: int,
        sort_by: str = "id",
        sort_order: str = "asc",
    ) -> tuple[list[Zone], int]:
        sort_column = getattr(Zone, sort_by, Zone.id)
        order_fn = desc if sort_order.lower() == "desc" else asc

        total = db.scalar(select(func.count()).select_from(Zone)) or 0
        stmt = (
            select(Zone)
            .order_by(order_fn(sort_column))
            .offset((page - 1) * size)
            .limit(size)
        )
        items = list(db.scalars(stmt).all())
        return items, total

    @staticmethod
    def update(db: Session, zone: Zone, nom: str | None = None, code_postal: str | None = None) -> Zone:
        if nom is not None:
            zone.nom = nom
        if code_postal is not None:
            zone.code_postal = code_postal
        db.commit()
        db.refresh(zone)
        return zone

    @staticmethod
    def delete(db: Session, zone: Zone) -> None:
        db.delete(zone)
        db.commit()
