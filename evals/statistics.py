"""
Statistical analysis utilities
"""

from typing import List
import statistics

def calculate_mean(values: List[float]) -> float:
    """Calculate mean"""
    return statistics.mean(values) if values else 0.0

def calculate_median(values: List[float]) -> float:
    """Calculate median"""
    return statistics.median(values) if values else 0.0

def calculate_stddev(values: List[float]) -> float:
    """Calculate standard deviation"""
    return statistics.stdev(values) if len(values) > 1 else 0.0

