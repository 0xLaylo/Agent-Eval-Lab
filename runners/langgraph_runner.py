"""
LangGraph agent runner
"""

from typing import Dict, Any
from langgraph import StateGraph

class LangGraphRunner:
    def __init__(self, graph: StateGraph):
        self.graph = graph

    async def run(self, scenario: Dict[str, Any]) -> Dict[str, Any]:
        """Run evaluation scenario with LangGraph agent"""
        # Execute scenario
        result = await self.graph.ainvoke(scenario)
        return {
            "scenario": scenario.get("name"),
            "result": result,
            "runner": "langgraph"
        }

