from __future__ import annotations

import copy
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

from .knowledge_base import load_template
from .parser import ParsedPrompt


COLOR_PRIORITY = ["brand", "accent", "background"]
POSITION_MAPPING = {
    "center": [0.5, 0.5],
    "top": [0.5, 0.1],
    "bottom": [0.5, 0.9],
    "left": [0.1, 0.5],
    "right": [0.9, 0.5],
}
DEFAULT_TEMPLATE = "after_effects"


@dataclass
class TemplateRequest:
    prompt: str
    template_type: Optional[str] = None
    output_path: Optional[Path] = None


@dataclass
class GeneratedTemplate:
    content: Dict[str, Any]
    output_path: Optional[Path] = None

    def save(self) -> Path:
        if not self.output_path:
            raise ValueError("output_path must be provided to save the template")
        with self.output_path.open("w", encoding="utf-8") as file:
            json.dump(self.content, file, indent=2)
        return self.output_path


class TemplateGenerator:
    """Generate editable JSON templates for motion tools from prompts."""

    def __init__(self) -> None:
        self.base_templates = {
            name: load_template(name)
            for name in ("after_effects", "runway_ml")
        }

    def generate(self, request: TemplateRequest, parsed: ParsedPrompt) -> GeneratedTemplate:
        template_name = request.template_type or parsed.template_type or DEFAULT_TEMPLATE
        base_template = copy.deepcopy(self.base_templates[template_name])
        self._apply_colors(base_template, parsed.colors)
        self._apply_animation(base_template, parsed.animation_styles)
        self._apply_text_positions(base_template, parsed.text_positions)
        if parsed.mood:
            base_template.setdefault("metadata", {})["mood"] = parsed.mood
        return GeneratedTemplate(content=base_template, output_path=request.output_path)

    def _apply_colors(self, template: Dict[str, Any], colors: List[str]) -> None:
        if not colors:
            return
        for i, key in enumerate(COLOR_PRIORITY):
            if i < len(colors):
                template.setdefault("controls", {})[f"{key}_color"] = colors[i]
        template.setdefault("controls", {})["color_palette"] = colors

        primary = colors[0]
        if "composition" in template:
            for layer in template["composition"].get("layers", []):
                if layer.get("type") == "text":
                    layer["color"] = primary
                if layer.get("name", "").lower() == "background" and len(colors) > 1:
                    layer["color"] = colors[1]

        if "scene" in template:
            for track in template["scene"].get("tracks", []):
                if track.get("type") == "text":
                    track.setdefault("style", {})["fill"] = primary

    def _apply_animation(self, template: Dict[str, Any], animations: List[str]) -> None:
        if not animations:
            return
        main_animation = animations[0]
        controls = template.setdefault("controls", {})
        controls["animation_type"] = main_animation

        if "composition" in template:
            for layer in template["composition"].get("layers", []):
                if layer.get("type") == "text":
                    layer["animation"] = main_animation

        if "scene" in template:
            for track in template["scene"].get("tracks", []):
                if track.get("type") == "text":
                    track["effects"] = [main_animation]

    def _apply_text_positions(self, template: Dict[str, Any], positions: List[str]) -> None:
        if not positions:
            return
        position = positions[0]
        normalized = POSITION_MAPPING.get(position)
        if not normalized:
            return
        controls = template.setdefault("controls", {})
        controls["text_position"] = position

        if "composition" in template:
            for layer in template["composition"].get("layers", []):
                if layer.get("type") == "text":
                    layer["normalized_position"] = normalized

        if "scene" in template:
            for track in template["scene"].get("tracks", []):
                if track.get("type") == "text":
                    track["position"] = normalized
