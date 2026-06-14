# WorkBuddy Execution

Use this sequence when running the skill inside WorkBuddy.

## Goal

Produce a deterministic `认知变迁` webpage from WeChat Reading data in the same environment where the official WeChat Reading skill is already configured.

## Runtime sequence

1. Confirm that the official WeChat Reading skill is available.
2. Ask the user only for:
   - their WeChat Reading `API Key`
   - an optional custom page title if they want one
3. Use the official skill to gather:
   - bookshelf / read books
   - reading stats
   - notes and highlights
   - time-based or theme-based signals that reveal shifts in attention
4. Run the analysis step with `references/analysis_prompt.md`.
5. Save the structured result as a JSON payload.
6. Render the final webpage with:

```bash
python scripts/render_cognitive_shift.py --data <json-path> --output <html-path>
```

7. Return the final HTML path to the user.

## Output expectations

- The HTML should be standalone and directly previewable in a browser.
- The page should preserve the fixed visual structure and not be freely redesigned.
- The copy should feel like a clean, evidence-backed reading portrait, not a long report.
