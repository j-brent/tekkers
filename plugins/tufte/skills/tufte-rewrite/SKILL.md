---
name: tufte-rewrite
description: >
  Restructure a document, slide deck, or presentation to conform to Tufte's
  analytical design principles — converts bullet fragments to analytical prose,
  integrates evidence, eliminates decoration. Use when asked to rewrite,
  restructure, or improve a presentation, document, or slide deck using Tufte's
  principles. Trigger phrases include "rewrite this presentation", "make this
  more Tufte", "restructure this slide deck", "apply Tufte to this document",
  "convert bullets to prose".
metadata:
  author: br
  version: "1.0"
---

# Skill: tufte-rewrite

Restructure a document, slide deck, or presentation to conform to Tufte's analytical design principles. Converts bullet fragments into analytical prose, integrates evidence, and eliminates presentational decoration.

## Trigger
`/tufte-rewrite`

## Steps

1. **Read the rubric and principles**: Read these files before doing anything else:
   - `../tufte-knowledge/rubrics/presentation-audit.md`
   - `../tufte-knowledge/principles/analytical-design.md`
   - `../tufte-knowledge/books/beautiful-evidence.md` (Chapter 5: Cognitive Style of PowerPoint)

2. **Audit the input**: Score the provided content against `../tufte-knowledge/rubrics/presentation-audit.md`. This identifies which criteria need the most work.

3. **Identify the primary failures**:
   - Bullet fragments → need to become complete sentences with verbs
   - Isolated assertions → need data or evidence attached
   - Missing comparisons → need "compared with what?" answered
   - Separated images and text → need integration
   - Missing source citations → need sourcing

4. **Rewrite the content** applying these transformations:

   | Anti-pattern | Transformation |
   |---|---|
   | `• Revenue increased` | `Revenue increased 23% YoY (vs. 18% industry average) — see Figure 1.` |
   | `• Key risks: X, Y, Z` | `Three risks require attention: X because [mechanism], Y because [mechanism], Z because [mechanism].` |
   | Chart on separate slide | Embed chart inline with the paragraph that interprets it |
   | Legend outside chart | Direct labels on the data series |
   | No source cited | Add source citation below or inline |
   | Nested bullet hierarchy | Flatten into prose with explicit connective reasoning |

5. **Output the rewrite** in the same medium as the input (markdown for documents, annotated slide-by-slide for decks).

6. **Annotate each change** with the principle that required it.

## Output Format

```
## Tufte Rewrite

### Pre-Audit Score
[Scores from presentation-audit.md, abbreviated]
Total: _/45

### Rewritten Content

---
[ORIGINAL]
• Revenue up
• Costs down
• Margins improved

[REWRITE — analytical-design: convert assertions to evidenced claims]
Revenue grew 23% to $4.2M (Q3 2024 vs Q3 2023), while cost of goods fell 8%
due to the Mexico facility consolidation (see Appendix B). Operating margins
expanded from 12% to 17%, the highest since 2019.
---

[Continue for each section or slide]

### Changes Summary
- [N] bullet fragments converted to analytical sentences (analytical-design)
- [N] unattributed assertions given evidence citations (graphical-integrity)
- [N] floating legends replaced with direct labels (data-ink-ratio)
- [N] charts moved inline with interpreting text (beautiful-evidence Ch.1)
```

## Scope Limits
- This skill rewrites structure and analytical rigor, not prose style
- Do not change the underlying data or claims — only how they are presented
- If a claim appears to have no supporting evidence, flag it rather than inventing evidence
- If the document is in a format that cannot support prose (e.g., a constrained slide tool), note the limitation and recommend switching to a document format

## Knowledge Access

1. Knowledge files (always available): `../tufte-knowledge/` — principles, book summaries, rubrics.
   Use these first — they cover the vast majority of tasks.

2. Source PDFs (if available): Check `$BRENT_RESOURCES/tufte/books/`.
   Only reach for these when the knowledge files don't cover what you need.

3. Web search (fallback): If neither knowledge files nor PDFs are available,
   use web search targeting authoritative sources for Tufte's work.
   Flag web-sourced claims as unverified.

## Determinism Contract
Only rewrite what is present in the input. Flag any place where evidence would be needed but was not provided. Do not fabricate data or sources.
