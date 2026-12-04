from sqlalchemy import Integer, String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class CharacterState(Base):
    """Persistent character state anchored into the DM system prompt per session."""

    __tablename__ = "character_states"

    session_id: Mapped[str] = mapped_column(String(36), primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    hp: Mapped[int] = mapped_column(Integer, nullable=False)
    inventory: Mapped[list[str]] = mapped_column(JSONB, nullable=False, default=list)
    current_location: Mapped[str] = mapped_column(String(200), nullable=False)
