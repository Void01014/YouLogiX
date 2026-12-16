from typing import Literal

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireListResponse,
    DestinataireResponse,
    DestinataireUpdate,
)
from app.modules.destinataires.service import DestinataireService

router = APIRouter(prefix="/destinataires", tags=["Destinataires"])


@router.post("", response_model=DestinataireResponse, status_code=status.HTTP_201_CREATED)
def create_destinataire(
    payload: DestinataireCreate, db: Session = Depends(get_db)
) -> DestinataireResponse:
    """Create a new recipient."""
    return DestinataireService.create_destinataire(db, payload)


@router.get("", response_model=DestinataireListResponse)
def list_destinataires(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    sort_by: Literal["id", "nom", "email"] = Query(default="id"),
    sort_order: Literal["asc", "desc"] = Query(default="asc"),
    db: Session = Depends(get_db),
) -> DestinataireListResponse:
    """List recipients with pagination and sorting."""
    return DestinataireService.list_destinataires(
        db, page=page, size=size, sort_by=sort_by, sort_order=sort_order
    )


@router.get("/{destinataire_id}", response_model=DestinataireResponse)
def get_destinataire(destinataire_id: int, db: Session = Depends(get_db)) -> DestinataireResponse:
    """Get a recipient by ID."""
    return DestinataireService.get_destinataire(db, destinataire_id)


@router.patch("/{destinataire_id}", response_model=DestinataireResponse)
def update_destinataire(
    destinataire_id: int, payload: DestinataireUpdate, db: Session = Depends(get_db)
) -> DestinataireResponse:
    """Update a recipient."""
    return DestinataireService.update_destinataire(db, destinataire_id, payload)


@router.delete("/{destinataire_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_destinataire(destinataire_id: int, db: Session = Depends(get_db)) -> None:
    """Delete a recipient."""
    DestinataireService.delete_destinataire(db, destinataire_id)
