from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ChatRequest(BaseModel):
    """Incoming player message payload."""

    message: str = Field(..., min_length=1, max_length=8000)

    @field_validator("message")
    @classmethod
    def strip_and_validate_message(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Сообщение не может быть пустым.")
        return cleaned


class ChatMessageOut(BaseModel):
    """Serialized persisted chat message bound to a Character."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    character_id: UUID
    role: Literal["user", "assistant"]
    content: str
    created_at: datetime
