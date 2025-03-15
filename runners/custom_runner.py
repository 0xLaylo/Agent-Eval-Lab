"""
Custom agent runner adapter
"""

from typing import Dict, Any, Protocol

class AgentProtocol(Protocol):
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        ...

class CustomRunner:
    def __init__(self, agent: AgentProtocol):
        self.agent = agent

    async def run(self, scenario: Dict[str, Any]) -> Dict[str, Any]:
        """Run evaluation scenario with custom agent"""
        result = await self.agent.execute(scenario)
        return {
            "scenario": scenario.get("name"),
            "result": result,
            "runner": "custom"
        }

