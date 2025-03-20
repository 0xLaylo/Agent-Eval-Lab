"""
Langfuse trace utilities
"""

from langfuse import Langfuse
from typing import Dict, Any

class TraceManager:
    def __init__(self, langfuse: Langfuse):
        self.langfuse = langfuse
        self.traces: Dict[str, Any] = {}

    def start_trace(self, name: str, metadata: Dict[str, Any] = None):
        """Start a new trace"""
        trace = self.langfuse.trace(name=name, metadata=metadata or {})
        self.traces[name] = trace
        return trace

    def end_trace(self, name: str, output: Any):
        """End a trace"""
        if name in self.traces:
            self.traces[name].update(output=output)

