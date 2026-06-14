# WorkBuddy Execution Sequence

Use this runtime sequence when the skill is invoked inside WorkBuddy after the official WeChat Reading skill has already been configured.

## Goal

Turn the user's WeChat Reading account data into:

1. a structured JSON payload that follows `reading_map_schema.md`
2. a final standalone HTML page rendered from `assets/reading-map-template.html`

## Runtime Steps

### 1. Ask for the user's API key

Prompt only for the WeChat Reading `API Key` unless the user also asks to rename the page.

### 2. Collect source evidence through the official skill

Gather enough information to support:

- reading summary / statistics
- bookshelf / read books
- representative books
- highlights and notes
- recurring concepts, categories, authors, and patterns

Do not ask the model to infer everything from one thin source if richer evidence is available.

### 3. Normalize raw findings into a compact source block

Before running the analysis prompt, compress the fetched data into a readable source block such as:

- total books / days / hours / notes
- top categories
- top books by time or note density
- representative note clusters
- repeating keywords or concerns

The source block should be rich enough for analysis but smaller than the full raw dump.

### 4. Run the structured analysis prompt

Use `analysis_prompt.md`.

Replace `{{SOURCE_DATA}}` with the normalized source block from step 3.

Require JSON only.

### 5. Validate the payload mentally before rendering

Check:

- all required top-level keys exist
- `core_themes` has 6-8 items
- `top_insights` has 3 items
- `long_term_focus` has 2 items
- `theme_links` points to valid theme ids
- `display_color` is present for every theme

### 6. Render the page

Run:

```bash
python scripts/render_reading_map.py --data <payload.json> --output <final.html>
```

### 7. Deliver the result

Return the final HTML path.

Optionally also keep the payload JSON path for debugging or future extensions such as:

- 阅读母题
- 价值观变化追踪
- 阅读盲区
