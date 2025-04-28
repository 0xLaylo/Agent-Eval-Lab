"""
Anthropic runner
"""

from typing import Dict, Any
from runners.base_runner import BaseRunner

class AnthropicRunner(BaseRunner):
    def __init__(self, api_key: str):
        self.api_key = api_key

    async def run(self, scenario: Dict[str, Any]) -> Dict[str, Any]:
        """Run scenario with Anthropic"""
        return {
            "scenario": scenario.get("name"),
            "result": "success",
            "runner": "anthropic"
        }

    def get_name(self) -> str:
        return "anthropic"

