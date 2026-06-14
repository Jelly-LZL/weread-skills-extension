from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import sys


PLACEHOLDER = "__READING_MAP_DATA__"
REQUIRED_TOP_LEVEL_KEYS = {
    "title",
    "profile_summary",
    "top_insights",
    "core_themes",
    "theme_links",
    "long_term_focus",
    "emerging_interest",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render the WeRead reading map HTML from structured JSON data."
    )
    parser.add_argument("--data", required=True, help="Path to the reading-map JSON payload.")
    parser.add_argument(
        "--template",
        default=str(Path(__file__).resolve().parent.parent / "assets" / "reading-map-template.html"),
        help="Path to the HTML template file.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Path to write the rendered HTML file.",
    )
    return parser.parse_args()


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON in {path}: {exc}") from exc


def validate_payload(payload: dict) -> None:
    missing = sorted(REQUIRED_TOP_LEVEL_KEYS - payload.keys())
    if missing:
        raise SystemExit(f"Payload is missing required keys: {', '.join(missing)}")
    if not isinstance(payload["core_themes"], list) or not payload["core_themes"]:
        raise SystemExit("Payload must include a non-empty core_themes list.")
    if not isinstance(payload["theme_links"], list):
        raise SystemExit("Payload must include a theme_links list.")


def enrich_payload(payload: dict) -> dict:
    enriched = dict(payload)
    if not enriched.get("generated_at"):
        enriched["generated_at"] = datetime.now().strftime("%Y.%m.%d")
    return enriched


def render_html(template: str, payload: dict) -> str:
    if PLACEHOLDER not in template:
        raise SystemExit(f"Template does not contain placeholder {PLACEHOLDER}.")
    rendered_data = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return template.replace(PLACEHOLDER, rendered_data)


def main() -> int:
    args = parse_args()
    data_path = Path(args.data).resolve()
    template_path = Path(args.template).resolve()
    output_path = Path(args.output).resolve()

    if not data_path.exists():
        raise SystemExit(f"Data file not found: {data_path}")
    if not template_path.exists():
        raise SystemExit(f"Template file not found: {template_path}")

    payload = load_json(data_path)
    validate_payload(payload)
    payload = enrich_payload(payload)

    template = template_path.read_text(encoding="utf-8")
    rendered = render_html(template, payload)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")

    print(output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
