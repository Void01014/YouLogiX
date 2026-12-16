from pydantic import BaseModel, Field


class ZoneCreate(BaseModel):
    """Schema for creating a new delivery zone."""

    nom: str = Field(..., min_length=2, max_length=100, examples=["Casablanca Centre"])
    code_postal: str = Field(..., min_length=2, max_length=20, examples=["20000"])


class ZoneUpdate(BaseModel):
    """Schema for updating an existing delivery zone."""

    nom: str | None = Field(default=None, min_length=2, max_length=100)
    code_postal: str | None = Field(default=None, min_length=2, max_length=20)


class ZoneResponse(BaseModel):
    """Schema returned for a single delivery zone."""

    id: int
    nom: str
    code_postal: str


class ZoneListResponse(BaseModel):
    """Paginated list of delivery zones."""

    items: list[ZoneResponse]
    total: int
    page: int
    size: int
