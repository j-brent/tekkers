---
name: tufte-knowledge
description: >
  Tufte visualization knowledge base — principles, book summaries, and scoring
  rubrics drawn from Edward Tufte's work. Used by all tufte-* agents to
  evaluate, explain, build, and rewrite data visualizations and presentations.
metadata:
  author: br
  version: "1.0"
---

# tufte-knowledge

Reference knowledge base for all tufte-* agents. Contains Tufte's core
principles, summaries of his four main books, and evaluation rubrics.

## Contents

```
principles/
  analytical-design.md    — Six principles of analytical design
  chartjunk.md            — Non-data ink, decoration, and visual clutter
  data-ink-ratio.md       — Maximize data-ink; erase non-data ink
  graphical-integrity.md  — Accurate representation of data in visual form
  lie-factor.md           — Measuring distortion: effect size vs. data size
  small-multiples.md      — Repeated visual structure across data slices
  sparklines.md           — Data-intense, word-sized graphics

books/
  vdqi.md                 — The Visual Display of Quantitative Information (2001)
  visual-explanations.md  — Visual Explanations (1997)
  beautiful-evidence.md   — Beautiful Evidence (2006)

rubrics/
  chart-evaluation.md     — Score any chart 1–5 across 10 criteria (max 50)
  presentation-audit.md   — Score a slide deck or document across 9 criteria (max 45)
```

## Knowledge Access

1. Knowledge files (always available): Read the files above. They cover the
   vast majority of tasks.

2. Source PDFs (if available): Check `$BRENT_RESOURCES/tufte/books/`.
   Only reach for these when the knowledge files don't cover what you need.

3. Web search (fallback): If neither knowledge files nor PDFs are available,
   use web search targeting authoritative sources for Tufte's work.
   Flag web-sourced claims as unverified.
