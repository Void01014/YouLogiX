from sqlalchemy import asc, desc, func, select
from sqlalchemy.orm import Session

from app.modules.destinataires.models import Destinataire


class DestinataireRepository:
    """Data-access layer for Destinataire."""

    @staticmethod
    def create(db: Session, **data: str) -> Destinataire:
        destinataire = Destinataire(**data)
        db.add(destinataire)
        db.commit()
        db.refresh(destinataire)
        return destinataire

    @staticmethod
    def get_by_id(db: Session, destinataire_id: int) -> Destinataire | None:
        return db.get(Destinataire, destinataire_id)

    @staticmethod
    def get_by_email(db: Session, email: str) -> Destinataire | None:
        return db.scalar(select(Destinataire).where(Destinataire.email == email))

    @staticmethod
    def list_paginated(
        db: Session,
        page: int,
        size: int,
        sort_by: str = "id",
        sort_order: str = "asc",
    ) -> tuple[list[Destinataire], int]:
        sort_col = getattr(Destinataire, sort_by, Destinataire.id)
        order_fn = desc if sort_order.lower() == "desc" else asc
        total = db.scalar(select(func.count()).select_from(Destinataire)) or 0
        stmt = (
            select(Destinataire)
            .order_by(order_fn(sort_col))
            .offset((page - 1) * size)
            .limit(size)
        )
        return list(db.scalars(stmt).all()), total

    @staticmethod
    def update(db: Session, destinataire: Destinataire, **fields: str | None) -> Destinataire:
        for key, value in fields.items():
            if value is not None:
                setattr(destinataire, key, value)
        db.commit()
        db.refresh(destinataire)
        return destinataire

    @staticmethod
    def delete(db: Session, destinataire: Destinataire) -> None:
        db.delete(destinataire)
        db.commit()
