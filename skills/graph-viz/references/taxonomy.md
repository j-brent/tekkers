# Taxonomy of Relational Visualizations

The family of ways to show relationships, organized by what they're best at.
Each entry: what it is, the data shape it needs, the task it serves, strengths,
weaknesses, and typical tools. Use this to move from "I have relational data" to
"this specific representation."

## Table of contents

1. [Node-link diagrams](#1-node-link-diagrams)
2. [Matrix representations](#2-matrix-representations)
3. [Hierarchy: containment & space-filling](#3-hierarchy-containment--space-filling)
4. [Flow & relationship diagrams](#4-flow--relationship-diagrams)
5. [Temporal & dynamic graphs](#5-temporal--dynamic-graphs)
6. [Set & bipartite structures](#6-set--bipartite-structures)
7. [Compound & hybrid](#7-compound--hybrid)
8. [Selection examples](#8-selection-examples)

---

## 1. Node-link diagrams

The canonical "graph picture": nodes as marks, edges as lines. Intuitive and
great for topology and paths, but degrade badly as size/density grow (the
hairball). The **layout algorithm** is what makes or breaks them — see below and
[presentation.md](presentation.md).

### Force-directed / spring layout
- **Data**: general sparse graph, no inherent hierarchy.
- **Task**: reveal clusters, overall shape, connectivity of a *small-to-medium*
  network (rough ceiling ~1–2k nodes before it's a blob).
- **Strengths**: no layout assumptions; clusters emerge; organic and familiar.
- **Weaknesses**: non-deterministic, slow to settle, useless when dense; poor for
  precise path-following; positions carry no absolute meaning.
- **Tools**: d3-force, Cytoscape.js (cola/fcose), Sigma.js, NetworkX
  spring_layout, Gephi (ForceAtlas2).

### Layered / hierarchical (Sugiyama)
- **Data**: DAG — dependencies, pipelines, build graphs, workflows, ER-ish.
- **Task**: show direction of flow and precedence; trace upstream/downstream.
- **Strengths**: minimizes crossings, clear top-to-bottom or left-to-right reading;
  deterministic.
- **Weaknesses**: cycles must be broken first; wide layers sprawl.
- **Tools**: Graphviz `dot` (the gold standard), dagre, ELK/elkjs, Mermaid
  flowchart, D2.

### Tree layouts (tidy tree, dendrogram, radial tree)
- **Data**: strict tree/forest — org charts, file systems, taxonomies, ASTs,
  phylogenies.
- **Task**: read parent/child structure, depth, sibling grouping.
- **Strengths**: crossing-free, compact, deterministic; radial variant uses space
  efficiently for deep trees.
- **Weaknesses**: only for true hierarchies; breaks with cross-links.
- **Tools**: d3-hierarchy (tree/cluster), Reingold–Tilford, Graphviz, Plotly.

### Arc diagram
- **Data**: graph whose nodes have a meaningful 1-D order (sequence, time, rank).
- **Task**: show connections along a linear axis; spot long-range links, motifs.
- **Strengths**: no crossings *among* nodes; good for ordered data and printing.
- **Weaknesses**: arcs overlap when dense; order dominates readability.
- **Tools**: D3 custom, arc-diagram libs.

### Circular / radial layout
- **Data**: any graph; often used to compare edge patterns around a ring.
- **Task**: emphasize edges over node position; symmetric aesthetic.
- **Strengths**: fixed, comparable node positions; compact.
- **Weaknesses**: interior becomes a mess of chords when dense (see chord below).

### Geographic / spatial node-link
- **Data**: nodes with real positions (lat/long, floor plan, chip layout).
- **Task**: relationships in physical/spatial context — flight networks, grids.
- **Strengths**: leverages known geography; positions are meaningful.
- **Weaknesses**: dense areas overplot; geography may fight topology.
- **Tools**: deck.gl, Leaflet + edges, Kepler.gl, D3-geo.

### Hive plot
- **Data**: graph whose nodes fall into a few classes.
- **Task**: a *reproducible*, non-hairball structural fingerprint of a network.
- **Strengths**: deterministic; comparable across networks; tames density.
- **Weaknesses**: unintuitive to newcomers; needs a sensible axis/class choice.

---

## 2. Matrix representations

Rows and columns = nodes; cell = edge (presence/weight by color). The antidote to
the hairball.

### Adjacency matrix
- **Data**: any graph, especially **dense** ones.
- **Task**: see every relationship without crossings; spot clusters (blocks),
  bicliques, and hubs (full rows/columns).
- **Strengths**: no edge crossings; scales to dense graphs; exact.
- **Weaknesses**: path-following is hard (poor for "trace a route"); needs good
  **row/column ordering** (seriation) to reveal structure; unfamiliar to many.
- **Tools**: D3 matrix, Python (matplotlib/seaborn heatmap of adjacency),
  reorder.js, Gephi.

### Reordered / seriated matrix
- The same matrix with rows/columns permuted (spectral, optimal-leaf-ordering,
  Louvain block order) so clusters form contiguous blocks. **Ordering is the whole
  game** — an unordered adjacency matrix hides the structure it could reveal.

### Quilts / BioFabric
- Hybrid layouts that keep some node-link readability while gaining matrix-like
  density handling. Niche but useful for large, layered graphs.

---

## 3. Hierarchy: containment & space-filling

For trees where you care about a **quantity** at the leaves (size, count, cost),
containment beats node-link: area encodes value and nesting encodes hierarchy.

### Treemap
- **Data**: weighted tree (disk usage, budget, portfolio, codebase LOC).
- **Task**: part-of-whole plus hierarchy; compare leaf sizes.
- **Strengths**: space-efficient; great for "where does the mass live?"
- **Weaknesses**: hard to read depth beyond a few levels; aspect ratios distort
  comparison (use squarified); poor for topology.

### Sunburst (radial partition)
- **Data**: weighted tree.
- **Task**: hierarchy + proportion with clear depth rings; drill-down.
- **Strengths**: shows depth better than treemap; attractive; interactive zoom.
- **Weaknesses**: outer rings get thin; less space-efficient than treemap.

### Icicle / partition
- Rectangular sunburst. Same data; easier labels; clear level bands.

### Circle packing
- Nested circles. Beautiful, intuitive nesting; wastes space; sizes harder to
  compare than rectangles.

### Indented tree / outline
- The file-explorer view. Best for **exact labels and navigation**; scales
  vertically; weak for comparing sizes or seeing global shape.

---

## 4. Flow & relationship diagrams

### Sankey diagram
- **Data**: weighted flow between nodes, usually across stages (source→…→sink);
  conserves quantity.
- **Task**: where does volume go? energy/material/user/money flow, conversion
  funnels, data lineage with volume.
- **Strengths**: width = magnitude, immediately quantitative; multi-stage.
- **Weaknesses**: cycles awkward; many small flows clutter; not for unweighted
  topology.
- **Tools**: D3-sankey, Plotly, ECharts, Google Charts.

### Alluvial diagram
- A Sankey variant for **categorical membership across ordered dimensions/time**
  (how items regroup between stages). Great for cohort/segment flow.

### Chord diagram
- **Data**: relationships/flows among **one set** of entities (a square matrix).
- **Task**: compare pairwise volumes among a fixed, modest set (migration between
  regions, trade, co-occurrence).
- **Strengths**: compact, symmetric, quantitative ribbons.
- **Weaknesses**: unreadable past ~20–30 entities; ordering matters.
- **Tools**: D3-chord, ECharts, circlize (R).

### Edge-bundled node-link
- Not a separate structure but a **rendering technique**: bundle related edges to
  cut visual clutter in hierarchical or geographic graphs. Improves readability of
  dense flows; can imply connections that don't exist — use carefully.

---

## 5. Temporal & dynamic graphs

Graphs that change over time. Options, roughly in order of graph size:

- **Animation** of a single node-link view — intuitive for small graphs; hard to
  compare distant time points (change blindness).
- **Small multiples** — snapshots side by side; better for comparison; costs space.
- **Timeline / storyline (narrative charts)** — entities as lines that converge
  when related over time (à la XKCD "Movie Narrative Charts"). Great for
  group-membership-over-time.
- **Massive Sequence View** — nodes on a vertical axis, time on horizontal, marks
  for interactions; scales to long dynamic-network logs.
- **Matrix + time** — a strip of small matrices, or animated reordering.

Pick based on whether the story is *individual trajectories* (storyline) vs
*aggregate structural change* (small multiples / animation).

---

## 6. Set & bipartite structures

### Bipartite / two-mode
- **Data**: two disjoint node types with edges only between them (authors↔papers,
  users↔items, genes↔diseases).
- **Representations**: two-column node-link; biadjacency matrix (often clearer);
  or project to one mode (co-authorship) — but projection loses information.

### UpSet plot
- **Data**: set membership and their intersections (many sets).
- **Task**: which combinations of sets occur and how large — the scalable
  replacement for Venn/Euler beyond 3 sets.
- **Strengths**: reads dozens of sets; quantitative intersection bars.

### Euler / Venn
- Only for **≤3 sets** and rough qualitative overlap. Beyond that, use UpSet.

---

## 7. Compound & hybrid

- **NodeTrix** — node-link overall, with dense sub-communities drawn as embedded
  adjacency matrices. Best of both: global topology + local density.
- **Semantic substrates** — node position encodes attributes (e.g. x = date, y =
  category) instead of topology; edges overlaid. Turns a hairball into a readable,
  attribute-anchored view when attributes matter more than pure structure.
- **Compound / nested graphs** — nodes that contain subgraphs (Cytoscape.js
  compound nodes); good for systems with grouping (namespaces, subsystems).

---

## 8. Selection examples

Worked "data + task → representation" reasoning:

- **"Show our microservice dependencies so we can find cycles and critical
  services."** Directed, ~80 nodes, sparse, a near-DAG. → **Layered node-link**
  (Graphviz `dot` / dagre), highlight strongly-connected components for cycles.
  Not force-directed — direction and layering are the point.
- **"Which files eat the disk?"** Weighted tree, thousands of leaves. → **Treemap**
  (size = bytes), or sunburst for drill-down. Node-link would waste the "size"
  signal.
- **"How do users move through our funnel and where do they drop?"** Weighted flow
  across ordered stages. → **Sankey** (width = users); alluvial if you track
  segment membership across stages.
- **"Co-occurrence of 500 tags."** Dense, one set. → **Reordered adjacency
  matrix** (blocks = tag clusters). Chord only if you can cut to the top ~25 tags.
- **"Explore a 2-million-node citation network."** Huge. → **Gephi/Graphistry**
  or **datashader** for the overview; don't attempt an interactive per-node
  node-link in a browser. Aggregate to communities first.
- **"Org chart for the handbook."** Strict tree, ~200 nodes, print. → **Tidy tree**
  (or radial if deep); Graphviz or d3-hierarchy. Mermaid if it lives in Markdown.
- **"Which experiment configs share which feature flags?"** Two node types. →
  **Bipartite / biadjacency matrix**, or UpSet if the question is really about
  flag-combination frequency.
