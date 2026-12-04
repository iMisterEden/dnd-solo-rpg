from pydantic import BaseModel, ConfigDict, Field


DEFAULT_CHARACTER_NAME = "Aldric of Greywatch"
DEFAULT_CHARACTER_HP = 20
DEFAULT_CHARACTER_INVENTORY = ["Worn Shortsword", "Torch", "Rations (3 days)"]
DEFAULT_CHARACTER_LOCATION = "The Blackhound Inn"


class CharacterStateSeed(BaseModel):
    """Optional character initialization payload with dark-fantasy defaults."""

    name: str = Field(default=DEFAULT_CHARACTER_NAME, min_length=1, max_length=100)
    hp: int = Field(default=DEFAULT_CHARACTER_HP, ge=0, le=999)
    inventory: list[str] = Field(default_factory=lambda: list(DEFAULT_CHARACTER_INVENTORY))
    current_location: str = Field(
        default=DEFAULT_CHARACTER_LOCATION,
        min_length=1,
        max_length=200,
    )


class CharacterStateOut(BaseModel):
    """Serialized character state anchored to a session."""

    model_config = ConfigDict(from_attributes=True)

    session_id: str
    name: str
    hp: int
    inventory: list[str]
    current_location: str
