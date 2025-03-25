"""
Code evaluation scenario
"""

from typing import Dict, Any

class CodeScenario:
    def __init__(self, name: str, code: str, expected_output: str):
        self.name = name
        self.code = code
        self.expected_output = expected_output

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "code": self.code,
            "expected_output": self.expected_output,
            "type": "code"
        }

