from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.auth import router as auth_router
from app.api.characters import router as characters_router
from app.api.chat import router as chat_router
from app.core.ai_harness import AIHarness
from app.core.config import get_settings
from app.core.database import engine

STATIC_DIR = Path(__file__).resolve().parent / "static"


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Initialize shared AI client on startup and close resources on shutdown."""
    settings = get_settings()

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
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
app.include_router(auth_router)
app.include_router(characters_router)
app.include_router(chat_router)
