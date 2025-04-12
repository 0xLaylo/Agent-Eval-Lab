"""
Result validation
"""

from typing import Dict, Any

def validate_result(result: Dict[str, Any]) -> bool:
    """Validate evaluation result"""
    required_fields = ["scenario", "result"]
    return all(field in result for field in required_fields)

def validate_scenario(scenario: Dict[str, Any]) -> bool:
    """Validate scenario structure"""
    return "name" in scenario and "type" in scenario

