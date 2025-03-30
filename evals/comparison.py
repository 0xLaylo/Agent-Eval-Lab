"""
Comparison utilities
"""

from typing import Any

def compare_outputs(actual: Any, expected: Any) -> bool:
    """Compare actual and expected outputs"""
    return actual == expected

def calculate_similarity(str1: str, str2: str) -> float:
    """Calculate string similarity"""
    # Simple similarity calculation
    if str1 == str2:
        return 1.0
    return 0.0

