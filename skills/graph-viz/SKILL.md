---
name: graph-viz
description: >-
  Expert knowledge for visualizing relationships and networks the right way —
  node-link graphs, trees/hierarchies, DAGs, flow (Sankey/alluvial/chord/arc),
  adjacency matrices, treemaps/sunbursts, bipartite and set diagrams. Use this
  skill WHENEVER the user wants to see, draw, render, lay out, or make sense of
  connected/relational data, even if they don't say "graph": dependency graphs,
  call graphs, knowledge graphs, org charts, family trees, network diagrams,
  flowcharts, state machines, ER diagrams, data lineage, Sankey/flow, mind maps,
  citation networks, social graphs, taxonomies, file/module structure, or
  anything stored in a graph database (Neo4j, etc.). It covers the taxonomy of
  relational visualizations (which chart for which structure and task), the
  common storage formats and rendering tools (D3, Cytoscape.js, Sigma.js,
  vis-network, react-flow; NetworkX, igraph, Graphviz, pyvis, Plotly; Mermaid,
  DOT, PlantUML, D2; Gephi, Neo4j), how to present graphs well (layout, the
  hairball problem, labeling, scale), and how to design a custom visualization
  when no existing tool fits. Prefer this skill over generic chart advice for any
  data whose primary content is relationships between entities.
---

# Graph & Relational Visualization

The point of this skill is judgment, not code snippets: given relational data
and a question someone wants answered, pick the **right representation**, render
it with an **existing framework** wherever possible, and present it so the
structure is actually legible. Reinventing layout engines or rendering stacks is
almost never the answer — the ecosystems below already solve the hard parts.
Only build something custom when the data or the task genuinely doesn't fit any
existing tool, and even then reuse the layout/data primitives (see
[custom-visualization.md](references/custom-visualization.md)).

## The core mistake to avoid

The default instinct — "it's a graph, so throw the nodes into a force-directed
layout" — produces a **hairball**: a dense, tangled blob that looks like a
network but answers no question. Force-directed layout is a general-purpose
fallback, not a default. Most relational data has *structure* (it's a tree, a
DAG, bipartite, dense, geographic, temporal) and *a task* (find a path, spot
clusters, compare, trace lineage). The representation should follow from those
two things — not from the fact that the word "graph" was used.

## Workflow

Work through these in order. Each step narrows the choice for the next.

### 1. Characterize the data

Establish, before choosing anything visual:

- **Structure**: general graph, tree/forest, DAG, bipartite/multipartite, or a
  set system? Trees and DAGs have far better representations than generic graphs.
- **Direction & weight**: directed or undirected? Edges weighted (flow, cost)?
- **Size**: order of magnitude of nodes and edges. 20 nodes, 2 000, or 2 000 000?
  This is the single biggest constraint — it eliminates whole families of tools.
- **Density**: sparse (|E| ≈ |V|) or dense (|E| ≈ |V|²)? Dense graphs defeat
  node-link layouts and call for matrices.
- **Attributes**: what lives on nodes/edges (type, category, value, time,
  position)? Attribute-heavy data may want an attribute-driven layout, not a
  topology-driven one.
- **Dynamics**: static snapshot, or evolving over time?

### 2. Identify the task

What must the viewer *do* with it? The task selects the representation as much as
the data does:

- **Path / connectivity** ("how does A reach B?") → node-link, layered if a DAG.
- **Cluster / community detection** → force-directed with good clustering, or a
  reordered adjacency matrix.
- **Hierarchy / containment / part-of-whole** → treemap, sunburst, icicle,
  indented tree.
- **Flow / throughput** (weighted movement through stages) → Sankey / alluvial.
- **Comparison of relationships among a fixed set** → chord or arc diagram, matrix.
- **Overview of a large network's shape** → matrix, aggregated/clustered node-link,
  or a GPU/desktop tool (Gephi).
- **Lookup / trace a specific chain** → interactive node-link with focus+context.

If several tasks matter, favor **overview first, zoom and filter, details on
demand** (Shneiderman's mantra) via an interactive tool rather than one static
picture.

### 3. Select the representation

Use the cheat sheet below for the common cases; go to
[taxonomy.md](references/taxonomy.md) for the full family, including strengths,
weaknesses, required data shape, and worked selection examples.

| If the data/task is…                                  | Reach for…                                             |
|-------------------------------------------------------|--------------------------------------------------------|
| A tree / strict hierarchy                             | Tidy tree, dendrogram, radial tree; indented outline   |
| Hierarchy where **size** matters                      | Treemap, sunburst, icicle, circle packing              |
| A DAG / dependency / pipeline                         | Layered (Sugiyama) node-link — Graphviz `dot`, dagre, ELK |
| A general sparse network (topology)                   | Force-directed node-link                               |
| A **dense** network                                   | Adjacency matrix (reordered/seriated)                  |
| Weighted flow through stages                          | Sankey / alluvial                                      |
| Relationships among one set of entities              | Chord diagram, arc diagram, matrix                     |
| Two entity types (people↔projects)                   | Bipartite layout, biadjacency matrix                   |
| Set membership & intersections                        | UpSet plot; Euler/Venn only for ≤3 sets                |
| Very large graph, exploratory                         | Gephi / Graphistry / datashader; matrix; aggregation   |
| Both local detail **and** global structure           | NodeTrix or other node-link + matrix hybrid            |

### 4. Choose the tool — favor existing frameworks

Match the representation and the medium (web page, notebook, doc, poster) to a
framework. Full selection guidance, idioms, and gotchas are in
[tooling.md](references/tooling.md); storage formats, graph databases, and
desktop apps are in [storage-formats-apps.md](references/storage-formats-apps.md).

Quick routing by medium:

- **In documentation / version control / a quick diagram** → diagram-as-code.
  **Mermaid** (GitHub/Markdown-native, flowcharts, ER, state, sequence),
  **Graphviz DOT** (unbeatable auto-layout for DAGs and trees), **D2** or
  **PlantUML** for richer diagrams. No render pipeline to build.
- **Interactive, embedded in a web app** → **Cytoscape.js** (graph-first, many
  layouts, scales to ~10k), **Sigma.js** (WebGL, very large), **vis-network**
  (easiest), **react-flow** (node editors / flowchart builders), **G6**, or
  **D3** when you need full custom control. **ECharts** gives graph + Sankey +
  treemap + sunburst almost for free.
- **Analysis / notebook / Python** → **NetworkX** (analysis + quick draws),
  **igraph** / **graph-tool** (fast, large), **pyvis** (interactive via vis.js),
  **Graphviz** through pydot/pygraphviz (layered, trees), **Plotly** (interactive
  network, Sankey, treemap, sunburst, icicle). For millions of nodes,
  **datashader/holoviews**.
- **Serious exploration of a large real network** → **Gephi** (layouts + metrics
  + community detection) or **Cytoscape** desktop; export via GraphML/GEXF.
- **Data already in a graph DB** → use its native viewer first (**Neo4j
  Bloom/Browser**, Memgraph Lab) for exploration; export for publication-quality
  output.

### 5. Present it the right way

Choosing the chart is half the job; a correct chart laid out badly still fails.
Apply the presentation principles in [presentation.md](references/presentation.md):
match layout algorithm to structure, minimize crossings, tame edges (bundling,
routing), label selectively (detail-on-demand over cramming), encode attributes
with colorblind-safe and meaningful scales, and pick a **scale strategy**
(filter, aggregate, cluster, focus+context) *before* the graph turns into a
hairball. Carry over the data-ink discipline from good chart design — but note
that in a graph, edges *are* data ink; the waste to cut is decoration, redundant
labels, and gratuitous 3D, not the connections.

### 6. If no existing tool fits, then design custom

Only after confirming the taxonomy has no good match and no framework can be bent
to fit — a novel data shape, an unusual analytical task, a hard constraint (a
specific medium, scale, or interaction). Don't start from a blank canvas: reuse a
layout engine (d3-force, dagre, ELK/elkjs, cola/WebCoLa, graphology's layouts)
and a data structure (graphology, NetworkX), and design only the *encoding* that's
missing. See [custom-visualization.md](references/custom-visualization.md) for the
method and for how to combine/extend existing idioms rather than rebuild them.

## Anti-patterns

- **Hairball force-directed blob** for a dense or large graph. Switch to a matrix,
  aggregate/cluster, or filter first.
- **Force layout on a tree or DAG.** Trees want tree layouts; DAGs want layered
  layouts. The structure is being thrown away.
- **Every node labeled at all zoom levels.** Overplotted labels erase the
  structure they're meant to explain. Label hubs; reveal the rest on hover.
- **Rainbow / non-colorblind-safe categorical colors**, or color encoding nothing.
- **Hand-writing a layout algorithm** because "the graph is simple." Use dagre,
  ELK, Graphviz, or d3-force — they handle crossings and overlap you'll miss.
- **3D network "for wow"** that adds occlusion and no information.
- **A single static image** when the real task needs zoom/filter/detail — ship an
  interactive view instead.

## Reference files

- [taxonomy.md](references/taxonomy.md) — the full family of relational
  visualizations: what each is, when to use it, data shape, strengths/weaknesses,
  and selection examples.
- [presentation.md](references/presentation.md) — how to present graphs well:
  layout algorithms, the hairball problem and scale strategies, edges, labeling,
  color/encoding, interaction, accessibility.
- [tooling.md](references/tooling.md) — frameworks by ecosystem (web/JS, Python,
  diagram-as-code) with selection guidance, capability/scale limits, and idioms.
- [storage-formats-apps.md](references/storage-formats-apps.md) — interchange
  formats (GraphML, GEXF, DOT, JSON, CSV edge lists), graph databases, and
  desktop exploration apps.
- [custom-visualization.md](references/custom-visualization.md) — designing a
  bespoke visualization when nothing off-the-shelf fits, reusing existing layout
  and data primitives.
