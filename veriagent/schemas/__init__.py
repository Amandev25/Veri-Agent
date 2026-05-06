"""Pydantic v2 models for VeriAgent inputs, intermediate state, and outputs.

Re-exports the public surface so callers can do ``from veriagent.schemas import
DocumentUpload`` instead of reaching into submodules.
"""

from veriagent.schemas.cross_reference import CrossRefResult, FieldMatch
from veriagent.schemas.document import DocumentUpload
from veriagent.schemas.enums import DocType, Severity, Verdict
from veriagent.schemas.extraction import ExtractedFields, FieldExtraction
from veriagent.schemas.fraud import FraudSignal, FraudSignals
from veriagent.schemas.report import VerificationReport
from veriagent.schemas.validation import FieldIssue, ValidationResult

__all__ = [
    "CrossRefResult",
    "DocType",
    "DocumentUpload",
    "ExtractedFields",
    "FieldExtraction",
    "FieldIssue",
    "FieldMatch",
    "FraudSignal",
    "FraudSignals",
    "Severity",
    "ValidationResult",
    "Verdict",
    "VerificationReport",
]
