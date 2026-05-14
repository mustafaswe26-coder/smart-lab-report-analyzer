"""
Text Parser - Smart Lab Report Analyzer
Parses raw text from lab reports into structured test results
"""

import re
from typing import List, Dict, Optional

from .reference_ranges import find_reference_range, get_effective_range, REFERENCE_RANGES


def parse_lab_report_text(raw_text: str) -> List[Dict]:
    """Parse raw lab report text into structured test results."""
    results = []
    # de-dupe by canonical matched test name when available
    seen_canonical = set()

    lines = [l.strip() for l in raw_text.replace('\r\n', '\n').split('\n') if l.strip()]

    for line in lines:
        parsed = _parse_line(line)
        if parsed:
            canonical = (parsed.get("matched_test_name") or parsed["test_name"]).strip().lower()
            if canonical and canonical not in seen_canonical:
                results.append(parsed)
                seen_canonical.add(canonical)

    # Also try table-style parsing
    table_results = _parse_table_format(raw_text)
    for tr in table_results:
        canonical = (tr.get("matched_test_name") or tr["test_name"]).strip().lower()
        if canonical and canonical not in seen_canonical:
            results.append(tr)
            seen_canonical.add(canonical)

    return results


def _parse_line(line: str) -> Optional[Dict]:
    """Parse a single line of lab report text."""
    # Pattern 1: TestName: Value Unit [ReferenceRange]
    colon_patterns = [
        # TestName: 13.5 g/dL [12.0-16.0]
        r'^([A-Za-z\s\-\(\)%]+?)\s*:\s*(\d+\.?\d*)\s*([a-zA-Z/%μµuL]+)?\s*[\[\(]?\s*(\d+\.?\d*)\s*[-–—]\s*(\d+\.?\d*)\s*[\]\)]?',
        # TestName: 13.5 g/dL
        r'^([A-Za-z\s\-\(\)%]+?)\s*:\s*(\d+\.?\d*)\s*([a-zA-Z/%μµuL]+)',
        # TestName: 13.5
        r'^([A-Za-z\s\-\(\)%]+?)\s*:\s*(\d+\.?\d*)',
    ]

    for pattern in colon_patterns:
        match = re.match(pattern, line)
        if match:
            test_name = match.group(1).strip()
            value = match.group(2)
            unit = match.group(3).strip() if len(match.groups()) >= 3 and match.group(3) else None
            ref_low = float(match.group(4)) if len(match.groups()) >= 4 and match.group(4) else None
            ref_high = float(match.group(5)) if len(match.groups()) >= 5 and match.group(5) else None

            ref = find_reference_range(test_name)
            if ref or _is_likely_test_name(test_name):
                effective = get_effective_range(ref) if ref else {}
                return {
                    "test_name": test_name,
                    "matched_test_name": ref.test_name if ref else None,
                    "value": value,
                    "unit": unit or (ref.unit if ref else None),
                    "reference_low": ref_low or effective.get("low"),
                    "reference_high": ref_high or effective.get("high"),
                }

    # Try space/tab delimited
    space_patterns = [
        # TestName Value Unit [Low-High]
        r'^([A-Za-z\s\-\(\)%]+?)\s+(\d+\.?\d*)\s+([a-zA-Z/%μµuL]+)\s*[\[\(]?\s*(\d+\.?\d*)\s*[-–—]\s*(\d+\.?\d*)\s*[\]\)]?',
        # TestName Value Unit
        r'^([A-Za-z\s\-\(\)%]+?)\s+(\d+\.?\d*)\s+([a-zA-Z/%μµuL]+)',
    ]

    for pattern in space_patterns:
        match = re.match(pattern, line)
        if match:
            test_name = match.group(1).strip()
            value = match.group(2)
            unit = match.group(3).strip() if match.group(3) else None
            ref_low = float(match.group(4)) if len(match.groups()) >= 4 and match.group(4) else None
            ref_high = float(match.group(5)) if len(match.groups()) >= 5 and match.group(5) else None

            ref = find_reference_range(test_name)
            if ref or _is_likely_test_name(test_name):
                effective = get_effective_range(ref) if ref else {}
                return {
                    "test_name": test_name,
                    "matched_test_name": ref.test_name if ref else None,
                    "value": value,
                    "unit": unit or (ref.unit if ref else None),
                    "reference_low": ref_low or effective.get("low"),
                    "reference_high": ref_high or effective.get("high"),
                }

    # Try pipe-delimited
    if "|" in line:
        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 2:
            test_name = parts[0].strip()
            value_match = re.search(r'(\d+\.?\d*)', parts[1])
            if value_match:
                unit_match = re.search(r'\d+\.?\d*\s*([a-zA-Z/%μµuL]+)', parts[1])
                ref = find_reference_range(test_name)
                ref_low = ref_high = None

                if len(parts) >= 3:
                    for p in parts:
                        range_match = re.search(r'(\d+\.?\d*)\s*[-–—]\s*(\d+\.?\d*)', p)
                        if range_match:
                            ref_low = float(range_match.group(1))
                            ref_high = float(range_match.group(2))
                            break

                if ref or _is_likely_test_name(test_name):
                    effective = get_effective_range(ref) if ref else {}
                    return {
                        "test_name": test_name,
                        "matched_test_name": ref.test_name if ref else None,
                        "value": value_match.group(1),
                        "unit": unit_match.group(1).strip() if unit_match else (ref.unit if ref else None),
                        "reference_low": ref_low or effective.get("low"),
                        "reference_high": ref_high or effective.get("high"),
                    }

    return None


def _parse_table_format(raw_text: str) -> List[Dict]:
    """Parse table format (multiple columns)."""
    results = []
    lines = [l.strip() for l in raw_text.replace('\r\n', '\n').split('\n') if l.strip()]

    for line in lines:
        parts = [p.strip() for p in re.split(r'\s{2,}|\t', line) if p.strip()]
        if len(parts) >= 2:
            test_name = parts[0]
            ref = find_reference_range(test_name)
            if ref:
                for i in range(1, len(parts)):
                    value_match = re.match(r'^(\d+\.?\d*)', parts[i])
                    if value_match:
                        unit_match = re.search(r'\d+\.?\d*\s*([a-zA-Z/%μµuL]+)', parts[i])
                        effective = get_effective_range(ref)
                        results.append({
                            "test_name": test_name,
                            "matched_test_name": ref.test_name,
                            "value": value_match.group(1),
                            "unit": unit_match.group(1).strip() if unit_match else ref.unit,
                            "reference_low": effective.get("low"),
                            "reference_high": effective.get("high"),
                        })
                        break

    return results


def _is_likely_test_name(name: str) -> bool:
    """Check if a string looks like a test name."""
    normalized = name.lower().strip()
    if len(normalized) < 2:
        return False
    if normalized.isdigit():
        return False
    return any(
        any(abbr.lower() == normalized for abbr in ref.abbreviations) or ref.test_name.lower() == normalized
        for ref in REFERENCE_RANGES
    )
