"""
Multi-turn conversation scenario
"""

from typing import Dict, Any, List

class MultiTurnScenario:
    def __init__(self, name: str, turns: List[Dict[str, str]]):
        self.name = name
        self.turns = turns

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "turns": self.turns,
            "type": "multi_turn"
        }

