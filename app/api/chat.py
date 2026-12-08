import asyncio
from collections.abc import AsyncGenerator
from datetime import datetime, timezone
import json
from pathlib import Path
from uuid import UUID

from fastapi import APIRouter, Body, Depends, HTTPException, Request, status
from fastapi.responses import FileResponse, StreamingResponse
from sqlalchemy import delete, func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.characters import get_owned_character
from app.core.ai_harness import AIHarness, AIHarnessError
from app.core.config import get_settings
from app.core.database import AsyncSessionLocal, get_db
from app.core.security import get_current_user
from app.models.character import Character
from app.models.chat import ChatMessage
from app.models.user import User
from app.schemas.chat import ChatMessageOut, ChatRequest, StartCampaignRequest

router = APIRouter()

INDEX_HTML_PATH = Path(__file__).resolve().parent.parent / "static" / "index.html"

OPENING_SCENE_INSTRUCTIONS: dict[str, str] = {
    "en": (
        "Open this solo campaign immediately in English: narrate an atmospheric opening scene in a "
        "dark-fantasy world tailored specifically to this hero's race, class, gear, current location, "
        "and backstory. End with a clear hook or looming threat inviting the player's first decision."
    ),
    "ru": (
        "Открой сольную кампанию немедленно на русском языке: опиши атмосферную первую сцену в мире "
        "тёмного фэнтези специально для этого героя, учитывая его расу, класс, снаряжение, текущую "
        "локацию и предысторию. Заверши сцену ясным крючком или угрозой, требующей первого решения игрока."
    ),
}

SSE_HEADERS = {
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "X-Accel-Buffering": "no",
}


def get_ai_harness(request: Request) -> AIHarness:
    """Retrieve the shared AIHarness instance from application state."""
    return request.app.state.ai_harness


async def _delete_message_by_id(message_id: int) -> None:
    """Delete a persisted user message in a fresh session if generation fails."""
    async with AsyncSessionLocal() as cleanup_db:
        await cleanup_db.execute(
            delete(ChatMessage).where(ChatMessage.id == message_id)
        )
        await cleanup_db.commit()


async def _persist_assistant_message(character_id: UUID, content: str) -> None:
    """Save the finished assistant reply and bump character.updated_at."""
    async with AsyncSessionLocal() as stream_db:
        stream_db.add(
            ChatMessage(
                character_id=character_id,
                role="assistant",
                content=content,
            )
        )
        await stream_db.execute(
            update(Character)
            .where(Character.id == character_id)
            .values(updated_at=datetime.now(timezone.utc))
        )
        await stream_db.commit()


def _sse_event(payload: dict[str, str]) -> str:
    """Serialize a Server-Sent Event payload."""
    return f"data: {json.dumps(payload, ensure_ascii=False)}\n\n"


@router.get("/", include_in_schema=False)
async def serve_index() -> FileResponse:
    """Serve the dark-fantasy SPA entrypoint."""
    return FileResponse(INDEX_HTML_PATH)


@router.get("/health")
async def health_check() -> dict[str, str]:
    """Lightweight health check endpoint."""
    return {"status": "ok"}


@router.get("/characters/{character_id}/messages", response_model=list[ChatMessageOut])
async def list_character_messages(
    character_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[ChatMessageOut]:
    """Return the full chronological message history for an owned character."""
    character = await get_owned_character(db, character_id, current_user.id)
    stmt = (
        select(ChatMessage)
        .where(ChatMessage.character_id == character.id)
        .order_by(ChatMessage.created_at.asc(), ChatMessage.id.asc())
    )
    result = await db.execute(stmt)
    return [ChatMessageOut.model_validate(msg) for msg in result.scalars().all()]


@router.post("/characters/{character_id}/start")
async def start_character_campaign(
    character_id: UUID,
    payload: StartCampaignRequest = Body(default_factory=StartCampaignRequest),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    ai_harness: AIHarness = Depends(get_ai_harness),
) -> StreamingResponse:
    """Generate and stream the opening DM scene if the character has no messages yet."""
    character = await get_owned_character(db, character_id, current_user.id)

    count_stmt = select(func.count(ChatMessage.id)).where(
        ChatMessage.character_id == character.id
    )
    existing_count = (await db.execute(count_stmt)).scalar_one()
    if existing_count > 0:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Campaign already started for this character.",
        )

    db.expunge(character)
    lang = payload.lang
    instruction = OPENING_SCENE_INSTRUCTIONS[lang]

    async def event_stream() -> AsyncGenerator[str, None]:
        chunks: list[str] = []
        reply_stream = ai_harness.stream_reply(
            character=character,
            history=[],
            extra_instruction=instruction,
            lang=lang,
        )
        try:
            async for token in reply_stream:
                chunks.append(token)
                yield _sse_event({"type": "token", "content": token})

            full_reply = "".join(chunks).strip()
            if not full_reply:
                raise AIHarnessError("Empty opening scene.")

            await _persist_assistant_message(character.id, full_reply)
            yield _sse_event({"type": "done"})
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            yield _sse_event({"type": "error", "detail": str(exc)})
        finally:
            await reply_stream.aclose()

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers=SSE_HEADERS,
    )


@router.post("/characters/{character_id}/chat")
async def chat_with_character(
    character_id: UUID,
    payload: ChatRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    ai_harness: AIHarness = Depends(get_ai_harness),
) -> StreamingResponse:
    """Persist user action, stream DM response via SSE, and ensure DB context integrity."""
    settings = get_settings()
    character = await get_owned_character(db, character_id, current_user.id)

    user_message = ChatMessage(
        character_id=character.id,
        role="user",
        content=payload.message,
    )
    db.add(user_message)
    await db.commit()
    await db.refresh(user_message)

    context_stmt = (
        select(ChatMessage)
        .where(ChatMessage.character_id == character.id)
        .order_by(ChatMessage.created_at.desc(), ChatMessage.id.desc())
        .limit(settings.CONTEXT_MESSAGE_LIMIT)
    )
    context_result = await db.execute(context_stmt)
    recent_messages = list(reversed(context_result.scalars().all()))
    history = [{"role": msg.role, "content": msg.content} for msg in recent_messages]

    db.expunge(character)
    lang = payload.lang

    async def event_stream() -> AsyncGenerator[str, None]:
        chunks: list[str] = []
        completed = False
        reply_stream = ai_harness.stream_reply(
            character=character,
            history=history,
            lang=lang,
        )
        try:
            async for token in reply_stream:
                chunks.append(token)
                yield _sse_event({"type": "token", "content": token})

            full_reply = "".join(chunks).strip()
            if not full_reply:
                raise AIHarnessError("Empty response from Dungeon Master.")

            await _persist_assistant_message(character.id, full_reply)
            completed = True
            yield _sse_event({"type": "done"})
        except asyncio.CancelledError:
            if not completed:
                asyncio.create_task(_delete_message_by_id(user_message.id))
            raise
        except Exception as exc:
            if not completed:
                await _delete_message_by_id(user_message.id)
            yield _sse_event({"type": "error", "detail": str(exc)})
        finally:
            await reply_stream.aclose()

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers=SSE_HEADERS,
    )
