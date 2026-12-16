from sqlalchemy import asc, desc, func, or_, select
from sqlalchemy.orm import Session, selectinload

from app.modules.colis.models import Colis, HistoriqueStatut


class ColisRepository:
    """Data-access layer for Colis and HistoriqueStatut (no business logic)."""

    @staticmethod
    def create_with_history(
        db: Session,
        colis_data: dict[str, object],
        initial_statut: str,
        id_livreur: int | None,
    ) -> Colis:
        colis = Colis(**colis_data, statut=initial_statut)
        db.add(colis)
        db.flush()

        history = HistoriqueStatut(
            id_colis=colis.id,
            ancien_statut=None,
            nouveau_statut=initial_statut,
            id_livreur=id_livreur,
        )
        db.add(history)
        db.commit()
        db.refresh(colis)
        return colis

    @staticmethod
    def get_by_id(db: Session, colis_id: int, with_history: bool = False) -> Colis | None:
        stmt = select(Colis).where(Colis.id == colis_id)
        if with_history:
            stmt = stmt.options(selectinload(Colis.historique))
        return db.scalar(stmt)

    @staticmethod
    def list_paginated(
        db: Session,
        page: int,
        size: int,
        statut: str | None = None,
        id_zone: int | None = None,
        ville_destination: str | None = None,
        priorite: str | None = None,
        id_client_expediteur: int | None = None,
        id_destinataire: int | None = None,
        id_livreur: int | None = None,
        search: str | None = None,
        sort_by: str = "id",
        sort_order: str = "desc",
    ) -> tuple[list[Colis], int]:
        filters = []
        if statut is not None:
            filters.append(Colis.statut == statut)
        if id_zone is not None:
            filters.append(Colis.id_zone == id_zone)
        if ville_destination is not None:
            filters.append(Colis.ville_destination.ilike(f"%{ville_destination}%"))
        if priorite is not None:
            filters.append(Colis.priorite == priorite)
        if id_client_expediteur is not None:
            filters.append(Colis.id_client_expediteur == id_client_expediteur)
        if id_destinataire is not None:
            filters.append(Colis.id_destinataire == id_destinataire)
        if id_livreur is not None:
            filters.append(Colis.id_livreur == id_livreur)
        if search:
            pattern = f"%{search}%"
            filters.append(
                or_(Colis.description.ilike(pattern), Colis.ville_destination.ilike(pattern))
            )

        count_stmt = select(func.count()).select_from(Colis).where(*filters)
        total = db.scalar(count_stmt) or 0

        sort_col = getattr(Colis, sort_by, Colis.id)
        order_fn = desc if sort_order.lower() == "desc" else asc
        stmt = (
            select(Colis)
            .where(*filters)
            .order_by(order_fn(sort_col))
            .offset((page - 1) * size)
            .limit(size)
        )
        return list(db.scalars(stmt).all()), total

    @staticmethod
    def update_fields(db: Session, colis: Colis, **fields: object) -> Colis:
        for key, value in fields.items():
            if value is not None:
                setattr(colis, key, value)
        db.commit()
        db.refresh(colis)
        return colis

    @staticmethod
    def update_statut_with_history(
        db: Session,
        colis: Colis,
        ancien_statut: str,
        nouveau_statut: str,
        id_livreur: int | None,
    ) -> Colis:
        colis.statut = nouveau_statut
        history = HistoriqueStatut(
            id_colis=colis.id,
            ancien_statut=ancien_statut,
            nouveau_statut=nouveau_statut,
            id_livreur=id_livreur,
        )
        db.add(history)
        db.commit()
        db.refresh(colis)
        return colis

    @staticmethod
    def get_history(db: Session, colis_id: int) -> list[HistoriqueStatut]:
        stmt = (
            select(HistoriqueStatut)
            .where(HistoriqueStatut.id_colis == colis_id)
            .order_by(HistoriqueStatut.timestamp.asc(), HistoriqueStatut.id.asc())
        )
        return list(db.scalars(stmt).all())

    @staticmethod
    def delete(db: Session, colis: Colis) -> None:
        db.delete(colis)
        db.commit()
