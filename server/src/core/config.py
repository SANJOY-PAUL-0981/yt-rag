# Load environment variables and application settings

from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    #Groq
    GROQ_API_KEY: str
    GROQ_MODEL: str = "openai/gpt-oss-120b"

    #Qdrant
    QDRANT_URL: str
    QDRANT_API_KEY: str

    #Embeddings
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

    #Youtube Transcription(RapidAPI)
    YT_RAPID_API_KEY: str
    YT_RAPID_API_HOST: str

    #RAG Config
    # CHUNK_SIZE: int = 500
    # CHUNK_OVERLAP: int = 100
    TOP_K: int = 3

    #MongoDB / Auth
    MONGO_URL: str
    MONGO_DB_NAME: str = "YoutubeChat"
    SESSION_TTL_DAYS: int = 15
    AUTH_COOKIE_SECURE: bool = False
    AUTH_COOKIE_SAMESITE: Literal["lax", "strict", "none"] = "lax"

    #Application
    APP_NAME: str = "Youtube RAG"
    DEBUG: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )

# pydantic-settings fills required fields from .env at runtime; pyright can't see that.
settings = Settings()  # type: ignore[call-arg]
