from motion_template_generator.generator import TemplateGenerator, TemplateRequest
from motion_template_generator.parser import PromptParser


def test_parsing_extracts_core_fields():
    parser = PromptParser()
    parsed = parser.parse("pulsing blue text on the top for After Effects")

    assert "#5aa3ff" in parsed.colors
    assert "pulse" in parsed.animation_styles
    assert "top" in parsed.text_positions
    assert parsed.template_type == "after_effects"


def test_generator_applies_mappings(tmp_path):
    parser = PromptParser()
    generator = TemplateGenerator()

    prompt = "bright red bounce animation with text center for Runway"
    parsed = parser.parse(prompt)
    request = TemplateRequest(prompt=prompt, template_type=None, output_path=tmp_path / "template.json")
    generated = generator.generate(request, parsed)

    controls = generated.content["controls"]
    assert controls["brand_color"] == "#ff4d4d"
    assert controls["animation_type"] == "bounce"

    text_layers = [layer for layer in generated.content.get("composition", {}).get("layers", []) if layer.get("type") == "text"]
    if text_layers:
        assert text_layers[0].get("normalized_position") == [0.5, 0.5]

    generated.save()
    assert request.output_path.exists()
