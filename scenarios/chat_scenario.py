"""
Chat evaluation scenario
"""

from typing import Dict, List, Any

class ChatScenario:
    def __init__(self, name: str):
        self.name = name
        self.messages: List[Dict[str, str]] = []

    def add_message(self, role: str, content: str):
        self.messages.append({"role": role, "content": content})

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "messages": self.messages
        }

