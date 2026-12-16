from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Zone(Base):
    """Delivery zone organized by city and postal code."""

    __tablename__ = "zones"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nom: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    code_postal: Mapped[str] = mapped_column(String(20), nullable=False, unique=True, index=True)
