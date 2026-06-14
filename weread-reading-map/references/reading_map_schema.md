# Reading Map Schema

Use this schema for the final render payload.

## Rules

- Output JSON only.
- Keep all top-level keys present.
- Keep `core_themes` sorted by `weight` descending.
- Keep `theme_links` focused on the strongest 6-10 relationships.
- Keep language concise and concrete.

## Top-level fields

```json
{
  "title": "我的阅读版图",
  "generated_at": "",
  "profile_summary": "",
  "top_insights": [],
  "core_themes": [],
  "theme_links": [],
  "long_term_focus": [],
  "emerging_interest": ""
}
```

## Field constraints

### `title`

- Default: `我的阅读版图`

### `profile_summary`

- 1 sentence
- ideally <= 50 Chinese characters

### `generated_at`

- render timestamp shown in the footer
- preferred format: `YYYY.MM.DD`
- if omitted, the renderer may fill it automatically

### `top_insights`

- exactly 3 items
- each item should be a short, screenshot-friendly sentence

### `core_themes`

- 6-8 items
- sorted by `weight` descending

Each theme must contain:

```json
{
  "id": "theme_1",
  "name": "",
  "short_label": "",
  "summary": "",
  "keywords": [],
  "representative_books": [],
  "evidence_keywords": [],
  "weight": 0,
  "display_color": "#000000"
}
```

Constraints:

- `name`: full theme name
- `short_label`: short label used on the map, ideally 4-8 Chinese characters
- `summary`: 1 short sentence
- `keywords`: 3-6 items
- `representative_books`: 3-5 items
- `evidence_keywords`: 3-6 items
- `weight`: integer 1-100
- `display_color`: distinct hex color

### `theme_links`

- 6-10 items

Each link must contain:

```json
{
  "source": "theme_1",
  "target": "theme_2",
  "reason": "",
  "strength": 0
}
```

Constraints:

- `source` / `target`: must reference existing theme ids
- `reason`: short explanation of why the two themes connect
- `strength`: integer 1-5

### `long_term_focus`

- exactly 2 items
- each item should describe a stable long-term reading focus

### `emerging_interest`

- exactly 1 item
- describe one newer direction worth highlighting
