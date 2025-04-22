"""
OpenAI runner
"""

from typing import Dict, Any
from runners.base_runner import BaseRunner

class OpenAIRunner(BaseRunner):
    def __init__(self, api_key: str):
        self.api_key = api_key

    async def run(self, scenario: Dict[str, Any]) -> Dict[str, Any]:
        """Run scenario with OpenAI"""
        return {
            "scenario": scenario.get("name"),
            "result": "success",
            "runner": "openai"
        }

    def get_name(self) -> str:
        return "openai"

