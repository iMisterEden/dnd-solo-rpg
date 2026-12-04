import asyncio
from collections.abc import AsyncGenerator
import json
from pathlib import Path
from uuid import UUID

from fastapi import APIRouter, Body, Depends, Header, HTTPException, Request, status
from fastapi.responses import FileResponse, StreamingResponse
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.ai_harness import (
    AIHarness,
    AIHarnessError,
    get_or_create_character_state,
)
from app.core.config import get_settings
from app.core.database import AsyncSessionLocal, get_db
from app.models.chat import ChatMessage
from app.schemas.character import CharacterStateOut, CharacterStateSeed
from app.schemas.chat import ChatMessageOut, ChatRequest

router = APIRouter()

INDEX_HTML_PATH = Path(__file__).resolve().parent.parent / "static" / "index.html"


def get_ai_harness(request: Request) -> AIHarness:
    """Retrieve the shared AIHarness instance from application state."""
    return request.app.state.ai_harness


def get_session_id(
    x_session_id: str = Header(..., alias="X-Session-ID"),
) -> str:
    """Validate and normalize the UUID session identifier from request headers."""
    try:
        return str(UUID(x_session_id.strip()))
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid X-Session-ID header; expected a valid UUID.",
        ) from exc


async def _delete_message_by_id(message_id: int) -> None:
    """Delete a persisted ChatMessage in an isolated session during failure cleanup."""
    async with AsyncSessionLocal() as cleanup_db:
        await cleanup_db.execute(
            delete(ChatMessage).where(ChatMessage.id == message_id)
        )
        await cleanup_db.commit()


@router.get("/", include_in_schema=False)
async def serve_index() -> FileResponse:
    """Serve the single-page dark-fantasy chat UI."""
    return FileResponse(INDEX_HTML_PATH)


@router.get("/health")
async def health_check() -> dict[str, str]:
    """Lightweight health check endpoint."""
    return {"status": "ok"}


@router.get("/character", response_model=CharacterStateOut)
async def get_character(
    session_id: str = Depends(get_session_id),
    db: AsyncSession = Depends(get_db),
) -> CharacterStateOut:
    """Return the active CharacterState for this session, seeding defaults if needed."""
    state = await get_or_create_character_state(db, session_id)
    return CharacterStateOut.model_validate(state)


@router.post("/character/seed", response_model=CharacterStateOut)
async def seed_character(
    payload: CharacterStateSeed | None = Body(default=None),
    session_id: str = Depends(get_session_id),
    db: AsyncSession = Depends(get_db),
) -> CharacterStateOut:
    """Seed a default CharacterState for a new session (idempotent)."""
    state = await get_or_create_character_state(db, session_id, seed=payload)
    return CharacterStateOut.model_validate(state)


@router.get("/messages", response_model=list[ChatMessageOut])
async def list_messages(
    session_id: str = Depends(get_session_id),
    db: AsyncSession = Depends(get_db),
) -> list[ChatMessage]:
    """Return persisted chat messages for the current session in chronological order."""
    stmt = (
        select(ChatMessage)
        .where(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.created_at.asc(), ChatMessage.id.asc())
    )
    result = await db.execute(stmt)
    return list(result.scalars().all())


@router.post("/chat")
async def send_chat_message(
    payload: ChatRequest,
    session_id: str = Depends(get_session_id),
    db: AsyncSession = Depends(get_db),
    ai_harness: AIHarness = Depends(get_ai_harness),
) -> StreamingResponse:
    """Persist user input, stream DM reply via SSE, and clean up user turn on failure."""
    settings = get_settings()

    user_message = ChatMessage(
        session_id=session_id,
        role="user",
        content=payload.message,
    )
    db.add(user_message)
    await db.commit()
    await db.refresh(user_message)

    context_stmt = (
        select(ChatMessage)
        .where(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.created_at.desc(), ChatMessage.id.desc())
        .limit(settings.CONTEXT_MESSAGE_LIMIT)
    )
    context_result = await db.execute(context_stmt)
    recent_messages = list(reversed(context_result.scalars().all()))
    history = [{"role": msg.role, "content": msg.content} for msg in recent_messages]

    reply_stream = ai_harness.generate_reply(
        db=db,
        session_id=session_id,
        history=history,
    )

    try:
        first_chunk = await anext(reply_stream)
    except Exception as exc:
        await reply_stream.aclose()
        await db.execute(delete(ChatMessage).where(ChatMessage.id == user_message.id))
        await db.commit()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate Dungeon Master reply: {exc}",
        ) from exc

    async def event_stream() -> AsyncGenerator[str, None]:
        chunks: list[str] = [first_chunk]
        completed = False
        try:
            yield f"data: {json.dumps({'content': first_chunk})}\n\n"
            async for chunk in reply_stream:
                chunks.append(chunk)
                yield f"data: {json.dumps({'content': chunk})}\n\n"

            full_reply = "".join(chunks).strip()
            if not full_reply:
                raise AIHarnessError("LLM provider returned an empty response.")

            async with AsyncSessionLocal() as stream_db:
                assistant_message = ChatMessage(
                    session_id=session_id,
                    role="assistant",
                    content=full_reply,
                )
                stream_db.add(assistant_message)
                await stream_db.commit()

            completed = True
            yield f"data: {json.dumps({'done': True})}\n\n"
        except asyncio.CancelledError:
            if not completed:
                asyncio.create_task(_delete_message_by_id(user_message.id))
            raise
        except Exception as exc:
            if not completed:
                await _delete_message_by_id(user_message.id)
            yield f"data: {json.dumps({'error': str(exc)})}\n\n"
        finally:
            await reply_stream.aclose()

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
