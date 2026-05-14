"""
Classification Engine - Smart Lab Report Analyzer
Classifies test results as CRITICAL LOW, LOW, NORMAL, HIGH, or CRITICAL HIGH.
"""

from dataclasses import dataclass
from typing import Optional, Dict, List

from .reference_ranges import find_reference_range, get_effective_range
from .value_normalization import normalize_value_for_classification


@dataclass
class ClassificationResult:
    status: str  # CRITICAL_LOW, LOW, NORMAL, HIGH, CRITICAL_HIGH, INVALID
    reference_range: Dict[str, Optional[float]]
    normalized_value: float  # magnitude aligned with ``reference_ranges`` units before thresholds
    critical_range: Optional[Dict[str, Optional[float]]] = None
    is_borderline: bool = False
    matched_test_name: Optional[str] = None
    unit: Optional[str] = None


def _is_unrealistic_value(
    unit: str,
    value: float,
    low: float,
    high: float,
    critical_low: Optional[float],
    critical_high: Optional[float],
) -> bool:
    """
    Detect obvious OCR/unit mistakes using only configured ranges (no per-test hardcoding).

    Example: Total Protein = 18 g/dL is likely an input/unit mistake relative to a normal high of 8.3.
    """
    if value < 0:
        return True

    base_max = critical_high if critical_high is not None else high
    if base_max is None:
        return False

    unit_l = (unit or "").strip().lower()

    # Tighten for g/dL measures to catch common order-of-magnitude mistakes.
    if unit_l == "g/dl":
        max_reasonable = max(base_max * 2.0, base_max + 5.0)
        return value > max_reasonable

    # Default broad headroom (still blocks absurd outliers due to OCR glitches).
    max_reasonable = max(base_max * 5.0, base_max + (abs(base_max) if base_max else 100.0))
    return value > max_reasonable


def classify_result(
    test_name: str,
    value: float,
    gender: Optional[str] = None,
    parsed_unit: Optional[str] = None,
) -> Optional[ClassificationResult]:
    """Classify using normal and critical ranges for each mapped test."""
    ref = find_reference_range(test_name, gender)
    if not ref:
        return None

    assessed, _scaled = normalize_value_for_classification(ref, value, parsed_unit)

    effective = get_effective_range(ref, gender)
    low = effective["low"]
    high = effective["high"]
    critical_low = effective.get("critical_low")
    critical_high = effective.get("critical_high")

    status = "NORMAL"
    is_borderline = False  # kept for response compatibility

    if _is_unrealistic_value(ref.unit, assessed, low, high, critical_low, critical_high):
        status = "INVALID"
    else:
        # Rule order (dynamic per test from configured ranges):
        # 1) <= critical_low -> CRITICAL_LOW
        # 2) < low          -> LOW
        # 3) >= critical_high -> CRITICAL_HIGH
        # 4) > high         -> HIGH
        # 5) otherwise      -> NORMAL
        if critical_low is not None and assessed <= critical_low:
            status = "CRITICAL_LOW"
        elif assessed < low:
            status = "LOW"
        elif critical_high is not None and assessed >= critical_high:
            status = "CRITICAL_HIGH"
        elif assessed > high:
            status = "HIGH"

    critical_range = None
    if critical_low is not None or critical_high is not None:
        critical_range = {"low": critical_low, "high": critical_high}

    return ClassificationResult(
        status=status,
        reference_range={"low": low, "high": high},
        normalized_value=assessed,
        critical_range=critical_range,
        is_borderline=is_borderline,
        matched_test_name=ref.test_name,
        unit=ref.unit,
    )


def determine_overall_status(results: List[Dict]) -> str:
    """Determine overall health status from a collection of results."""
    if any(r.get("status") in ("CRITICAL_LOW", "CRITICAL_HIGH") for r in results):
        return "critical"
    if any(r.get("status") in ("HIGH", "LOW", "INVALID") for r in results):
        return "attention"
    return "normal"


def get_status_color(status: str) -> str:
    """Get color for status."""
    colors = {
        "NORMAL": "#22c55e",
        "LOW": "#f97316",
        "HIGH": "#f97316",
        "CRITICAL_LOW": "#ef4444",
        "CRITICAL_HIGH": "#ef4444",
        "INVALID": "#6b7280",
    }
    return colors.get(status, "#6b7280")


def get_status_bg_color(status: str) -> str:
    """Get background color for status."""
    colors = {
        "NORMAL": "#f0fdf4",
        "LOW": "#fff7ed",
        "HIGH": "#fff7ed",
        "CRITICAL_LOW": "#fef2f2",
        "CRITICAL_HIGH": "#fef2f2",
        "INVALID": "#f3f4f6",
    }
    return colors.get(status, "#f3f4f6")


def get_status_icon(status: str) -> str:
    """Get icon emoji for status."""
    icons = {
        "NORMAL": "✅",
        "LOW": "⬇️",
        "HIGH": "⬆️",
        "CRITICAL_LOW": "🚨⬇️",
        "CRITICAL_HIGH": "🚨⬆️",
        "INVALID": "⚠️",
    }
    return icons.get(status, "❓")
