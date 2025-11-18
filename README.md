# Motion Prompt to Template Generator

Generate editable Adobe After Effects–style or RunwayML JSON templates directly from natural language prompts.

## Project structure
- `motion_template_generator/`: Core Python package for parsing prompts and generating templates.
- `data/templates/`: Sample templates used as the basis for generation.
- `tests/`: Lightweight sanity tests for the parser and generator.

## Getting started
1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Generate a template from the command line:
   ```bash
   python -m motion_template_generator.cli "pulsing brand color text at the bottom for Runway"
   ```
   This writes `generated_template.json` based on the detected target (AE or RunwayML).

### Choosing a template target
- Force Adobe After Effects JSON:
  ```bash
  python -m motion_template_generator.cli "bold title" --template after_effects --output ae_title.json
  ```
- Force RunwayML JSON:
  ```bash
  python -m motion_template_generator.cli "calm center fade" --template runway_ml --output runway_title.json
  ```

## Prompt mapping
The parser uses spaCy with rule-based patterns to detect:
- **Colors**: common names mapped to hex values (`red`, `blue`, `green`, etc.).
- **Animation styles**: `fade`, `pulse`, `bounce`, `slide`, `wipe`, or `loop`.
- **Text positions**: `top`, `bottom`, `left`, `right`, `center`.
- **Mood hints**: `energetic`, `calm`, `playful`, `serious`, `futuristic`, `retro`.
- **Template hints**: mentions of `After Effects/AE` or `Runway/RunwayML`.

Example conversions:
- “pulsing brand color” → `animation_type: pulse`, palette includes detected color.
- “text anchored at the top” → text layer normalized position becomes `[0.5, 0.1]`.

## Samples
The bundled templates (`data/templates/after_effects.json`, `data/templates/runway_ml.json`) act as base files. Parsed instructions update:
- `controls.brand_color`, `controls.animation_type`, and `controls.text_position`.
- Text layer animation style and normalized position when available.
- Optional `metadata.mood` tag when a mood is detected.

## Developing
Run the tests locally to validate parsing and generation:
```bash
python -m pytest
```
