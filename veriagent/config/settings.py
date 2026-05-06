"""Application configuration loaded from environment variables.

Settings are read once per process via :func:`get_settings`. Secrets are wrapped
in :class:`pydantic.SecretStr` so they never leak into logs by accident.

Tradeoff: a module-level ``lru_cache``'d singleton would be one line shorter,
but using a sentinel makes the cache observable in tests (we can rebuild it
inside fixtures by re-importing or by patching ``_settings``).
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration for VeriAgent.

    Values are loaded from (in order of precedence): real environment variables,
    then a project-local ``.env`` file. Unknown keys are ignored so a richer
    ``.env`` shared across tools doesn't break startup.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ---------- LLM ----------
    groq_api_key: SecretStr = Field(
        default=SecretStr(""),
        description="Groq API key — required at runtime, optional at import time so tests can boot.",
    )
    llm_model: str = Field(default="llama-3.3-70b-versatile")
    llm_temperature: float = Field(default=0.0, ge=0.0, le=2.0)
    llm_max_tokens: int = Field(default=2048, gt=0)

    # ---------- Embeddings / RAG ----------
    embedding_model: str = Field(default="BAAI/bge-small-en-v1.5")
    chroma_persist_dir: Path = Field(default=Path("./chroma_db"))

    # ---------- OCR ----------
    # Override on Windows when tesseract.exe isn't on PATH. None means "use whatever pytesseract finds".
    tesseract_cmd: str | None = Field(default=None)

    # ---------- API ----------
    api_host: str = Field(default="127.0.0.1")
    api_port: int = Field(default=8000, gt=0, lt=65536)
    api_reload: bool = Field(default=False)
    max_upload_size_mb: int = Field(default=20, gt=0, le=100)

    # ---------- Logging ----------
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    log_format: Literal["json", "console"] = "json"

    # ---------- Environment ----------
    env: Literal["dev", "test", "prod"] = "dev"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached :class:`Settings` instance.

    Cached so the ``.env`` file is parsed once per process. Tests that need a
    fresh instance can call ``get_settings.cache_clear()``.
    """
    return Settings()
