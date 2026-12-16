from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class ClientExpediteur(Base):
    """Sender client who creates parcel delivery requests."""

    __tablename__ = "clients_expediteurs"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nom: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    prenom: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(150), nullable=False, unique=True, index=True)
    telephone: Mapped[str] = mapped_column(String(30), nullable=False)
    adresse: Mapped[str] = mapped_column(String(255), nullable=False)
