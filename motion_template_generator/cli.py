from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional

from .generator import TemplateGenerator, TemplateRequest
from .parser import PromptParser


def build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate motion templates from natural language prompts.")
    parser.add_argument("prompt", help="Prompt describing the desired motion template")
    parser.add_argument(
        "--template",
        choices=["after_effects", "runway_ml"],
        help="Force a template type instead of auto-detecting.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("generated_template.json"),
        help="Path to write the generated template JSON.",
    )
    return parser


def main(args: Optional[list[str]] = None) -> None:
    parser = build_argument_parser()
    parsed_args = parser.parse_args(args)

    prompt_parser = PromptParser()
    template_generator = TemplateGenerator()

    parsed_prompt = prompt_parser.parse(parsed_args.prompt)
    request = TemplateRequest(
        prompt=parsed_args.prompt,
        template_type=parsed_args.template,
        output_path=parsed_args.output,
    )
    generated = template_generator.generate(request, parsed_prompt)
    saved_path = generated.save()
    print(f"Generated template saved to {saved_path}")


if __name__ == "__main__":
    main()
