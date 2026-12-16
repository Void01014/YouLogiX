from sqlalchemy import asc, desc, func, select
from sqlalchemy.orm import Session

from app.modules.livreurs.models import Livreur


class LivreurRepository:
    """Data-access layer for Livreur."""

    @staticmethod
    def create(db: Session, **data: str | int) -> Livreur:
        livreur = Livreur(**data)
        db.add(livreur)
        db.commit()
        db.refresh(livreur)
        return livreur

    @staticmethod
    def get_by_id(db: Session, livreur_id: int) -> Livreur | None:
        return db.get(Livreur, livreur_id)

    @staticmethod
    def list_paginated(
        db: Session,
        page: int,
        size: int,
        zone_assignee_id: int | None = None,
        sort_by: str = "id",
        sort_order: str = "asc",
    ) -> tuple[list[Livreur], int]:
        sort_col = getattr(Livreur, sort_by, Livreur.id)
        order_fn = desc if sort_order.lower() == "desc" else asc

        count_stmt = select(func.count()).select_from(Livreur)
        stmt = select(Livreur)
        if zone_assignee_id is not None:
            count_stmt = count_stmt.where(Livreur.zone_assignee_id == zone_assignee_id)
            stmt = stmt.where(Livreur.zone_assignee_id == zone_assignee_id)

        total = db.scalar(count_stmt) or 0
        stmt = stmt.order_by(order_fn(sort_col)).offset((page - 1) * size).limit(size)
        return list(db.scalars(stmt).all()), total

    @staticmethod
    def update(db: Session, livreur: Livreur, **fields: str | int | None) -> Livreur:
        for key, value in fields.items():
            if value is not None:
                setattr(livreur, key, value)
        db.commit()
        db.refresh(livreur)
        return livreur

    @staticmethod
    def delete(db: Session, livreur: Livreur) -> None:
        db.delete(livreur)
        db.commit()
