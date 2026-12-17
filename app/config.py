from functools import lru_cache
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "NEBRA AI Backend"
    ENV: str = "development"
    SECRET_KEY: str = "change-me-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080
    DATABASE_URL: str = "sqlite:///./nebra.db"
    ALLOWED_ORIGINS: str = ALLOWED_ORIGINS: str = "https://nebra-pwa.vercel.app"
    MAX_UPLOAD_BYTES: int = 26214400
    UPLOAD_DIR: str = "./uploads"

    AI_PROVIDER: str = "openai"
    AI_API_KEY: str = ""
    AI_TEXT_MODEL: str = "gpt-4o-mini"
    AI_VISION_MODEL: str = "gpt-4o-mini"
    AI_TRANSCRIBE_MODEL: str = "whisper-1"
    AI_TTS_MODEL: str = "tts-1"
    AI_TTS_VOICE: str = "alloy"

    NEBRA_BRAIN_URL: str = ""
    NEBRA_BRAIN_API_KEY: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def origins_list(self) -> List[str]:
        raw = self.ALLOWED_ORIGINS.strip()
        if not raw or raw == "*":
            return ["*"]
        return [origin.strip() for origin in raw.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
