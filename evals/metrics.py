"""
Evaluation metrics
"""

from typing import Dict, Any, List

class MetricsCalculator:
    @staticmethod
    def calculate_accuracy(results: List[Dict[str, Any]]) -> float:
        """Calculate accuracy from results"""
        if not results:
            return 0.0
        correct = sum(1 for r in results if r.get("correct", False))
        return correct / len(results)

    @staticmethod
    def calculate_latency(results: List[Dict[str, Any]]) -> float:
        """Calculate average latency"""
        if not results:
            return 0.0
        latencies = [r.get("latency", 0.0) for r in results]
        return sum(latencies) / len(latencies)

    @staticmethod
    def calculate_throughput(results: List[Dict[str, Any]], duration: float) -> float:
        """Calculate requests per second"""
        if duration == 0:
            return 0.0
        return len(results) / duration

