from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class UserAuthRequest(BaseModel):
    """Registration and login payload."""

    username: str = Field(..., min_length=3, max_length=30)
    password: str = Field(..., min_length=6, max_length=72)

    @field_validator("username")
    @classmethod
    def validate_username(cls, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 3 or len(cleaned) > 30:
            raise ValueError("Имя пользователя должно содержать от 3 до 30 символов.")
        if any(ch.isspace() for ch in cleaned):
            raise ValueError("Имя пользователя не должно содержать пробелы.")
        return cleaned

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if len(value) < 6:
            raise ValueError("Пароль должен содержать минимум 6 символов.")
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Пароль не должен превышать 72 байта.")
        return value


class UserOut(BaseModel):
    """Public representation of an authenticated User."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    username: str
    created_at: datetime
