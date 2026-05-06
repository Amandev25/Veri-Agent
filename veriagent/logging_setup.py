"""Structured logging configuration.

Uses :mod:`structlog` to emit either JSON (prod/dev) or pretty console output
(local debugging). The stdlib root logger is bridged into the same pipeline so
third-party libraries (uvicorn, langchain, httpx) share one consistent format.

Why JSON by default: every log line carries structured key-value pairs, which
makes the multi-agent pipeline observable — we can filter by ``request_id`` or
``agent`` once those are in place via :func:`structlog.contextvars.bind_contextvars`.
"""

from __future__ import annotations

import logging
import sys
from typing import Any

import structlog
from structlog.types import Processor

from veriagent.config.settings import get_settings

_configured: bool = False


def configure_logging() -> None:
    """Configure structlog + stdlib logging. Idempotent — safe to call repeatedly.

    Call once at process start (FastAPI lifespan or CLI entry).
    """
    global _configured
    if _configured:
        return

    settings = get_settings()
    level = getattr(logging, settings.log_level)

    timestamper = structlog.processors.TimeStamper(fmt="iso", utc=True)

    shared_processors: list[Processor] = [
        structlog.contextvars.merge_contextvars,
        structlog.processors.add_log_level,
        timestamper,
        structlog.processors.StackInfoRenderer(),
    ]

    renderer: Processor = (
        structlog.processors.JSONRenderer()
        if settings.log_format == "json"
        else structlog.dev.ConsoleRenderer(colors=True)
    )

    # Native structlog pipeline (for code that calls structlog.get_logger()).
    structlog.configure(
        processors=[
            *shared_processors,
            structlog.processors.format_exc_info,
            renderer,
        ],
        wrapper_class=structlog.make_filtering_bound_logger(level),
        context_class=dict,
        logger_factory=structlog.PrintLoggerFactory(file=sys.stderr),
        cache_logger_on_first_use=True,
    )

    # Bridge stdlib logging (uvicorn, langchain, etc.) into the same renderer
    # by attaching a ProcessorFormatter to the root handler.
    handler = logging.StreamHandler(stream=sys.stderr)
    handler.setFormatter(
        structlog.stdlib.ProcessorFormatter(
            processor=renderer,
            foreign_pre_chain=shared_processors,
        )
    )
    root = logging.getLogger()
    root.handlers = [handler]
    root.setLevel(level)

    _configured = True


def get_logger(name: str | None = None) -> Any:
    """Return a bound structlog logger.

    Returns ``Any`` because structlog's ``FilteringBoundLogger`` runtime type
    isn't expressible cleanly under ``mypy --strict`` without leaking generics
    into every call site. The logger interface (``info``, ``warning``, etc.)
    is stable in practice.
    """
    return structlog.get_logger(name)
