"""
Result aggregation
"""

from typing import List, Dict, Any

def aggregate_results(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Aggregate evaluation results"""
    if not results:
        return {}
    
    total = len(results)
    passed = sum(1 for r in results if r.get("passed", False))
    
    return {
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "pass_rate": passed / total if total > 0 else 0.0
    }

