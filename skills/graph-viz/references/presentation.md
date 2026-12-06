# Presenting Graphs the Right Way

A correct representation laid out badly still fails. This is the craft layer:
turning a chosen representation into something legible. The recurring theme is
**managing scale and clutter** — most graph-viz failures are density failures.

## Table of contents

1. [Match the layout algorithm to the structure](#1-match-the-layout-algorithm-to-the-structure)
2. [The hairball problem and scale strategies](#2-the-hairball-problem-and-scale-strategies)
3. [Edges](#3-edges)
4. [Labeling](#4-labeling)
5. [Encoding attributes: color, size, shape](#5-encoding-attributes-color-size-shape)
6. [Interaction](#6-interaction)
7. [Data-ink for graphs](#7-data-ink-for-graphs)
8. [Accessibility](#8-accessibility)
9. [Pre-flight checklist](#9-pre-flight-checklist)

---

## 1. Match the layout algorithm to the structure

The layout is the highest-leverage decision after picking the representation.
Using the wrong one throws away the structure you have:

- **Tree/forest** → tree layout (Reingold–Tilford tidy tree, radial, dendrogram).
  Never force-directed — you'd hide the hierarchy you already know.
- **DAG** → layered (Sugiyama): Graphviz `dot`, dagre, ELK. Direction becomes
  readable; crossings are minimized algorithmically.
- **General sparse graph** → force-directed (ForceAtlas2, fcose, d3-force). Tune
  it: set charge/repulsion to spread clusters, run enough iterations to settle,
  fix seeds for reproducibility.
- **Dense graph** → stop using node-link; go to a matrix (Section 2 of
  [taxonomy.md](taxonomy.md)).
- **Nodes with meaningful attributes** → position *by attribute* (semantic
  substrate): x = time, y = category. Often far more readable than topology-driven
  layout when attributes carry the meaning.

Deterministic layouts (tree, layered, circular, matrix) are reproducible and
comparable across renders; force-directed is not — pin the seed if you need
stability between runs.

## 2. The hairball problem and scale strategies

When a node-link diagram becomes a dense tangle, **do not** just make nodes
smaller or zoom out. Pick a scale strategy *before* rendering:

- **Filter** — show only what matters: top-degree nodes, edges above a weight
  threshold, an ego-network (k-hops around a focus), a time slice. The most
  effective and most underused move.
- **Aggregate / cluster** — collapse communities (Louvain/Leiden) into
  meta-nodes; let the user expand on demand. Turns 10 000 nodes into 30.
- **Switch representation** — matrix for density, treemap for weighted hierarchy,
  Sankey for flow. The hairball is often a sign the representation is wrong.
- **Focus + context** — fisheye, degree-of-interest, or detail pane beside an
  overview. Keep the whole in view while examining a part.
- **Edge bundling / routing** — reduces the *appearance* of clutter (Section 3).
- **Level-of-detail / semantic zoom** — show clusters when zoomed out, nodes when
  zoomed in.
- **GPU or desktop tool** — past browser limits (~10k nodes interactive), move to
  Sigma.js (WebGL), Graphistry, datashader, or Gephi.

Rule of thumb for interactive node-link in a browser: comfortable to a few
thousand nodes with SVG, ~10k with Canvas/WebGL. Beyond that, aggregate or change
tools — don't fight it.

## 3. Edges

Edges are data, but they're also the main source of clutter.

- **Reduce crossings** — the layout's job; layered and tree layouts do it well,
  force-directed doesn't guarantee it.
- **Bundle** hierarchical/geographic edges to reveal trunk flows — but bundling
  can *imply* connections that don't exist; use it for overview, not for reading
  individual links.
- **Route** orthogonally for architecture/flow diagrams (ELK, Graphviz) — cleaner
  than straight lines through nodes.
- **Encode direction** with arrowheads, tapering, or animation; for dense directed
  graphs, curved edges disambiguate A→B from B→A.
- **Encode weight** with width or opacity, not just color; keep the range sane so
  thick edges don't swamp the view.
- **Bundle or fade** low-weight edges rather than drawing every one at full
  strength.

## 4. Labeling

Overplotted labels destroy the structure they're meant to explain.

- **Don't label everything.** Label hubs / high-degree / high-value nodes; reveal
  the rest on hover or zoom (detail-on-demand).
- **Avoid overlap** — use a label-placement pass (d3-labeler, force-based label
  repulsion) or leader lines; drop labels that can't fit rather than overlapping.
- **Prioritize** by importance (degree, value, user focus) when space is scarce.
- **Semantic zoom** — few labels at overview, more as the user zooms in.
- In **diagram-as-code** (Mermaid/DOT) let the engine place labels; keep node text
  short so auto-layout stays clean.

## 5. Encoding attributes: color, size, shape

- **Color = category** → use a colorblind-safe qualitative palette (ColorBrewer,
  Okabe–Ito); cap at ~8–10 distinguishable hues, then group the rest as "other."
- **Color = quantity** → sequential/diverging scale, not a rainbow. (For general
  palette discipline, defer to a dedicated dataviz/Tufte skill; the same rules
  apply here.)
- **Size = value** → encode on **area**, not radius, and keep a legend; clamp
  extremes so one giant node doesn't erase the rest.
- **Shape / icon = type** → sparingly; shape is a weak channel, good for a few
  node classes.
- **Don't encode nothing** — every color/size/shape difference should mean
  something, or it's chartjunk that invites false reading.

## 6. Interaction

For anything past a few dozen nodes, interaction does the work a static image
can't. Implement Shneiderman's mantra — **overview first, zoom and filter, details
on demand**:

- **Hover** → highlight node + its neighbors, dim the rest; show a tooltip.
- **Click** → focus/expand/collapse; pin; open an ego-network.
- **Filter controls** → by type, degree, weight, time.
- **Search** → jump to a node by name in a large graph.
- **Highlight neighbors / paths** → the single most useful interaction for
  node-link; makes a busy graph readable locally.
- **Zoom + pan** with semantic zoom where possible.

Static output (print, slides) needs the opposite discipline: pre-filter and
annotate, because the viewer can't interrogate it.

## 7. Data-ink for graphs

Tufte's data-ink principle applies, with a graph-specific twist: **edges are data
ink** — the connections are the content, so don't "simplify" by removing them.
What to cut instead:

- Decorative backgrounds, heavy borders, drop shadows, gratuitous **3D** (adds
  occlusion, not information).
- Redundant legends when direct labeling works.
- Gridlines and frames that don't aid reading.
- Over-styled nodes (bevels, gradients) that add ink without meaning.

Maximize the share of ink that encodes structure or attributes; minimize the rest.

## 8. Accessibility

- **Colorblind-safe** palettes; never rely on color alone — pair with shape,
  label, or pattern.
- **Contrast** sufficient against the background in both light and dark themes.
- **Text alternative** — for a published graph, provide a summary or a data table
  (an edge list) so it's not purely visual.
- **Don't rely on hover alone** for essential information on touch devices.

## 9. Pre-flight checklist

Before shipping a graph visualization, confirm:

- [ ] Layout matches structure (tree→tree, DAG→layered, dense→matrix).
- [ ] It doesn't become a hairball at real data scale — a scale strategy is in
      place (filter/aggregate/cluster/representation-switch).
- [ ] Labels are legible and don't overplot; important nodes are identifiable.
- [ ] Color/size encode something real and are colorblind-safe.
- [ ] Direction and weight are visible where they matter.
- [ ] The primary task (path / cluster / flow / lookup) is actually easy to do.
- [ ] Interactive if the task needs zoom/filter/detail; pre-annotated if static.
- [ ] Reproducible if it needs to be compared across renders (pinned seed / deterministic layout).
