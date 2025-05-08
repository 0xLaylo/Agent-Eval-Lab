"""
Translation scenario
"""

from typing import Dict, Any

class TranslationScenario:
    def __init__(self, name: str, source_text: str, target_language: str, expected_translation: str):
        self.name = name
        self.source_text = source_text
        self.target_language = target_language
        self.expected_translation = expected_translation

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "source_text": self.source_text,
            "target_language": self.target_language,
            "expected_translation": self.expected_translation,
            "type": "translation"
        }

