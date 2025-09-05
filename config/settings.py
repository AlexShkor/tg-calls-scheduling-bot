import os
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Telegram settings
    TELEGRAM_BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    
    # Jitsi settings
    JITSI_BASE_URL: str = os.getenv("JITSI_BASE_URL", "https://meet.jit.si")
    JITSI_ROOM_PREFIX: str = os.getenv("JITSI_ROOM_PREFIX", "tgcall_")
    
    # Database settings
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./storage/database.db")
    
    # Redis settings for Celery
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # Storage settings
    RECORDINGS_PATH: str = os.getenv("RECORDINGS_PATH", "./storage/recordings")
    
    class Config:
        env_file = ".env"


settings = Settings()