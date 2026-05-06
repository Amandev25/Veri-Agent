"""HTTP routes."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, UploadFile, status

router = APIRouter()


@router.get("/health", tags=["meta"])
async def health() -> dict[str, str]:
    """Liveness probe.

    Intentionally unauthenticated and minimal — used by Docker/Kubernetes
    health checks and by the smoke test.
    """
    return {"status": "ok"}


@router.post(
    "/verify",
    tags=["verification"],
    status_code=status.HTTP_501_NOT_IMPLEMENTED,
)
async def verify(files: list[UploadFile]) -> dict[str, str]:
    """Submit one or more documents for end-to-end verification.

    Currently a stub. Will route uploads through the LangGraph orchestrator
    once agents are implemented (see ``veriagent.graph``).
    """
    # NOTE: ``files`` is consumed deliberately so type checkers don't flag the param,
    # and so future implementations have a clear hook. The 501 is the contract for now.
    _ = files
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Verification pipeline not yet implemented.",
    )
