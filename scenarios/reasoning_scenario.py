"""
Reasoning evaluation scenario
"""

from typing import Dict, Any

class ReasoningScenario:
    def __init__(self, name: str, problem: str, expected_reasoning: str):
        self.name = name
        self.problem = problem
        self.expected_reasoning = expected_reasoning

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "problem": self.problem,
            "expected_reasoning": self.expected_reasoning
        }

