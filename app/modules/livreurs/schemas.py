from pydantic import BaseModel, Field


class LivreurCreate(BaseModel):
    """Schema for creating a delivery driver."""

    nom: str = Field(..., min_length=2, max_length=100)
    prenom: str = Field(..., min_length=2, max_length=100)
    telephone: str = Field(..., min_length=6, max_length=30)
    vehicule: str = Field(..., min_length=2, max_length=100)
    zone_assignee_id: int = Field(..., gt=0)


class LivreurUpdate(BaseModel):
    """Schema for updating a delivery driver."""

    nom: str | None = Field(default=None, min_length=2, max_length=100)
    prenom: str | None = Field(default=None, min_length=2, max_length=100)
    telephone: str | None = Field(default=None, min_length=6, max_length=30)
    vehicule: str | None = Field(default=None, min_length=2, max_length=100)
    zone_assignee_id: int | None = Field(default=None, gt=0)


class LivreurResponse(BaseModel):
    """Schema returned for a delivery driver."""

    id: int
    nom: str
    prenom: str
    telephone: str
    vehicule: str
    zone_assignee_id: int


class LivreurListResponse(BaseModel):
    """Paginated list of delivery drivers."""

    items: list[LivreurResponse]
    total: int
    page: int
    size: int
