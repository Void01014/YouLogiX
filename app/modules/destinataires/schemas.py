from pydantic import BaseModel, Field


class DestinataireCreate(BaseModel):
    """Schema for creating a recipient."""

    nom: str = Field(..., min_length=2, max_length=100)
    prenom: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., min_length=5, max_length=150)
    telephone: str = Field(..., min_length=6, max_length=30)
    adresse: str = Field(..., min_length=3, max_length=255)


class DestinataireUpdate(BaseModel):
    """Schema for updating a recipient."""

    nom: str | None = Field(default=None, min_length=2, max_length=100)
    prenom: str | None = Field(default=None, min_length=2, max_length=100)
    email: str | None = Field(default=None, min_length=5, max_length=150)
    telephone: str | None = Field(default=None, min_length=6, max_length=30)
    adresse: str | None = Field(default=None, min_length=3, max_length=255)


class DestinataireResponse(BaseModel):
    """Schema returned for a recipient."""

    id: int
    nom: str
    prenom: str
    email: str
    telephone: str
    adresse: str


class DestinataireListResponse(BaseModel):
    """Paginated list of recipients."""

    items: list[DestinataireResponse]
    total: int
    page: int
    size: int
