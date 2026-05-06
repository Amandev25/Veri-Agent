"""Schemas describing inbound document uploads."""

from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field

from veriagent.schemas.enums import DocType


class DocumentUpload(BaseModel):
    """A single document submitted for verification.

    The actual bytes live on disk at ``storage_path`` rather than in this
    model — keeping pydantic objects small lets us pass them between agents
    cheaply, and lets the OCR/fraud agents stream from disk.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    document_id: str = Field(..., description="Stable identifier assigned at upload time.")
    declared_type: DocType = Field(
        default=DocType.UNKNOWN,
        description="Type the user said this is. The OCR agent may override after classification.",
    )
    filename: str = Field(..., description="Original filename from the upload.")
    content_type: str = Field(..., description="MIME type reported by the client.")
    size_bytes: int = Field(..., ge=0)
    storage_path: Path = Field(..., description="Local path where bytes were persisted.")
