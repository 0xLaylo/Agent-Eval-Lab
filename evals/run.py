"""
Evaluation runner
"""

import asyncio
from typing import Dict, Any, List
from scenarios.chat_scenario import ChatScenario
from runners.langgraph_runner import LangGraphRunner

async def run_evaluation(scenarios: List[Dict[str, Any]], runner) -> List[Dict[str, Any]]:
    """Run all evaluation scenarios"""
    results = []
    for scenario in scenarios:
        result = await runner.run(scenario)
        results.append(result)
    return results

