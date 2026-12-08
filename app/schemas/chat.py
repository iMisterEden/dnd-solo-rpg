from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class StartCampaignRequest(BaseModel):
    """Optional payload specifying the DM narration language for campaign start."""

    lang: Literal["en", "ru"] = "en"


class ChatRequest(BaseModel):
    """Incoming player message payload."""

    message: str = Field(..., min_length=1, max_length=8000)
    lang: Literal["en", "ru"] = "en"

    @field_validator("message")
    @classmethod
    def strip_and_validate_message(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Message cannot be empty.")
        return cleaned


class ChatMessageOut(BaseModel):
    """Serialized persisted chat message bound to a Character."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    character_id: UUID
    role: Literal["user", "assistant"]
    content: str
    created_at: datetime
