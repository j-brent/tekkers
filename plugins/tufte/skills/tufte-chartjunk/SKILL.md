---
name: tufte-chartjunk
description: >
  Catalog every chartjunk element in a visualization by category (vibration,
  grids, ducks, 3D effects, borders, redundant legends) with removal
  instructions for each. Use when asked to find, list, or remove chartjunk,
  non-data ink, or unnecessary decoration from a chart. Trigger phrases include
  "what's the chartjunk in this", "find the non-data ink", "what should I
  remove", "clean up this chart", "identify the decoration".
metadata:
  author: br
  version: "1.0"
---

# Skill: tufte-chartjunk

Catalog every chartjunk element in a visualization by category, with specific removal instructions for each.

## Trigger
`/tufte-chartjunk`

## Steps

1. **Read the principle**: Read `../tufte-knowledge/principles/chartjunk.md` in full before doing anything else.

2. **Gather input**: If the user has provided a chart description, image, or code — use it. If no chart is provided, ask: "Please provide a chart description, image, or the code that generates the chart."

3. **Catalog by category**: For each of the 6 chartjunk categories defined in `../tufte-knowledge/principles/chartjunk.md`, identify whether instances are present:
   - Vibration / Optical Art
   - The Grid
   - The Duck
   - 3D Effects on 2D Data
   - Unnecessary Borders and Boxes
   - Redundant Legends

4. **For each identified element**:
   - Name the element precisely (e.g., "heavy gray background grid")
   - State which category it belongs to
   - Estimate the data-ink ratio impact (how much ink does this waste?)
   - Give the specific removal instruction (what to delete or replace)

5. **Estimate data-ink improvement**: After all removals, estimate what percentage of ink would be data-ink vs. non-data-ink.

6. **Output the catalog**: Use the structured format below.

## Output Format

```
## Chartjunk Catalog

### Input
[Brief description of what was evaluated]

### Chartjunk Found

#### Category: [Category Name]
- **Element**: [exact element name]
  - **Location**: [where in the chart]
  - **Impact**: [how it harms readability]
  - **Fix**: [exact removal or replacement instruction]

[Repeat for each category with findings]

### Categories with No Issues
- [Category name]: clean

### Data-Ink Impact
- Estimated current data-ink ratio: ~[X]%
- Estimated post-cleanup data-ink ratio: ~[X]%
- Key reference: data-ink-ratio principle

### Summary Fix List (ordered by impact)
1. [Highest-impact fix]
2. [Next fix]
...
```

## Knowledge Access

1. Knowledge files (always available): `../tufte-knowledge/` — principles, book summaries, rubrics.
   Use these first — they cover the vast majority of tasks.

2. Source PDFs (if available): Check `$BRENT_RESOURCES/tufte/books/`.
   Only reach for these when the knowledge files don't cover what you need.

3. Web search (fallback): If neither knowledge files nor PDFs are available,
   use web search targeting authoritative sources for Tufte's work.
   Flag web-sourced claims as unverified.

## Determinism Contract
Only catalog elements that are visible or described in the input. Do not assume additional chartjunk exists beyond what is provided. If the input is ambiguous about whether an element is present, note the ambiguity and ask.
