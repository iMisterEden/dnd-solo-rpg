from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.chat import router as chat_router
from app.core.ai_harness import AIHarness
from app.core.config import get_settings
from app.core.database import engine, init_db


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Initialize DB schema and shared AI client on startup; clean up on shutdown."""
    settings = get_settings()
    await init_db()

    ai_harness = AIHarness(
        api_key=settings.POLZA_API_KEY.get_secret_value(),
        base_url=settings.POLZA_BASE_URL,
        model=settings.POLZA_MODEL,
    )
    app.state.ai_harness = ai_harness

    try:
        yield
    finally:
        await ai_harness.close()
        await engine.dispose()


settings = get_settings()
app = FastAPI(title=settings.APP_TITLE, lifespan=lifespan)
app.include_router(chat_router)
