"""Schemas for fraud-detection signals and aggregated risk."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from veriagent.schemas.enums import Severity


class FraudSignal(BaseModel):
    """A single anomaly observed by the fraud-detection agent.

    ``code`` enumerates the detector type; ``score`` is the detector's own
    confidence in this specific signal.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    code: str = Field(
        ...,
        description="Detector code, e.g. 'COPY_MOVE_DETECTED', 'INCONSISTENT_FONT'.",
    )
    description: str
    severity: Severity
    score: float = Field(..., ge=0.0, le=1.0)


class FraudSignals(BaseModel):
    """All fraud signals collected for a single document, plus an aggregate score.

    ``llm_reasoning`` captures the LLM's explanation of why these signals,
    taken together, do or don't indicate fraud — separated from the raw
    signals so we can show provenance in the final report.
    """

    model_config = ConfigDict(extra="forbid")

    document_id: str
    signals: list[FraudSignal] = Field(default_factory=list)
    aggregate_risk: float = Field(..., ge=0.0, le=1.0)
    llm_reasoning: str | None = None
