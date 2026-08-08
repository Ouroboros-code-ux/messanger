import os
from typing import List


class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "cloud_backend")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    POSTGRES_URL: str = os.getenv(
        "POSTGRES_URL",
        "postgresql+asyncpg://postgres:postgres@localhost:5432/cloud_backend",
    )
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    ALLOWED_ORIGINS: List[str] = os.getenv("ALLOWED_ORIGINS", "*").split(",")

    RF_MODEL_PATH: str = os.getenv("RF_MODEL_PATH", "")
    RF_MODEL_ENABLED: bool = os.getenv("RF_MODEL_ENABLED", "false").lower() == "true"


settings = Settings()
