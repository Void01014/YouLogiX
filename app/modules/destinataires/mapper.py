from app.modules.destinataires.models import Destinataire
from app.modules.destinataires.schemas import DestinataireResponse


def to_destinataire_response(destinataire: Destinataire) -> DestinataireResponse:
    """Map a Destinataire ORM model to DestinataireResponse."""
    return DestinataireResponse(
        id=destinataire.id,
        nom=destinataire.nom,
        prenom=destinataire.prenom,
        email=destinataire.email,
        telephone=destinataire.telephone,
        adresse=destinataire.adresse,
    )
