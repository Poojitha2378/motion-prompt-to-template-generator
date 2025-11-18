from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional

import spacy
from spacy.language import Language


@dataclass
class ParsedPrompt:
    colors: List[str]
    animation_styles: List[str]
    text_positions: List[str]
    mood: Optional[str]
    template_type: Optional[str]


COLOR_KEYWORDS = {
    "red": "#ff4d4d",
    "blue": "#5aa3ff",
    "green": "#5ad67d",
    "yellow": "#f5e050",
    "purple": "#b57edc",
    "orange": "#ff9c52",
    "black": "#000000",
    "white": "#ffffff",
}

ANIMATION_KEYWORDS = {
    "fade": "fade",
    "pulse": "pulse",
    "pulsing": "pulse",
    "bounce": "bounce",
    "slide": "slide",
    "wipe": "wipe",
    "loop": "loop",
}

POSITION_KEYWORDS = {
    "center": "center",
    "centre": "center",
    "top": "top",
    "bottom": "bottom",
    "left": "left",
    "right": "right",
    "upper": "top",
    "lower": "bottom",
}

TEMPLATE_HINTS = {
    "after effects": "after_effects",
    "ae": "after_effects",
    "runway": "runway_ml",
    "runwayml": "runway_ml",
}

MOOD_HINTS = {
    "energetic": "energetic",
    "calm": "calm",
    "playful": "playful",
    "serious": "serious",
    "futuristic": "futuristic",
    "retro": "retro",
}


class PromptParser:
    """Parse natural language prompts into structured template directives."""

    def __init__(self, nlp: Optional[Language] = None) -> None:
        self.nlp = nlp or self._build_nlp()

    def parse(self, prompt: str) -> ParsedPrompt:
        doc = self.nlp(prompt.lower())
        colors = self._extract_matches(doc, COLOR_KEYWORDS)
        animation_styles = self._extract_matches(doc, ANIMATION_KEYWORDS)
        text_positions = self._extract_matches(doc, POSITION_KEYWORDS)
        mood = self._extract_first_match(doc, MOOD_HINTS)
        template_type = self._extract_first_match(doc, TEMPLATE_HINTS)
        return ParsedPrompt(
            colors=colors,
            animation_styles=animation_styles,
            text_positions=text_positions,
            mood=mood,
            template_type=template_type,
        )

    def _extract_matches(self, doc, mapping: Dict[str, str]) -> List[str]:
        values: List[str] = []
        for token in doc:
            if token.text in mapping:
                values.append(mapping[token.text])
        return values

    def _extract_first_match(self, doc, mapping: Dict[str, str]) -> Optional[str]:
        matches = self._extract_matches(doc, mapping)
        return matches[0] if matches else None

    def _build_nlp(self) -> Language:
        nlp = spacy.blank("en")
        ruler = nlp.add_pipe("entity_ruler")
        patterns = []
        for keyword in list(COLOR_KEYWORDS) + list(ANIMATION_KEYWORDS) + list(POSITION_KEYWORDS):
            patterns.append({"label": "MATCH", "pattern": keyword})
        for phrase in TEMPLATE_HINTS:
            patterns.append({"label": "TEMPLATE", "pattern": phrase})
        ruler.add_patterns(patterns)
        return nlp
