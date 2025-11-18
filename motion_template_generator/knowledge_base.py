from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

TEMPLATE_DIR = Path(__file__).resolve().parent.parent / "data" / "templates"


def load_template(template_name: str) -> Dict[str, Any]:
    """Load a JSON template by name from the bundled templates directory."""
    template_path = TEMPLATE_DIR / f"{template_name}.json"
    with template_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def available_templates() -> Dict[str, str]:
    """Return available template names keyed by their human readable title."""
    return {
        "after_effects": "Sample Adobe After Effects control JSON",
        "runway_ml": "Sample RunwayML JSON",
    }
