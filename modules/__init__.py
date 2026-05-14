"""
Smart Lab Report Analyzer - Core Modules Package
"""

from .reference_ranges import REFERENCE_RANGES, find_reference_range, get_effective_range, get_panels, get_all_tests
from .classification_engine import classify_result, determine_overall_status, get_status_color, get_status_bg_color, get_status_icon
from .text_parser import parse_lab_report_text
from .explanation_generator import generate_explanation

__all__ = [
    'REFERENCE_RANGES', 'find_reference_range', 'get_effective_range', 'get_panels', 'get_all_tests',
    'classify_result', 'determine_overall_status', 'get_status_color', 'get_status_bg_color', 'get_status_icon',
    'parse_lab_report_text', 'generate_explanation',
]
