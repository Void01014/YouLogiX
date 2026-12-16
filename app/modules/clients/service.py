import logging

from sqlalchemy.orm import Session

from app.core.exceptions import ConflictException, NotFoundException
from app.modules.clients.mapper import to_client_response
from app.modules.clients.repository import ClientRepository
from app.modules.clients.schemas import ClientCreate, ClientListResponse, ClientResponse, ClientUpdate

logger = logging.getLogger(__name__)


class ClientService:
    """Business logic for sender clients."""

    @staticmethod
    def create_client(db: Session, payload: ClientCreate) -> ClientResponse:
        if ClientRepository.get_by_email(db, payload.email):
            raise ConflictException(f"Client with email '{payload.email}' already exists.")
        client = ClientRepository.create(db, **payload.model_dump())
        logger.info("Created client id=%s (%s)", client.id, client.email)
        return to_client_response(client)

    @staticmethod
    def get_client(db: Session, client_id: int) -> ClientResponse:
        client = ClientRepository.get_by_id(db, client_id)
        if not client:
            raise NotFoundException(f"Client with id={client_id} not found.")
        return to_client_response(client)

    @staticmethod
    def list_clients(
        db: Session,
        page: int = 1,
        size: int = 10,
        sort_by: str = "id",
        sort_order: str = "asc",
    ) -> ClientListResponse:
        items, total = ClientRepository.list_paginated(
            db, page=page, size=size, sort_by=sort_by, sort_order=sort_order
        )
        return ClientListResponse(
            items=[to_client_response(c) for c in items],
            total=total,
            page=page,
            size=size,
        )

    @staticmethod
    def update_client(db: Session, client_id: int, payload: ClientUpdate) -> ClientResponse:
        client = ClientRepository.get_by_id(db, client_id)
        if not client:
            raise NotFoundException(f"Client with id={client_id} not found.")
        if payload.email and payload.email != client.email:
            if ClientRepository.get_by_email(db, payload.email):
                raise ConflictException(f"Client with email '{payload.email}' already exists.")
        updated = ClientRepository.update(db, client, **payload.model_dump())
        logger.info("Updated client id=%s", updated.id)
        return to_client_response(updated)

    @staticmethod
    def delete_client(db: Session, client_id: int) -> None:
        client = ClientRepository.get_by_id(db, client_id)
        if not client:
            raise NotFoundException(f"Client with id={client_id} not found.")
        ClientRepository.delete(db, client)
        logger.info("Deleted client id=%s", client_id)
