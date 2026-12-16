from typing import Literal

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.colis.models import PrioriteColis, StatutColis
from app.modules.colis.schemas import (
    ColisAssignLivreur,
    ColisCreate,
    ColisDetailResponse,
    ColisListResponse,
    ColisResponse,
    ColisStatutUpdate,
    ColisUpdate,
    HistoriqueStatutResponse,
)
from app.modules.colis.service import ColisService

router = APIRouter(prefix="/colis", tags=["Colis"])


@router.post("", response_model=ColisResponse, status_code=status.HTTP_201_CREATED)
def create_colis(payload: ColisCreate, db: Session = Depends(get_db)) -> ColisResponse:
    """Create a parcel and automatically log its initial status in history."""
    return ColisService.create_colis(db, payload)


@router.get("", response_model=ColisListResponse)
def list_colis(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    statut: StatutColis | None = Query(default=None),
    id_zone: int | None = Query(default=None, gt=0),
    ville_destination: str | None = Query(default=None),
    priorite: PrioriteColis | None = Query(default=None),
    id_client_expediteur: int | None = Query(default=None, gt=0),
    id_destinataire: int | None = Query(default=None, gt=0),
    id_livreur: int | None = Query(default=None, gt=0),
    search: str | None = Query(default=None, description="Search in description or destination city"),
    sort_by: Literal["id", "poids", "statut", "priorite", "ville_destination", "created_at"] = Query(
        default="id"
    ),
    sort_order: Literal["asc", "desc"] = Query(default="desc"),
    db: Session = Depends(get_db),
) -> ColisListResponse:
    """Search, filter, sort, and paginate parcels."""
    return ColisService.list_colis(
        db,
        page=page,
        size=size,
        statut=statut.value if statut else None,
        id_zone=id_zone,
        ville_destination=ville_destination,
        priorite=priorite.value if priorite else None,
        id_client_expediteur=id_client_expediteur,
        id_destinataire=id_destinataire,
        id_livreur=id_livreur,
        search=search,
        sort_by=sort_by,
        sort_order=sort_order,
    )


@router.get("/{colis_id}", response_model=ColisDetailResponse)
def get_colis(colis_id: int, db: Session = Depends(get_db)) -> ColisDetailResponse:
    """Get parcel details including full status history."""
    return ColisService.get_colis(db, colis_id)


@router.patch("/{colis_id}", response_model=ColisResponse)
def update_colis(
    colis_id: int, payload: ColisUpdate, db: Session = Depends(get_db)
) -> ColisResponse:
    """Update parcel information."""
    return ColisService.update_colis(db, colis_id, payload)


@router.patch("/{colis_id}/assign", response_model=ColisResponse)
def assign_livreur(
    colis_id: int, payload: ColisAssignLivreur, db: Session = Depends(get_db)
) -> ColisResponse:
    """Assign a parcel to a delivery driver."""
    return ColisService.assign_livreur(db, colis_id, payload)


@router.patch("/{colis_id}/statut", response_model=ColisResponse)
def update_statut(
    colis_id: int, payload: ColisStatutUpdate, db: Session = Depends(get_db)
) -> ColisResponse:
    """Update parcel status and automatically record the transition in history."""
    return ColisService.update_statut(db, colis_id, payload)


@router.get("/{colis_id}/historique", response_model=list[HistoriqueStatutResponse])
def get_colis_historique(
    colis_id: int, db: Session = Depends(get_db)
) -> list[HistoriqueStatutResponse]:
    """Get chronological status history for a parcel."""
    return ColisService.get_historique(db, colis_id)


@router.delete("/{colis_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_colis(colis_id: int, db: Session = Depends(get_db)) -> None:
    """Delete a parcel."""
    ColisService.delete_colis(db, colis_id)
