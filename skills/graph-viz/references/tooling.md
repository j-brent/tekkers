# Tooling by Ecosystem

Match the chosen representation and the delivery medium to a framework. The guiding
principle: **reuse a mature framework**. These ecosystems already solve layout,
rendering, and interaction — the job is picking the right one, not rebuilding it.

Selection in one line: **docs/version-controlled diagram → diagram-as-code;
interactive web app → JS graph library; analysis/notebook → Python; large real
network → desktop/GPU** (see [storage-formats-apps.md](storage-formats-apps.md)).

## Table of contents

1. [Diagram-as-code](#1-diagram-as-code)
2. [Web / JavaScript](#2-web--javascript)
3. [Python](#3-python)
4. [Cross-ecosystem selection notes](#4-cross-ecosystem-selection-notes)

---

## 1. Diagram-as-code

Text → diagram. Version-controllable, diff-able, no render pipeline to build, no
manual placement. **First choice for documentation, architecture, and any diagram
that lives beside code.** The engine does auto-layout; you write structure.

| Tool | Best at | Layout | Notes |
|------|---------|--------|-------|
| **Mermaid** | Flowcharts, sequence, state, ER, class, gantt, mindmap, simple graphs | dagre-based | Renders natively in GitHub/GitLab Markdown, Notion, many docs tools, and Claude artifacts. Lowest-friction option. Weak on large/dense graphs and fine layout control. |
| **Graphviz (DOT)** | DAGs, trees, dependency graphs, automata | Sugiyama (`dot`), plus `neato`/`fdp` (force), `twopi`/`circo` (radial/circular) | The gold standard for automatic layout quality. Programmatic (pydot/pygraphviz) or CLI. Ugly defaults but unbeatable structure; style it. |
| **D2** | Modern architecture diagrams | ELK / dagre / TALA | Clean output, containers, good routing; newer. |
| **PlantUML** | UML, sequence, C4, deployment | Graphviz-backed | Deep UML support; heavier syntax. |
| **Structurizr / C4-PlantUML** | Software architecture (C4 model) | — | Purpose-built for C4 system/context/container/component diagrams. |

Guidance:
- Reach for **Mermaid** when the diagram lives in Markdown/docs and is small-ish.
- Reach for **Graphviz DOT** when auto-layout quality matters — DAGs, trees, big
  dependency graphs — or when generating diagrams programmatically from data.
- Keep node labels short so auto-layout stays clean; let the engine place things
  rather than fighting it.

## 2. Web / JavaScript

For interactive, embeddable, browser-delivered graphs. Choose by scale and how
graph-specific vs custom you need to be.

| Library | Sweet spot | Scale (interactive) | Renderer | Notes |
|---------|-----------|---------------------|----------|-------|
| **Cytoscape.js** | Graph-first apps, many built-in layouts, analysis | ~10k nodes | Canvas | The default serious choice for network apps: layouts (fcose, dagre, cola, concentric), graph algorithms, compound nodes, styling. |
| **Sigma.js** | Large networks, exploration | 100k+ | WebGL | Pairs with **graphology** (data model + layouts/metrics). Fast; fewer batteries than Cytoscape. |
| **vis-network** | Quick interactive networks | ~few k | Canvas | Easiest to stand up; physics built in; good for demos and small tools. |
| **react-flow** | Node editors, flow builders, pipelines, whiteboards | hundreds–low thousands | SVG/HTML | Best when nodes are rich interactive React components and users *edit* the graph. Not for big analytical networks. |
| **G6 (AntV)** | Feature-rich graph analysis UIs | ~10k+ | Canvas/WebGL | Deep layout/interaction catalog; strong docs (CN-origin). |
| **D3 (+ d3-force, d3-hierarchy, d3-sankey, d3-chord)** | Full custom control, bespoke encodings | depends | SVG/Canvas | Maximum flexibility, maximum effort. Use when no higher-level lib fits — or as the substrate for a custom design ([custom-visualization.md](custom-visualization.md)). |
| **ECharts** | Fast standard charts incl. graph, Sankey, treemap, sunburst | medium | Canvas/SVG | Get a decent graph/Sankey/treemap almost for free; less graph-specific depth than Cytoscape. |
| **deck.gl / Kepler.gl** | Geographic node-link, huge point/edge counts | very large | WebGL | For spatial graphs on a map. |
| **Graphistry** | GPU-accelerated exploration of large graphs | millions | GPU (server) | Commercial/hosted; when browser libs run out. |

Layout engines usable standalone in JS (reuse these instead of writing your own):
**dagre** and **elkjs** (layered/orthogonal), **cola/WebCoLa** (constraint-based),
**d3-force** (force), **graphology-layout-forceatlas2**.

Guidance:
- **Embed a network in a product** → Cytoscape.js (or Sigma.js if it's large).
- **Users build/edit a flow** (pipelines, node editors) → react-flow.
- **One bespoke picture, full control** → D3.
- **Just need it to look right fast, standard types** → ECharts.

## 3. Python

For analysis, notebooks, pipelines, and static or interactive output from data.

| Library | Best at | Output | Notes |
|---------|---------|--------|-------|
| **NetworkX** | Graph analysis + quick drawing | matplotlib (static) | The standard for analysis (metrics, algorithms, generators). Its drawing is basic — compute in NetworkX, then render with Graphviz/pyvis/Plotly for anything polished. Pure-Python, so slow on very large graphs. |
| **igraph** | Fast analysis + decent plotting | Cairo/matplotlib/plotly | C core; handles hundreds of k of nodes; good layouts. |
| **graph-tool** | Very fast analysis + quality drawing | native | C++/Boost; excellent stochastic-block-model tools; harder to install. |
| **Graphviz** (via **pydot** / **pygraphviz**) | Layered/tree layouts from Python | SVG/PNG/PDF | Best auto-layout for DAGs/trees; drive DOT programmatically. |
| **pyvis** | Interactive network in a notebook/HTML | HTML (vis.js) | Wraps vis-network; quickest path to an interactive, shareable graph from Python. |
| **Plotly** | Interactive network, Sankey, treemap, sunburst, icicle | HTML/notebook | One library covers node-link *and* the flow/hierarchy families; good for dashboards. |
| **Bokeh / HoloViews** | Interactive, composable | HTML | HoloViews' declarative graph elements; pairs with datashader. |
| **datashader** (+ holoviews) | Millions of nodes/edges | rasterized | Renders huge graphs by rasterizing rather than drawing marks — the answer when everything else melts. |
| **matplotlib** | Static, publication figures | static | Underlies NetworkX drawing; full control for print. |

Guidance:
- **Analyze then draw**: compute structure/metrics in NetworkX or igraph, then
  hand positions/attributes to a good renderer.
- **Interactive share from a notebook** → pyvis or Plotly.
- **Trees/DAGs** → Graphviz via pydot/pygraphviz.
- **Millions of elements** → datashader/holoviews (or export to Gephi/Graphistry).

## 4. Cross-ecosystem selection notes

- **Don't cross a medium boundary needlessly.** If the graph belongs in a
  Markdown doc, a Mermaid/DOT block beats a bespoke D3 build. If it's a product
  feature, a diagram-as-code tool won't give you the interaction.
- **Compute where the analysis libraries are (Python), render where the audience
  is (web/docs).** Export via a standard format (see
  [storage-formats-apps.md](storage-formats-apps.md)) rather than reimplementing
  algorithms.
- **Layout is reusable across renderers** — dagre/ELK/Graphviz/d3-force positions
  can be computed once and drawn anywhere. Reuse a layout engine before writing
  one.
- **Respect the scale ceilings.** SVG libs (react-flow, D3-SVG) get sluggish in
  the low thousands; Canvas (Cytoscape.js, vis-network) into the ~10k range; WebGL
  (Sigma.js, deck.gl) into the 100k+; beyond that, rasterize (datashader) or go
  GPU/desktop.
