from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


PLACEHOLDER = "__COGNITIVE_SHIFT_DATA__"
REQUIRED_TOP_LEVEL_KEYS = {
    "title",
    "intro",
    "stages",
    "turning_points",
    "threads",
    "closing",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render the WeRead cognitive shift HTML from structured JSON data."
    )
    parser.add_argument("--data", required=True, help="Path to the cognitive-shift JSON payload.")
    parser.add_argument(
        "--template",
        default=str(
            Path(__file__).resolve().parent.parent
            / "assets"
            / "cognitive-shift-template.html"
        ),
        help="Path to the HTML template file.",
    )
    parser.add_argument("--output", required=True, help="Path to write the rendered HTML file.")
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

    if not isinstance(payload["intro"], dict):
        raise SystemExit("Payload must include an intro object.")
    if not isinstance(payload["stages"], list) or not payload["stages"]:
        raise SystemExit("Payload must include a non-empty stages list.")
    if not isinstance(payload["turning_points"], list) or not payload["turning_points"]:
        raise SystemExit("Payload must include a non-empty turning_points list.")
    if not isinstance(payload["threads"], dict):
        raise SystemExit("Payload must include a threads object.")
    if not isinstance(payload["closing"], dict):
        raise SystemExit("Payload must include a closing object.")

    for key in ("profile_summary", "stable_core", "emerging_shift"):
        if key not in payload["intro"]:
            raise SystemExit(f"Payload intro is missing key: {key}")

    for key in ("stable", "growing", "fading"):
        if key not in payload["threads"] or not isinstance(payload["threads"][key], list):
            raise SystemExit(f"Payload threads must include a {key} list.")

    for idx, stage in enumerate(payload["stages"], start=1):
        for key in ("id", "name", "period", "core_topics", "representative_books", "summary"):
            if key not in stage:
                raise SystemExit(f"Stage {idx} is missing key: {key}")

    for idx, turn in enumerate(payload["turning_points"], start=1):
        for key in ("id", "period", "from", "to", "change", "evidence_book", "evidence_note"):
            if key not in turn:
                raise SystemExit(f"Turning point {idx} is missing key: {key}")

    for key in ("summary", "final_takeaway"):
        if key not in payload["closing"]:
            raise SystemExit(f"Payload closing is missing key: {key}")


def normalize_payload(payload: dict) -> dict:
    normalized = dict(payload)
    normalized.setdefault("title", "我的认知变迁")
    return normalized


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
    payload = normalize_payload(payload)

    template = template_path.read_text(encoding="utf-8")
    rendered = render_html(template, payload)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")

    print(output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
