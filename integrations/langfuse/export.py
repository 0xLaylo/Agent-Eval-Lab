"""
Export evaluation results to Langfuse
"""

from langfuse import Langfuse
from typing import List, Dict, Any

class LangfuseExporter:
    def __init__(self, langfuse: Langfuse):
        self.langfuse = langfuse

    def export_results(self, results: List[Dict[str, Any]]):
        """Export evaluation results"""
        for result in results:
            trace = self.langfuse.trace(name=result.get("scenario"))
            trace.update(output=result)

