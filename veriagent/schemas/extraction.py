"""Schemas for OCR and layout extraction output."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from veriagent.schemas.enums import DocType


class FieldExtraction(BaseModel):
    """A single extracted field with provenance.

    ``bbox`` is optional because plain Tesseract text extraction may not carry
    spatial info — only the LayoutLMv3 path produces bounding boxes.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    name: str = Field(..., description="Canonical field name, e.g. 'pan_number', 'dob'.")
    value: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    bbox: tuple[int, int, int, int] | None = Field(
        default=None,
        description="(x0, y0, x1, y1) pixel coordinates, when layout detection is used.",
    )


class ExtractedFields(BaseModel):
    """All fields extracted from a single document, plus the raw OCR text.

    ``raw_text`` is kept around so downstream agents (validator, fraud) can
    do their own LLM-based re-reads without re-running OCR.
    """

    model_config = ConfigDict(extra="forbid")

    document_id: str
    detected_type: DocType
    fields: list[FieldExtraction] = Field(default_factory=list)
    raw_text: str = Field(default="")
