"""Schemas for per-document validation output."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from veriagent.schemas.enums import Severity


class FieldIssue(BaseModel):
    """A specific problem found while validating a single field.

    ``code`` is machine-readable so downstream code (or the report agent) can
    branch on the issue without parsing prose.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    field: str
    code: str = Field(..., description="Machine-readable code, e.g. 'PAN_CHECKSUM_FAIL'.")
    message: str = Field(..., description="Human-readable explanation.")
    severity: Severity


class ValidationResult(BaseModel):
    """Aggregate result of running regex / checksum / LLM-semantic checks."""

    model_config = ConfigDict(extra="forbid")

    document_id: str
    is_valid: bool = Field(..., description="True iff no HIGH-severity issues remain.")
    issues: list[FieldIssue] = Field(default_factory=list)
    notes: str | None = Field(default=None, description="Free-form LLM commentary, optional.")
