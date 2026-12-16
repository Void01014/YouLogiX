from datetime import datetime

from pydantic import BaseModel, Field

from app.modules.colis.models import PrioriteColis, StatutColis


class ColisCreate(BaseModel):
    """Schema for creating a new parcel."""

    description: str = Field(..., min_length=2, max_length=255)
    poids: float = Field(..., gt=0)
    priorite: PrioriteColis = PrioriteColis.NORMALE
    ville_destination: str = Field(..., min_length=2, max_length=100)
    id_client_expediteur: int = Field(..., gt=0)
    id_destinataire: int = Field(..., gt=0)
    id_zone: int = Field(..., gt=0)
    id_livreur: int | None = Field(default=None, gt=0)


class ColisUpdate(BaseModel):
    """Schema for editing parcel metadata (non-status fields)."""

    description: str | None = Field(default=None, min_length=2, max_length=255)
    poids: float | None = Field(default=None, gt=0)
    priorite: PrioriteColis | None = None
    ville_destination: str | None = Field(default=None, min_length=2, max_length=100)
    id_zone: int | None = Field(default=None, gt=0)


class ColisAssignLivreur(BaseModel):
    """Schema for assigning a parcel to a delivery driver."""

    id_livreur: int = Field(..., gt=0)


class ColisStatutUpdate(BaseModel):
    """Schema for updating a parcel's lifecycle status."""

    nouveau_statut: StatutColis
    id_livreur: int | None = Field(default=None, gt=0)


class HistoriqueStatutResponse(BaseModel):
    """Schema for a single status history record."""

    id: int
    id_colis: int
    ancien_statut: str | None
    nouveau_statut: str
    timestamp: datetime
    id_livreur: int | None


class ColisResponse(BaseModel):
    """Schema returned for a parcel."""

    id: int
    description: str
    poids: float
    priorite: str
    statut: str
    ville_destination: str
    id_livreur: int | None
    id_client_expediteur: int
    id_destinataire: int
    id_zone: int
    created_at: datetime


class ColisDetailResponse(ColisResponse):
    """Parcel response including its full status history."""

    historique: list[HistoriqueStatutResponse]


class ColisListResponse(BaseModel):
    """Paginated list of parcels."""

    items: list[ColisResponse]
    total: int
    page: int
    size: int
