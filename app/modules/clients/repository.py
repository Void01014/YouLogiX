from sqlalchemy import asc, desc, func, select
from sqlalchemy.orm import Session

from app.modules.clients.models import ClientExpediteur


class ClientRepository:
    """Data-access layer for ClientExpediteur."""

    @staticmethod
    def create(db: Session, **data: str) -> ClientExpediteur:
        client = ClientExpediteur(**data)
        db.add(client)
        db.commit()
        db.refresh(client)
        return client

    @staticmethod
    def get_by_id(db: Session, client_id: int) -> ClientExpediteur | None:
        return db.get(ClientExpediteur, client_id)

    @staticmethod
    def get_by_email(db: Session, email: str) -> ClientExpediteur | None:
        return db.scalar(select(ClientExpediteur).where(ClientExpediteur.email == email))

    @staticmethod
    def list_paginated(
        db: Session,
        page: int,
        size: int,
        sort_by: str = "id",
        sort_order: str = "asc",
    ) -> tuple[list[ClientExpediteur], int]:
        sort_col = getattr(ClientExpediteur, sort_by, ClientExpediteur.id)
        order_fn = desc if sort_order.lower() == "desc" else asc
        total = db.scalar(select(func.count()).select_from(ClientExpediteur)) or 0
        stmt = (
            select(ClientExpediteur)
            .order_by(order_fn(sort_col))
            .offset((page - 1) * size)
            .limit(size)
        )
        return list(db.scalars(stmt).all()), total

    @staticmethod
    def update(db: Session, client: ClientExpediteur, **fields: str | None) -> ClientExpediteur:
        for key, value in fields.items():
            if value is not None:
                setattr(client, key, value)
        db.commit()
        db.refresh(client)
        return client

    @staticmethod
    def delete(db: Session, client: ClientExpediteur) -> None:
        db.delete(client)
        db.commit()
