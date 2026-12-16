from pydantic import BaseModel, Field


class ClientCreate(BaseModel):
    """Schema for creating a sender client."""

    nom: str = Field(..., min_length=2, max_length=100)
    prenom: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., min_length=5, max_length=150)
    telephone: str = Field(..., min_length=6, max_length=30)
    adresse: str = Field(..., min_length=3, max_length=255)


class ClientUpdate(BaseModel):
    """Schema for updating a sender client."""

    nom: str | None = Field(default=None, min_length=2, max_length=100)
    prenom: str | None = Field(default=None, min_length=2, max_length=100)
    email: str | None = Field(default=None, min_length=5, max_length=150)
    telephone: str | None = Field(default=None, min_length=6, max_length=30)
    adresse: str | None = Field(default=None, min_length=3, max_length=255)


class ClientResponse(BaseModel):
    """Schema returned for a sender client."""

    id: int
    nom: str
    prenom: str
    email: str
    telephone: str
    adresse: str


class ClientListResponse(BaseModel):
    """Paginated list of sender clients."""

    items: list[ClientResponse]
    total: int
    page: int
    size: int
