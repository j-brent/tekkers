# Rubric: Chart Evaluation

Use this rubric to score any chart or data visualization. Score each criterion 1–5, then sum for a total score out of 50.

**Score key**: 1 = Severe violation | 2 = Significant issue | 3 = Acceptable | 4 = Good | 5 = Excellent

---

## Criterion 1: Data-Ink Ratio
*Reference: `knowledge/principles/data-ink-ratio.md`*

Does the chart maximize ink used to encode data vs. ink used for decoration?

| Score | Meaning |
|-------|---------|
| 1 | Majority of ink is decorative (3D effects, heavy borders, background fills, gradients) |
| 2 | Substantial non-data ink present (gridlines dominate, thick axis borders, redundant legend) |
| 3 | Some non-data ink but data is still readable |
| 4 | Most ink encodes data; minor decoration present |
| 5 | Nearly all ink encodes data; no gratuitous decoration |

---

## Criterion 2: Chartjunk Absence
*Reference: `knowledge/principles/chartjunk.md`*

Is the chart free of chartjunk (vibration patterns, 3D effects, decorative imagery, unnecessary grid)?

| Score | Meaning |
|-------|---------|
| 1 | Egregious chartjunk (3D bars/pie, moiré patterns, decorative icons as data) |
| 2 | Significant chartjunk (heavy grid, unnecessary box borders, drop shadows) |
| 3 | Some chartjunk but not overwhelming |
| 4 | Mostly clean; minor chartjunk (light grid, slight border) |
| 5 | No chartjunk; visual field is clean |

---

## Criterion 3: Graphical Integrity / Lie Factor
*Reference: `knowledge/principles/lie-factor.md`, `knowledge/principles/graphical-integrity.md`*

Does the visual representation accurately reflect the data? Is the Lie Factor approximately 1.0?

| Score | Meaning |
|-------|---------|
| 1 | Severe distortion (truncated axis without label, 3D perspective distortion, area/volume scaling errors) |
| 2 | Noticeable distortion (non-zero y-axis without clear callout, dual axis with misleading scale) |
| 3 | Minor distortion that could be fixed with labeling |
| 4 | Accurate representation with minor ambiguity |
| 5 | Perfectly accurate; representation is proportional to data; Lie Factor ≈ 1.0 |

---

## Criterion 4: Labeling and Context
*Reference: `knowledge/principles/graphical-integrity.md`*

Are axes labeled with units? Is the data source cited? Is there sufficient context to interpret the chart?

| Score | Meaning |
|-------|---------|
| 1 | No axis labels, no units, no source, no title |
| 2 | Missing 2+ critical labels (e.g., axis units and source) |
| 3 | Most labels present; missing one element (e.g., no source citation) |
| 4 | Fully labeled with minor ambiguity |
| 5 | Complete labeling: title, axis labels with units, data source, relevant baseline context |

---

## Criterion 5: Comparative Structure
*Reference: `knowledge/principles/analytical-design.md`, `knowledge/principles/small-multiples.md`*

Does the chart answer "compared with what?" Does it make comparisons visible?

| Score | Meaning |
|-------|---------|
| 1 | Single value displayed with no reference or comparison |
| 2 | Comparison is present but poorly structured (e.g., too many overlapping series) |
| 3 | Comparison is present but could be clearer |
| 4 | Clear comparison; small multiples or overlaid series used appropriately |
| 5 | Excellent comparative structure; the key comparison is the first thing the eye sees |

---

## Criterion 6: Data Density
*Reference: `knowledge/principles/small-multiples.md`, `knowledge/books/vdqi.md` Ch. 6*

Is the chart data-rich? Could more information be encoded in the same space?

| Score | Meaning |
|-------|---------|
| 1 | Single data point displayed in a full-page chart |
| 2 | Very few data points relative to space used |
| 3 | Moderate data density; typical for the chart type |
| 4 | Good data density; information per square inch is high |
| 5 | Exemplary density; sparkline-level information packing |

---

## Criterion 7: Multivariate Representation
*Reference: `knowledge/principles/analytical-design.md`*

Does the chart show the variables required to understand the phenomenon? Are confounding variables shown or acknowledged?

| Score | Meaning |
|-------|---------|
| 1 | One variable shown when causality requires 3+ |
| 2 | Key confounding variable omitted |
| 3 | Primary variables shown; context variables missing |
| 4 | Good multivariate representation |
| 5 | All causally relevant variables encoded; no known confounders omitted |

---

## Criterion 8: Integration of Words and Data
*Reference: `knowledge/principles/analytical-design.md`, `knowledge/books/beautiful-evidence.md` Ch. 1*

Are annotations, labels, and explanatory text integrated into the visual field (not separated into a caption or legend)?

| Score | Meaning |
|-------|---------|
| 1 | All explanatory text in a separate caption; no inline annotation |
| 2 | Legend box floating outside data field; no direct labels |
| 3 | Some direct labels; legend still present for some series |
| 4 | Direct labels used; minimal separate legend |
| 5 | All labels directly on the graphic; no external legend box needed |

---

## Criterion 9: Small Multiples (if applicable)
*Reference: `knowledge/principles/small-multiples.md`*

If the chart shows multiple groups or time periods, are small multiples used with consistent scales?

| Score | Meaning |
|-------|---------|
| 1 | Multiple groups crammed into single overlapping view; or small multiples with inconsistent scales |
| 2 | Poorly separated groups; scales inconsistent across panels |
| 3 | Groups separated but comparison is difficult |
| 4 | Small multiples with consistent scales; minor issues |
| 5 | Exemplary small multiples: same scale, same layout, ordered meaningfully, minimal framing |

*If the chart does not involve multiple groups/periods, score this criterion N/A (omit from total and adjust denominator)*

---

## Criterion 10: Overall Effectiveness
*Reference: all principles*

Does the chart accomplish its primary purpose — enabling the viewer to understand a quantitative relationship?

| Score | Meaning |
|-------|---------|
| 1 | Misleading or incomprehensible |
| 2 | Data present but major obstacles to reading |
| 3 | Chart can be read with effort |
| 4 | Chart communicates clearly with minor improvements possible |
| 5 | Immediately clear; data relationship is obvious; Tufte would approve |

---

## Scoring Summary

```
Criterion                          Score (1–5)
─────────────────────────────────  ───────────
1. Data-Ink Ratio                  ___
2. Chartjunk Absence               ___
3. Graphical Integrity             ___
4. Labeling and Context            ___
5. Comparative Structure           ___
6. Data Density                    ___
7. Multivariate Representation     ___
8. Word-Data Integration           ___
9. Small Multiples (if applicable) ___
10. Overall Effectiveness          ___
─────────────────────────────────  ───────────
TOTAL                              ___ / 50
```

**Interpretation**:
- 45–50: Exemplary — near-Tufte standard
- 35–44: Good — minor improvements needed
- 25–34: Adequate — significant revisions recommended
- 15–24: Poor — major redesign needed
- <15: Failing — violates core principles; consider starting over

---

## Priority Fixes (fill in after scoring)
List the 3 lowest-scoring criteria and the specific fix for each:

1. **[Criterion name]** (Score: _/5): [specific fix]
2. **[Criterion name]** (Score: _/5): [specific fix]
3. **[Criterion name]** (Score: _/5): [specific fix]
