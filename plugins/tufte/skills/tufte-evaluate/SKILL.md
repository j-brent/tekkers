---
name: tufte-evaluate
description: >
  Score a chart or visualization against the Tufte evaluation rubric (10
  criteria, 50-point scale). Use when asked to evaluate, grade, critique, or
  audit a chart for data-ink quality, chartjunk, graphical integrity, or
  overall design quality. Trigger phrases include "evaluate this chart",
  "how does this chart score", "what's wrong with this visualization",
  "critique my chart", "is this a good chart".
metadata:
  author: br
  version: "1.0"
---

# Skill: tufte-evaluate

Evaluate a chart or visualization against the Tufte chart evaluation rubric. Produces a scored output with named principle citations and priority fixes.

## Trigger
`/tufte-evaluate`

## Steps

1. **Read the rubric**: Read `../tufte-knowledge/rubrics/chart-evaluation.md` in full before doing anything else.

2. **Gather input**: If the user has provided a chart description, image, or code — use it. If the input is insufficient to score a criterion, mark it `?` and list what additional information is needed.

3. **Score each criterion** (1–5):
   - Criterion 1: Data-Ink Ratio → cite `../tufte-knowledge/principles/data-ink-ratio.md`
   - Criterion 2: Chartjunk Absence → cite `../tufte-knowledge/principles/chartjunk.md`
   - Criterion 3: Graphical Integrity / Lie Factor → cite `../tufte-knowledge/principles/lie-factor.md` and `../tufte-knowledge/principles/graphical-integrity.md`
   - Criterion 4: Labeling and Context → cite `../tufte-knowledge/principles/graphical-integrity.md`
   - Criterion 5: Comparative Structure → cite `../tufte-knowledge/principles/analytical-design.md`
   - Criterion 6: Data Density → cite `../tufte-knowledge/books/vdqi.md`
   - Criterion 7: Multivariate Representation → cite `../tufte-knowledge/principles/analytical-design.md`
   - Criterion 8: Word-Data Integration → cite `../tufte-knowledge/books/beautiful-evidence.md`
   - Criterion 9: Small Multiples (if applicable) → cite `../tufte-knowledge/principles/small-multiples.md`
   - Criterion 10: Overall Effectiveness

4. **Output the score table**: Use the scoring summary template from the rubric.

5. **Identify priority fixes**: List the 3 lowest-scoring criteria with specific, actionable fixes. Each fix must name the Tufte principle it addresses.

6. **Give interpretation**: State the total score and the interpretation band (Exemplary / Good / Adequate / Poor / Failing).

## Output Format

```
## Tufte Chart Evaluation

### Input
[Brief description of what was evaluated]

### Scores

| Criterion                     | Score | Principle |
|-------------------------------|-------|-----------|
| 1. Data-Ink Ratio             | _/5   | data-ink-ratio |
| 2. Chartjunk Absence          | _/5   | chartjunk |
| 3. Graphical Integrity        | _/5   | lie-factor, graphical-integrity |
| 4. Labeling and Context       | _/5   | graphical-integrity |
| 5. Comparative Structure      | _/5   | analytical-design |
| 6. Data Density               | _/5   | (VDQI Ch.6) |
| 7. Multivariate Representation| _/5   | analytical-design |
| 8. Word-Data Integration      | _/5   | (Beautiful Evidence Ch.1) |
| 9. Small Multiples            | _/5 or N/A | small-multiples |
| 10. Overall Effectiveness     | _/5   | (all) |
| **TOTAL**                     | **_/50** | |

### Interpretation
[Score band]

### Priority Fixes
1. **[criterion]** (Score: _/5): [specific fix] — *[principle-name]*
2. **[criterion]** (Score: _/5): [specific fix] — *[principle-name]*
3. **[criterion]** (Score: _/5): [specific fix] — *[principle-name]*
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
This skill only scores based on what is directly observable in the provided input. If information is missing, score that criterion `?/5` and state what information would allow scoring it accurately.
