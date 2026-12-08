from typing import Literal
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.core.templates import get_starter_templates
from app.models.character import Character
from app.models.user import User
from app.schemas.character import CharacterCreate, CharacterOut, CharacterTemplateOut

router = APIRouter(prefix="/characters", tags=["characters"])


async def get_owned_character(
    db: AsyncSession,
    character_id: UUID,
    user_id: UUID,
) -> Character:
    """Load a character and enforce ownership; raise 404 if missing or foreign."""
    stmt = select(Character).where(
        Character.id == character_id,
        Character.user_id == user_id,
    )
    result = await db.execute(stmt)
    character = result.scalar_one_or_none()
    if character is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Персонаж не найден.",
        )
    return character


@router.get("/templates", response_model=list[CharacterTemplateOut])
async def list_character_templates(
    lang: Literal["en", "ru"] = Query(default="en"),
    current_user: User = Depends(get_current_user),
) -> list[CharacterTemplateOut]:
    """Return localized starter dark-fantasy D&D 5e templates."""
    return get_starter_templates(lang)


@router.get("", response_model=list[CharacterOut])
async def list_characters(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[CharacterOut]:
    """List all characters owned by the authenticated user."""
    stmt = (
        select(Character)
        .where(Character.user_id == current_user.id)
        .order_by(Character.updated_at.desc(), Character.created_at.desc())
    )
    result = await db.execute(stmt)
    return [CharacterOut.model_validate(ch) for ch in result.scalars().all()]


@router.post("", response_model=CharacterOut, status_code=status.HTTP_201_CREATED)
async def create_character(
    payload: CharacterCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> CharacterOut:
    """Create a new character sheet belonging to the authenticated user."""
    character = Character(
        user_id=current_user.id,
        name=payload.name,
        race=payload.race,
        char_class=payload.char_class,
        level=payload.level,
        hp=payload.hp if payload.hp is not None else payload.max_hp,
        max_hp=payload.max_hp,
        ac=payload.ac,
        stats=payload.stats.model_dump(),
        inventory=payload.inventory,
        backstory=payload.backstory,
        current_location=payload.current_location,
    )
    db.add(character)
    await db.commit()
    await db.refresh(character)
    return CharacterOut.model_validate(character)


@router.get("/{character_id}", response_model=CharacterOut)
async def get_character(
    character_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> CharacterOut:
    """Return a single owned character sheet."""
    character = await get_owned_character(db, character_id, current_user.id)
    return CharacterOut.model_validate(character)


@router.delete("/{character_id}")
async def delete_character(
    character_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict[str, str]:
    """Delete an owned character and cascade-delete its chat messages."""
    character = await get_owned_character(db, character_id, current_user.id)
    await db.delete(character)
    await db.commit()
    return {"status": "deleted"}
