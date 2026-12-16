from typing import Literal

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.livreurs.schemas import LivreurCreate, LivreurListResponse, LivreurResponse, LivreurUpdate
from app.modules.livreurs.service import LivreurService

router = APIRouter(prefix="/livreurs", tags=["Livreurs"])


@router.post("", response_model=LivreurResponse, status_code=status.HTTP_201_CREATED)
def create_livreur(payload: LivreurCreate, db: Session = Depends(get_db)) -> LivreurResponse:
    """Create a new delivery driver."""
    return LivreurService.create_livreur(db, payload)


@router.get("", response_model=LivreurListResponse)
def list_livreurs(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    zone_assignee_id: int | None = Query(default=None, gt=0),
    sort_by: Literal["id", "nom", "zone_assignee_id"] = Query(default="id"),
    sort_order: Literal["asc", "desc"] = Query(default="asc"),
    db: Session = Depends(get_db),
) -> LivreurListResponse:
    """List delivery drivers with optional zone filter, pagination, and sorting."""
    return LivreurService.list_livreurs(
        db,
        page=page,
        size=size,
        zone_assignee_id=zone_assignee_id,
        sort_by=sort_by,
        sort_order=sort_order,
    )


@router.get("/{livreur_id}", response_model=LivreurResponse)
def get_livreur(livreur_id: int, db: Session = Depends(get_db)) -> LivreurResponse:
    """Get a delivery driver by ID."""
    return LivreurService.get_livreur(db, livreur_id)


@router.patch("/{livreur_id}", response_model=LivreurResponse)
def update_livreur(
    livreur_id: int, payload: LivreurUpdate, db: Session = Depends(get_db)
) -> LivreurResponse:
    """Update a delivery driver."""
    return LivreurService.update_livreur(db, livreur_id, payload)


@router.delete("/{livreur_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_livreur(livreur_id: int, db: Session = Depends(get_db)) -> None:
    """Delete a delivery driver."""
    LivreurService.delete_livreur(db, livreur_id)
