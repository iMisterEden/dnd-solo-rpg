from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables and .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    APP_TITLE: str = "Chronicles of the Abyss — Solo D&D"
    DATABASE_URL: str = (
        "postgresql+asyncpg://dnd_user:dnd_secret_password@db:5432/dnd_solo"
    )
    POLZA_API_KEY: SecretStr
    POLZA_BASE_URL: str = "https://polza.ai/api/v1"
    POLZA_MODEL: str = "z-ai/glm-5.3-flash"
    CONTEXT_MESSAGE_LIMIT: int = 16

    JWT_SECRET_KEY: SecretStr
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080
    COOKIE_NAME: str = "access_token"
    COOKIE_SECURE: bool = False


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()
