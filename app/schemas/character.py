import builtins
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class CharacterStats(BaseModel):
    """Six core D&D 5e ability scores."""

    str: builtins.int = Field(default=10, ge=3, le=20)
    dex: builtins.int = Field(default=10, ge=3, le=20)
    con: builtins.int = Field(default=10, ge=3, le=20)
    int: builtins.int = Field(default=10, ge=3, le=20)
    wis: builtins.int = Field(default=10, ge=3, le=20)
    cha: builtins.int = Field(default=10, ge=3, le=20)


class CharacterCreate(BaseModel):
    """Validated payload for creating a new hero."""

    name: str = Field(..., min_length=1, max_length=100)
    race: str = Field(..., min_length=1, max_length=50)
    char_class: str = Field(..., min_length=1, max_length=50)
    level: int = Field(default=1, ge=1, le=20)
    max_hp: int = Field(..., ge=1, le=999)
    hp: int | None = Field(default=None, ge=0, le=999)
    ac: int = Field(default=10, ge=1, le=30)
    stats: CharacterStats = Field(default_factory=CharacterStats)
    inventory: list[str] = Field(default_factory=list)
    backstory: str = Field(default="", max_length=4000)
    current_location: str = Field(
        default="Неизвестные земли",
        min_length=1,
        max_length=150,
    )

    @field_validator("name", "race", "char_class", "current_location")
    @classmethod
    def validate_non_empty_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Поле не может быть пустым.")
        return cleaned

    @field_validator("backstory")
    @classmethod
    def clean_backstory(cls, value: str) -> str:
        return value.strip()

    @field_validator("inventory")
    @classmethod
    def clean_inventory(cls, items: list[str]) -> list[str]:
        return [item.strip() for item in items if item and item.strip()]

    @model_validator(mode="after")
    def sync_and_validate_hp(self) -> "CharacterCreate":
        if self.hp is None:
            self.hp = self.max_hp
        if self.hp > self.max_hp:
            raise ValueError("Текущие ОЗ (hp) не могут превышать максимум ОЗ (max_hp).")
        return self


class CharacterTemplateOut(BaseModel):
    """Pre-configured dark-fantasy starter template."""

    template_id: str
    title: str
    tagline: str
    name: str
    race: str
    char_class: str
    level: int
    hp: int
    max_hp: int
    ac: int
    stats: CharacterStats
    inventory: list[str]
    backstory: str
    current_location: str


class CharacterOut(BaseModel):
    """Full serialized character sheet."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    user_id: UUID
    name: str
    race: str
    char_class: str
    level: int
    hp: int
    max_hp: int
    ac: int
    stats: CharacterStats
    inventory: list[str]
    backstory: str
    current_location: str
    created_at: datetime
    updated_at: datetime
