from typing import Literal

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.zones.schemas import ZoneCreate, ZoneListResponse, ZoneResponse, ZoneUpdate
from app.modules.zones.service import ZoneService

router = APIRouter(prefix="/zones", tags=["Zones"])


@router.post("", response_model=ZoneResponse, status_code=status.HTTP_201_CREATED)
def create_zone(payload: ZoneCreate, db: Session = Depends(get_db)) -> ZoneResponse:
    """Create a new delivery zone."""
    return ZoneService.create_zone(db, payload)


@router.get("", response_model=ZoneListResponse)
def list_zones(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    sort_by: Literal["id", "nom", "code_postal"] = Query(default="id"),
    sort_order: Literal["asc", "desc"] = Query(default="asc"),
    db: Session = Depends(get_db),
) -> ZoneListResponse:
    """List delivery zones with pagination and sorting."""
    return ZoneService.list_zones(db, page=page, size=size, sort_by=sort_by, sort_order=sort_order)


@router.get("/{zone_id}", response_model=ZoneResponse)
def get_zone(zone_id: int, db: Session = Depends(get_db)) -> ZoneResponse:
    """Get a single delivery zone by ID."""
    return ZoneService.get_zone(db, zone_id)


@router.patch("/{zone_id}", response_model=ZoneResponse)
def update_zone(zone_id: int, payload: ZoneUpdate, db: Session = Depends(get_db)) -> ZoneResponse:
    """Update a delivery zone."""
    return ZoneService.update_zone(db, zone_id, payload)


@router.delete("/{zone_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_zone(zone_id: int, db: Session = Depends(get_db)) -> None:
    """Delete a delivery zone."""
    ZoneService.delete_zone(db, zone_id)
