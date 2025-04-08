"""
Base runner interface
"""

from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseRunner(ABC):
    @abstractmethod
    async def run(self, scenario: Dict[str, Any]) -> Dict[str, Any]:
        """Run evaluation scenario"""
        pass

    @abstractmethod
    def get_name(self) -> str:
        """Get runner name"""
        pass

