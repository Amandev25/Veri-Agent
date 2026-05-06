"""Smoke tests — the FastAPI app boots and exposes the documented stubs."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_health_returns_ok(client: TestClient) -> None:
    """`/health` must return 200 with a stable, machine-readable body."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_verify_returns_not_implemented(client: TestClient) -> None:
    """`/verify` is a stub until the LangGraph orchestrator is wired up."""
    response = client.post(
        "/verify",
        files={"files": ("dummy.jpg", b"x", "image/jpeg")},
    )
    assert response.status_code == 501


def test_version_is_exposed() -> None:
    """The package exposes ``__version__`` for the CLI and the OpenAPI schema."""
    import veriagent

    assert isinstance(veriagent.__version__, str)
    assert veriagent.__version__
