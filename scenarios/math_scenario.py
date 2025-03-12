"""
Math evaluation scenario
"""

from typing import Dict, Any

class MathScenario:
    def __init__(self, name: str, problem: str, expected_answer: float):
        self.name = name
        self.problem = problem
        self.expected_answer = expected_answer

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "problem": self.problem,
            "expected_answer": self.expected_answer,
            "type": "math"
        }

