"""
Question answering scenario
"""

from typing import Dict, Any

class QAScenario:
    def __init__(self, name: str, question: str, expected_answer: str):
        self.name = name
        self.question = question
        self.expected_answer = expected_answer

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "question": self.question,
            "expected_answer": self.expected_answer,
            "type": "qa"
        }

