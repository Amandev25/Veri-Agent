"""Schemas for cross-document field comparison results."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class FieldMatch(BaseModel):
    """Comparison of a single field across multiple documents.

    ``similarity`` uses fuzzy matching (rapidfuzz) for strings and exact
    equality for normalized identifiers — encoded by the cross-reference agent
    into a single 0-1 score.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    field: str
    values_by_doc: dict[str, str] = Field(
        default_factory=dict,
        description="Map from document_id to the value found in that document.",
    )
    similarity: float = Field(..., ge=0.0, le=1.0)
    matches: bool = Field(..., description="Whether values agree above the configured threshold.")


class CrossRefResult(BaseModel):
    """Aggregate cross-reference outcome across all uploaded documents."""

    model_config = ConfigDict(extra="forbid")

    document_ids: list[str]
    matches: list[FieldMatch] = Field(default_factory=list)
    overall_consistency: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Mean similarity across all compared fields.",
    )
