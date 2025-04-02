"""
Tool use evaluation scenario
"""

from typing import Dict, Any, List

class ToolUseScenario:
    def __init__(self, name: str, tools: List[str], expected_tool_calls: List[str]):
        self.name = name
        self.tools = tools
        self.expected_tool_calls = expected_tool_calls

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "tools": self.tools,
            "expected_tool_calls": self.expected_tool_calls,
            "type": "tool_use"
        }

