"""
Evaluation report generator
"""

from typing import Dict, Any, List
import json

class ReportGenerator:
    def __init__(self):
        self.results: List[Dict[str, Any]] = []

    def add_result(self, result: Dict[str, Any]):
        """Add evaluation result"""
        self.results.append(result)

    def generate_json(self) -> str:
        """Generate JSON report"""
        return json.dumps({
            "total": len(self.results),
            "results": self.results
        }, indent=2)

    def generate_summary(self) -> Dict[str, Any]:
        """Generate summary statistics"""
        if not self.results:
            return {}
        
        passed = sum(1 for r in self.results if r.get("passed", False))
        total_latency = sum(r.get("latency", 0.0) for r in self.results)
        
        return {
            "total": len(self.results),
            "passed": passed,
            "failed": len(self.results) - passed,
            "avg_latency": total_latency / len(self.results) if self.results else 0.0
        }

