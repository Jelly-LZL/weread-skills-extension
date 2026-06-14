# Cognitive Shift Schema

Use this schema for the final render payload.

## Rules

- Output JSON only.
- Keep all top-level keys present.
- Keep `stages` in chronological order.
- Keep `turning_points` focused on the most meaningful changes.
- Keep language concise, concrete, and suitable for direct webpage display.

## Top-level fields

```json
{
  "title": "我的认知变迁",
  "intro": {},
  "stages": [],
  "turning_points": [],
  "threads": {},
  "closing": {}
}
```

## Field constraints

### `title`

- Default: `我的认知变迁`

### `intro`

```json
{
  "profile_summary": "",
  "stable_core": "",
  "emerging_shift": ""
}
```

Constraints:

- `profile_summary`: 1 sentence, ideally <= 55 Chinese characters
- `stable_core`: 1 sentence about what stayed consistent
- `emerging_shift`: 1 sentence about the newest direction

### `stages`

- 3-5 items
- chronological from early to recent

Each stage must contain:

```json
{
  "id": "stage_1",
  "name": "",
  "period": "",
  "core_topics": [],
  "representative_books": [],
  "summary": ""
}
```

Constraints:

- `name`: short stage name, ideally <= 12 Chinese characters
- `period`: concise readable time range
- `core_topics`: 2-3 items
- `representative_books`: 2-3 items
- `summary`: 1 short sentence

### `turning_points`

- ideally exactly 3 items

Each turning point must contain:

```json
{
  "id": "turn_1",
  "period": "",
  "from": "",
  "to": "",
  "change": "",
  "evidence_book": "",
  "evidence_note": ""
}
```

Constraints:

- `from` / `to`: concise direction labels, ideally 4-8 Chinese characters
- `change`: 1 short sentence describing what changed
- `evidence_book`: 1 book title
- `evidence_note`: 1 short evidence sentence

### `threads`

```json
{
  "stable": [],
  "growing": [],
  "fading": []
}
```

Constraints:

- keep all three keys
- each list should contain 1-2 items
- `stable`: recurring concerns that stayed present
- `growing`: themes that became stronger in recent years
- `fading`: themes that clearly lost centrality

### `closing`

```json
{
  "summary": "",
  "final_takeaway": ""
}
```

Constraints:

- `summary`: 1 reflective summary sentence
- `final_takeaway`: 1 short concluding line, strong enough for visual highlight
