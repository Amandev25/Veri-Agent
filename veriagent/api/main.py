"""FastAPI application entry point.

Uses an application factory (``create_app``) rather than a module-level ``app``
constructor: lets tests build a fresh instance per session/fixture, and keeps
import-time side effects bounded (logging is configured inside the lifespan).
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from veriagent.api.routes import router
from veriagent.config.settings import get_settings
from veriagent.logging_setup import configure_logging, get_logger

log = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Initialize logging and any shared resources at startup."""
    configure_logging()
    settings = get_settings()
    log.info("veriagent.startup", env=settings.env, llm_model=settings.llm_model)
    try:
        yield
    finally:
        log.info("veriagent.shutdown")


def create_app() -> FastAPI:
    """Application factory — used by uvicorn entry point and by tests."""
    app = FastAPI(
        title="VeriAgent",
        description="Multi-agent identity verification system.",
        version="0.1.0",
        lifespan=lifespan,
    )
    app.include_router(router)
    return app


# Module-level instance for ``uvicorn veriagent.api.main:app``.
app = create_app()
