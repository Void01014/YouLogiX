from app.modules.livreurs.models import Livreur
from app.modules.livreurs.schemas import LivreurResponse


def to_livreur_response(livreur: Livreur) -> LivreurResponse:
    """Map a Livreur ORM model to LivreurResponse."""
    return LivreurResponse(
        id=livreur.id,
        nom=livreur.nom,
        prenom=livreur.prenom,
        telephone=livreur.telephone,
        vehicule=livreur.vehicule,
        zone_assignee_id=livreur.zone_assignee_id,
    )
