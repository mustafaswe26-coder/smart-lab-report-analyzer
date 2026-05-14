"""
Normalize parsed numeric values to match canonical magnitude in ``reference_ranges``
before rule-based classification.

Some labs summarize CBC counts in thousands (e.g., WBC 8.9 → 8900 cells/µL,
Platelets 250 → 250,000 platelets per µL). When only the abbreviated number is
captured (< 1000), comparing it directly against full /µL reference limits
misclassifies healthy results.

This layer only adjusts preprocessing; OCR → parse → classify flow is unchanged.
"""

from typing import Optional, Tuple

from .reference_ranges import ReferenceRange

_TESTS_SCALED_THOUSANDS = frozenset({
    "White Blood Cells",
    "Platelets",
})

def _norm_unit(u: Optional[str]) -> str:
    if not u:
        return ""
    s = u.strip().lower().replace(" ", "")
    s = s.replace("μ", "u").replace("µ", "u")
    return s


def normalize_value_for_classification(
    ref: ReferenceRange,
    value: float,
    parsed_unit: Optional[str] = None,
) -> Tuple[float, bool]:
    """
    Align value with reference_ranges units for CBC absolute counts.

    Rule: White Blood Cells and Platelets with parsed value strictly below 1000
    are multiplied by 1000 (assume ×10³ omission). Optional third positional
    argument is accepted for callers passing parsed units without changing APIs.
    Returns (adjusted_value, was_scaled).
    """
    v = float(value)
    adjusted = False

    # Unit conversions (minimal, rule-based) to align with reference_ranges units
    pu = _norm_unit(parsed_unit)
    ru = _norm_unit(ref.unit)

    # g/L -> g/dL
    if pu == "g/l" and ru == "g/dl":
        v = v / 10.0
        adjusted = True

    # mg/L -> mg/dL
    if pu == "mg/l" and ru == "mg/dl":
        v = v / 10.0
        adjusted = True

    # mmol/L vs mEq/L (for common electrolytes, magnitude is usually treated as equivalent)
    if pu == "mmol/l" and ru == "meq/l":
        adjusted = True

    # Thousand-scale CBC counts
    if ref.test_name in _TESTS_SCALED_THOUSANDS and v < 1000:
        v = v * 1000.0
        adjusted = True

    return v, adjusted
