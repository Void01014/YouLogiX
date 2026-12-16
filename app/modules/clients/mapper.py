from app.modules.clients.models import ClientExpediteur
from app.modules.clients.schemas import ClientResponse


def to_client_response(client: ClientExpediteur) -> ClientResponse:
    """Map a ClientExpediteur ORM model to ClientResponse."""
    return ClientResponse(
        id=client.id,
        nom=client.nom,
        prenom=client.prenom,
        email=client.email,
        telephone=client.telephone,
        adresse=client.adresse,
    )
