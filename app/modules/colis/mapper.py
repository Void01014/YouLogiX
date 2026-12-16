from app.modules.colis.models import Colis, HistoriqueStatut
from app.modules.colis.schemas import (
    ColisDetailResponse,
    ColisResponse,
    HistoriqueStatutResponse,
)


def to_historique_response(entry: HistoriqueStatut) -> HistoriqueStatutResponse:
    """Map a HistoriqueStatut ORM model to HistoriqueStatutResponse."""
    return HistoriqueStatutResponse(
        id=entry.id,
        id_colis=entry.id_colis,
        ancien_statut=entry.ancien_statut,
        nouveau_statut=entry.nouveau_statut,
        timestamp=entry.timestamp,
        id_livreur=entry.id_livreur,
    )


def to_colis_response(colis: Colis) -> ColisResponse:
    """Map a Colis ORM model to ColisResponse."""
    return ColisResponse(
        id=colis.id,
        description=colis.description,
        poids=colis.poids,
        priorite=colis.priorite,
        statut=colis.statut,
        ville_destination=colis.ville_destination,
        id_livreur=colis.id_livreur,
        id_client_expediteur=colis.id_client_expediteur,
        id_destinataire=colis.id_destinataire,
        id_zone=colis.id_zone,
        created_at=colis.created_at,
    )


def to_colis_detail_response(colis: Colis) -> ColisDetailResponse:
    """Map a Colis ORM model with its status history to ColisDetailResponse."""
    return ColisDetailResponse(
        id=colis.id,
        description=colis.description,
        poids=colis.poids,
        priorite=colis.priorite,
        statut=colis.statut,
        ville_destination=colis.ville_destination,
        id_livreur=colis.id_livreur,
        id_client_expediteur=colis.id_client_expediteur,
        id_destinataire=colis.id_destinataire,
        id_zone=colis.id_zone,
        created_at=colis.created_at,
        historique=[to_historique_response(h) for h in colis.historique],
    )
