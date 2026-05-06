"""Final verification report — JSON-serializable, also rendered as PDF."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from veriagent.schemas.cross_reference import CrossRefResult
from veriagent.schemas.enums import Verdict
from veriagent.schemas.extraction import ExtractedFields
from veriagent.schemas.fraud import FraudSignals
from veriagent.schemas.validation import ValidationResult


class VerificationReport(BaseModel):
    """End-to-end verification report.

    Carries every intermediate artifact (extractions, validations, cross-ref,
    fraud) so the report agent — and any downstream auditor — can trace the
    final ``verdict`` back to evidence rather than trusting a black-box score.
    """

    model_config = ConfigDict(extra="forbid")

    request_id: str = Field(..., description="Correlation id for this verification run.")
    generated_at: datetime
    verdict: Verdict
    confidence: float = Field(..., ge=0.0, le=1.0)
    extractions: list[ExtractedFields] = Field(default_factory=list)
    validations: list[ValidationResult] = Field(default_factory=list)
    cross_reference: CrossRefResult | None = None
    fraud: list[FraudSignals] = Field(default_factory=list)
    summary: str = Field(default="", description="LLM-generated narrative summary.")
