from typing import Literal

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.clients.schemas import ClientCreate, ClientListResponse, ClientResponse, ClientUpdate
from app.modules.clients.service import ClientService

router = APIRouter(prefix="/clients", tags=["Clients Expéditeurs"])


@router.post("", response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
def create_client(payload: ClientCreate, db: Session = Depends(get_db)) -> ClientResponse:
    """Create a new sender client."""
    return ClientService.create_client(db, payload)


@router.get("", response_model=ClientListResponse)
def list_clients(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    sort_by: Literal["id", "nom", "email"] = Query(default="id"),
    sort_order: Literal["asc", "desc"] = Query(default="asc"),
    db: Session = Depends(get_db),
) -> ClientListResponse:
    """List sender clients with pagination and sorting."""
    return ClientService.list_clients(db, page=page, size=size, sort_by=sort_by, sort_order=sort_order)


@router.get("/{client_id}", response_model=ClientResponse)
def get_client(client_id: int, db: Session = Depends(get_db)) -> ClientResponse:
    """Get a sender client by ID."""
    return ClientService.get_client(db, client_id)


@router.patch("/{client_id}", response_model=ClientResponse)
def update_client(client_id: int, payload: ClientUpdate, db: Session = Depends(get_db)) -> ClientResponse:
    """Update a sender client."""
    return ClientService.update_client(db, client_id, payload)


@router.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_client(client_id: int, db: Session = Depends(get_db)) -> None:
    """Delete a sender client."""
    ClientService.delete_client(db, client_id)
