"""
Langfuse integration for trace collection
"""

from langfuse import Langfuse
from typing import Dict, Any

class LangfuseIntegration:
    def __init__(self, api_key: str, secret_key: str):
        self.langfuse = Langfuse(
            public_key=api_key,
            secret_key=secret_key
        )

    def trace_evaluation(self, scenario_name: str, result: Dict[str, Any]):
        """Create trace for evaluation result"""
        trace = self.langfuse.trace(name=f"eval_{scenario_name}")
        trace.update(output=result)
        return trace.id

