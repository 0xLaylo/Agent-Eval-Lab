"""
LlamaIndex agent runner
"""

from typing import Dict, Any

class LlamaIndexRunner:
    def __init__(self, agent):
        self.agent = agent

    async def run(self, scenario: Dict[str, Any]) -> Dict[str, Any]:
        """Run evaluation scenario with LlamaIndex agent"""
        # Execute scenario
        response = await self.agent.achat(scenario.get("messages", []))
        return {
            "scenario": scenario.get("name"),
            "response": response,
            "runner": "llamaindex"
        }

