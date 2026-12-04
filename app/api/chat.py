from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import FileResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.ai_harness import AIHarness, AIHarnessError
from app.core.config import get_settings
from app.core.database import get_db
from app.models.chat import ChatMessage
from app.schemas.chat import ChatMessageOut, ChatRequest, ChatResponse

router = APIRouter()

INDEX_HTML_PATH = Path(__file__).resolve().parent.parent / "static" / "index.html"


def get_ai_harness(request: Request) -> AIHarness:
    """Retrieve the shared AIHarness instance from application state."""
    return request.app.state.ai_harness


@router.get("/", include_in_schema=False)
async def serve_index() -> FileResponse:
    """Serve the single-page dark-fantasy chat UI."""
    return FileResponse(INDEX_HTML_PATH)


@router.get("/health")
async def health_check() -> dict[str, str]:
    """Lightweight health check endpoint."""
    return {"status": "ok"}


@router.get("/messages", response_model=list[ChatMessageOut])
async def list_messages(
    db: AsyncSession = Depends(get_db),
) -> list[ChatMessage]:
    """Return persisted chat messages in chronological order."""
    stmt = select(ChatMessage).order_by(
        ChatMessage.created_at.asc(),
        ChatMessage.id.asc(),
    )
    result = await db.execute(stmt)
    return list(result.scalars().all())


@router.post("/chat", response_model=ChatResponse)
async def send_chat_message(
    payload: ChatRequest,
    db: AsyncSession = Depends(get_db),
    ai_harness: AIHarness = Depends(get_ai_harness),
) -> ChatResponse:
    """Persist user message, send last 10 messages to LLM, and persist the reply."""
    settings = get_settings()

    user_message = ChatMessage(role="user", content=payload.message)
    db.add(user_message)
    await db.commit()
    await db.refresh(user_message)

    context_stmt = (
        select(ChatMessage)
        .order_by(ChatMessage.created_at.desc(), ChatMessage.id.desc())
        .limit(settings.CONTEXT_MESSAGE_LIMIT)
    )
    context_result = await db.execute(context_stmt)
    recent_messages = list(reversed(context_result.scalars().all()))
    history = [{"role": msg.role, "content": msg.content} for msg in recent_messages]

    try:
        reply_text = await ai_harness.generate_reply(history)
    except AIHarnessError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(exc),
        ) from exc

    assistant_message = ChatMessage(role="assistant", content=reply_text)
    db.add(assistant_message)
    await db.commit()
    await db.refresh(assistant_message)

    return ChatResponse(
        reply=assistant_message.content,
        user_message_id=user_message.id,
        assistant_message_id=assistant_message.id,
    )
