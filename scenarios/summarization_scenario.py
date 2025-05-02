"""
Summarization scenario
"""

from typing import Dict, Any

class SummarizationScenario:
    def __init__(self, name: str, text: str, max_length: int):
        self.name = name
        self.text = text
        self.max_length = max_length

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "text": self.text,
            "max_length": self.max_length,
            "type": "summarization"
        }

