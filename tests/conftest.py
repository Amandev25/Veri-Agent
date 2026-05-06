"""Shared pytest fixtures."""

from __future__ import annotations

import os
from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient


@pytest.fixture(autouse=True, scope="session")
def _test_env() -> Iterator[None]:
    """Pin the runtime environment to ``test`` so settings load deterministically.

    Set early (session-scoped, autouse) so any module that imports
    :func:`veriagent.config.settings.get_settings` at collection time gets the
    right values. We avoid mutating GROQ_API_KEY in tests — agents that need
    real LLM calls should be marked and skipped without it.
    """
    os.environ.setdefault("ENV", "test")
    os.environ.setdefault("LOG_FORMAT", "console")
    yield


@pytest.fixture
def client() -> Iterator[TestClient]:
    """In-process HTTP client bound to a fresh FastAPI app.

    Imported inside the fixture so settings-affecting env vars from
    ``_test_env`` are in place before the app constructs its dependencies.
    """
    from veriagent.api.main import create_app

    app = create_app()
    with TestClient(app) as test_client:
        yield test_client
