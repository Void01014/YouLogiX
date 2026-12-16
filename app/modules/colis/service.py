import logging

from sqlalchemy.orm import Session

from app.core.exceptions import AppException, ConflictException, NotFoundException
from app.modules.clients.repository import ClientRepository
from app.modules.colis.mapper import (
    to_colis_detail_response,
    to_colis_response,
    to_historique_response,
)
from app.modules.colis.models import StatutColis
from app.modules.colis.repository import ColisRepository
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
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.livreurs.repository import LivreurRepository
from app.modules.zones.repository import ZoneRepository

logger = logging.getLogger(__name__)


class ColisService:
    """Business logic for parcel lifecycle, assignment, filtering, and traceability."""

    @staticmethod
    def create_colis(db: Session, payload: ColisCreate) -> ColisResponse:
        if not ClientRepository.get_by_id(db, payload.id_client_expediteur):
            raise NotFoundException(f"Client with id={payload.id_client_expediteur} not found.")
        if not DestinataireRepository.get_by_id(db, payload.id_destinataire):
            raise NotFoundException(f"Destinataire with id={payload.id_destinataire} not found.")
        if not ZoneRepository.get_by_id(db, payload.id_zone):
            raise NotFoundException(f"Zone with id={payload.id_zone} not found.")
        if payload.id_livreur is not None and not LivreurRepository.get_by_id(db, payload.id_livreur):
            raise NotFoundException(f"Livreur with id={payload.id_livreur} not found.")

        data = payload.model_dump()
        data["priorite"] = payload.priorite.value
        colis = ColisRepository.create_with_history(
            db,
            colis_data=data,
            initial_statut=StatutColis.CREE.value,
            id_livreur=payload.id_livreur,
        )
        logger.info("Created colis id=%s (statut=%s)", colis.id, colis.statut)
        return to_colis_response(colis)

    @staticmethod
    def get_colis(db: Session, colis_id: int) -> ColisDetailResponse:
        colis = ColisRepository.get_by_id(db, colis_id, with_history=True)
        if not colis:
            raise NotFoundException(f"Colis with id={colis_id} not found.")
        return to_colis_detail_response(colis)

    @staticmethod
    def list_colis(
        db: Session,
        page: int = 1,
        size: int = 10,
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
    ) -> ColisListResponse:
        items, total = ColisRepository.list_paginated(
            db,
            page=page,
            size=size,
            statut=statut,
            id_zone=id_zone,
            ville_destination=ville_destination,
            priorite=priorite,
            id_client_expediteur=id_client_expediteur,
            id_destinataire=id_destinataire,
            id_livreur=id_livreur,
            search=search,
            sort_by=sort_by,
            sort_order=sort_order,
        )
        return ColisListResponse(
            items=[to_colis_response(c) for c in items],
            total=total,
            page=page,
            size=size,
        )

    @staticmethod
    def update_colis(db: Session, colis_id: int, payload: ColisUpdate) -> ColisResponse:
        colis = ColisRepository.get_by_id(db, colis_id)
        if not colis:
            raise NotFoundException(f"Colis with id={colis_id} not found.")
        if payload.id_zone is not None and not ZoneRepository.get_by_id(db, payload.id_zone):
            raise NotFoundException(f"Zone with id={payload.id_zone} not found.")

        fields = payload.model_dump()
        if payload.priorite is not None:
            fields["priorite"] = payload.priorite.value
        updated = ColisRepository.update_fields(db, colis, **fields)
        logger.info("Updated colis id=%s", updated.id)
        return to_colis_response(updated)

    @staticmethod
    def assign_livreur(db: Session, colis_id: int, payload: ColisAssignLivreur) -> ColisResponse:
        colis = ColisRepository.get_by_id(db, colis_id)
        if not colis:
            raise NotFoundException(f"Colis with id={colis_id} not found.")
        if not LivreurRepository.get_by_id(db, payload.id_livreur):
            raise NotFoundException(f"Livreur with id={payload.id_livreur} not found.")

        updated = ColisRepository.update_fields(db, colis, id_livreur=payload.id_livreur)
        logger.info("Assigned colis id=%s to livreur id=%s", colis_id, payload.id_livreur)
        return to_colis_response(updated)

    @staticmethod
    def update_statut(db: Session, colis_id: int, payload: ColisStatutUpdate) -> ColisResponse:
        colis = ColisRepository.get_by_id(db, colis_id)
        if not colis:
            raise NotFoundException(f"Colis with id={colis_id} not found.")

        if colis.statut == StatutColis.LIVRE.value:
            raise ConflictException("Parcel is already delivered ('livré') and cannot change status.")

        nouveau_statut = payload.nouveau_statut.value
        if colis.statut == nouveau_statut:
            raise AppException(f"Parcel is already in status '{nouveau_statut}'.")

        livreur_id = payload.id_livreur if payload.id_livreur is not None else colis.id_livreur
        if payload.id_livreur is not None and not LivreurRepository.get_by_id(db, payload.id_livreur):
            raise NotFoundException(f"Livreur with id={payload.id_livreur} not found.")

        ancien_statut = colis.statut
        updated = ColisRepository.update_statut_with_history(
            db,
            colis=colis,
            ancien_statut=ancien_statut,
            nouveau_statut=nouveau_statut,
            id_livreur=livreur_id,
        )
        logger.info(
            "Updated colis id=%s statut: %s -> %s (livreur=%s)",
            colis_id,
            ancien_statut,
            nouveau_statut,
            livreur_id,
        )
        return to_colis_response(updated)

    @staticmethod
    def get_historique(db: Session, colis_id: int) -> list[HistoriqueStatutResponse]:
        if not ColisRepository.get_by_id(db, colis_id):
            raise NotFoundException(f"Colis with id={colis_id} not found.")
        entries = ColisRepository.get_history(db, colis_id)
        return [to_historique_response(e) for e in entries]

    @staticmethod
    def delete_colis(db: Session, colis_id: int) -> None:
        colis = ColisRepository.get_by_id(db, colis_id)
        if not colis:
            raise NotFoundException(f"Colis with id={colis_id} not found.")
        ColisRepository.delete(db, colis)
        logger.info("Deleted colis id=%s", colis_id)
