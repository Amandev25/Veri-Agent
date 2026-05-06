"""Enumerations shared across schemas.

Using ``str``-valued enums so values serialize cleanly into JSON without a
custom encoder, and so they round-trip through environment variables / CLI.
"""

from __future__ import annotations

from enum import Enum


class DocType(str, Enum):
    """Identity-document categories supported by VeriAgent.

    ``UNKNOWN`` is the default before the OCR / classification step labels a
    document, and the fallback when classification confidence is too low.
    """

    PAN = "PAN"
    AADHAAR = "AADHAAR"
    MARKSHEET = "MARKSHEET"
    UNKNOWN = "UNKNOWN"


class Verdict(str, Enum):
    """Final verification outcome.

    ``REVIEW`` exists deliberately: a binary PASS/FAIL hides cases where the
    pipeline is uncertain, which is exactly when a human should look.
    """

    PASS = "PASS"
    REVIEW = "REVIEW"
    FAIL = "FAIL"


class Severity(str, Enum):
    """Severity grading for validation issues and fraud signals."""

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
