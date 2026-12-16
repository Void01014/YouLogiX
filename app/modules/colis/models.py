from datetime import datetime, timezone
from enum import StrEnum

from sqlalchemy import DateTime, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class StatutColis(StrEnum):
    """Lifecycle statuses for a parcel."""

    CREE = "créé"
    COLLECTE = "collecté"
    EN_STOCK = "en stock"
    EN_TRANSIT = "en transit"
    LIVRE = "livré"


class PrioriteColis(StrEnum):
    """Delivery priority levels."""

    NORMALE = "normale"
    URGENTE = "urgente"
    EXPRESS = "express"


class Colis(Base):
    """Parcel tracked through YouExpress logistics operations."""

    __tablename__ = "colis"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    description: Mapped[str] = mapped_column(String(255), nullable=False)
    poids: Mapped[float] = mapped_column(Float, nullable=False)
    priorite: Mapped[str] = mapped_column(
        String(20), nullable=False, default=PrioriteColis.NORMALE.value, index=True
    )
    statut: Mapped[str] = mapped_column(
        String(30), nullable=False, default=StatutColis.CREE.value, index=True
    )
    ville_destination: Mapped[str] = mapped_column(String(100), nullable=False, index=True)

    id_livreur: Mapped[int | None] = mapped_column(
        ForeignKey("livreurs.id", ondelete="SET NULL"), nullable=True, index=True
    )
    id_client_expediteur: Mapped[int] = mapped_column(
        ForeignKey("clients_expediteurs.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    id_destinataire: Mapped[int] = mapped_column(
        ForeignKey("destinataires.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    id_zone: Mapped[int] = mapped_column(
        ForeignKey("zones.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    historique: Mapped[list["HistoriqueStatut"]] = relationship(
        back_populates="colis",
        cascade="all, delete-orphan",
        order_by="HistoriqueStatut.timestamp.asc()",
    )


class HistoriqueStatut(Base):
    """Audit trail of every parcel creation and status change."""

    __tablename__ = "historique_statuts"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    id_colis: Mapped[int] = mapped_column(
        ForeignKey("colis.id", ondelete="CASCADE"), nullable=False, index=True
    )
    ancien_statut: Mapped[str | None] = mapped_column(String(30), nullable=True)
    nouveau_statut: Mapped[str] = mapped_column(String(30), nullable=False)
    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc)
    )
    id_livreur: Mapped[int | None] = mapped_column(
        ForeignKey("livreurs.id", ondelete="SET NULL"), nullable=True
    )

    colis: Mapped[Colis] = relationship(back_populates="historique")
