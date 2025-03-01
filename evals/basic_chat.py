"""
Basic Chat Evaluation Scenario
"""

from typing import Dict, Any
from langfuse import Langfuse

langfuse = Langfuse()


class BasicChatEval:
    def __init__(self):
        self.scenarios = []

    def add_scenario(self, name: str, messages: list[Dict[str, str]]):
        self.scenarios.append({
            "name": name,
            "messages": messages
        })

    async def run(self, agent) -> Dict[str, Any]:
        results = []
        for scenario in self.scenarios:
            trace = langfuse.trace(name=scenario["name"])
            response = await agent.chat(scenario["messages"])
            trace.update(output=response)
            results.append({
                "scenario": scenario["name"],
                "response": response,
                "trace_id": trace.id
            })
        return {"results": results}

