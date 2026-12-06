# Principle: Small Multiples

## Definition
Small multiples are series of charts of the same type, using the same scale and axes, allowing the viewer to compare changes across multiple variables or time periods by scanning across panels rather than decoding a complex layered chart.

> "Small multiples are economical: once viewers understand the design of one frame, they have immediate access to all the other frames. Thus, as the eye moves from frame to frame, differences in the data stand out."

## Rule
**When showing change across a categorical or temporal dimension, prefer a grid of simple, identically-scaled panels over a single multi-series overlay.** The cognitive load of comparison is lower when differences are spatially separated.

## When to Use
- Comparing distributions across many groups
- Showing geographic variation across regions (faceted maps)
- Tracking change over time for many entities simultaneously
- Comparing before/after states for many subjects

## Design Rules for Small Multiples
1. **Same scale across all panels** — this is what makes comparison meaningful
2. **Same aspect ratio** — do not stretch individual panels
3. **Minimal framing** — no individual borders; rely on whitespace
4. **No redundant axes** — shared axis labels on edge panels only
5. **Order meaningfully** — alphabetical, geographic, temporal, or by value
6. **Let the data vary** — keep everything constant except what varies in the data

## Positive Examples
- Tufte's original example: NOAA weather maps in a grid showing 12 months
- Faceted scatter plots (ggplot2 `facet_wrap`)
- Population pyramid grids by year
- Sports analytics: shot charts for each player in a 6×5 grid

## Violations
- Animating through panels instead of showing them simultaneously (loses comparative ability)
- Changing scales between panels (destroys valid comparison)
- Adding decorative borders around each panel
- Showing only 2–3 panels (just use a single chart with multiple series instead)

## Quotes (VDQI / Beautiful Evidence)
> "Small multiples, whether tabular or pictorial, are the best design solution for a wide range of problems in data presentation."

> "Comparisons must be enforced within the scope of the eyespan, a fundamental point so obvious that it is almost never heeded."

> "Clutter and confusion are not attributes of data — they are shortcomings of design."

## Source
*The Visual Display of Quantitative Information* (VDQI), Chapter 6: Data-Rich Design and Aesthetics
*Envisioning Information*, Chapter 2: Micro/Macro Readings
