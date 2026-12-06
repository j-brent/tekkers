# Designing a Custom Visualization

Reach here only after confirming the honest answer to two questions is *no*:

1. Does any representation in [taxonomy.md](taxonomy.md) fit the data and task?
2. Can any framework in [tooling.md](tooling.md) render it, possibly with a
   configured or combined layout?

Most "we need something custom" moments are actually "we picked the wrong
representation" or "we didn't know library X does this." Custom work is
justified when the data has a **novel shape** (e.g. hypergraph, multilayer/
multiplex network, graph-of-graphs), the **task is unusual** (a comparison or
query no standard view supports), or there's a **hard constraint** (a specific
medium, an extreme scale, a required interaction) that no tool meets.

**Even then, custom means custom *encoding*, not custom infrastructure.** Never
hand-write a layout algorithm, a force simulation, or a rendering/zoom stack —
those are solved and you will do them worse. Reuse the primitives below and design
only the part that's genuinely missing.

## Reusable primitives (build on these)

- **Data structures**: graphology (JS), NetworkX/igraph (Python) — don't invent a
  graph model.
- **Layout engines** (compute positions, draw anywhere): d3-force (force),
  dagre / elkjs (layered, orthogonal routing), cola/WebCoLa (constraints:
  alignment, non-overlap, flow direction), graphology-layout-forceatlas2. ELK in
  particular supports rich constraints and is often enough on its own.
- **Rendering substrates**: SVG (≤ ~1–2k marks, easy interaction/styling),
  Canvas (~10k, manual hit-testing), WebGL via Sigma.js/PixiJS/deck.gl/regl
  (100k+), or rasterization via datashader (millions).
- **Scales & color**: d3-scale, d3-scale-chromatic; colorblind-safe palettes.
- **Interaction**: d3-zoom, quadtree hit-testing, existing brush/lasso helpers.

## Method

1. **State the task as a question** the viewer must answer, precisely. The design
   is judged only by whether it makes that question easy.
2. **Choose the substrate for the position of a mark** — what does x/y (or angle/
   radius) *mean*? Topology (via a layout engine), an attribute (semantic
   substrate: x = time, y = category), or geography. This decision is the design.
3. **Assign visual channels to variables** by perceptual strength: position >
   length > angle > area > color-hue/opacity. Put the most important variable on
   the strongest available channel.
4. **Handle scale up front** — decide the filter/aggregate/level-of-detail
   strategy (see [presentation.md](presentation.md) §2) before drawing; it shapes
   the whole design, not a finishing step.
5. **Prototype small** with a real subset, in the highest-level tool that can
   express it (often D3 or a configured Cytoscape.js), and test the task against
   it before scaling up.
6. **Borrow and combine existing idioms** rather than inventing from zero — most
   good "custom" views are recombinations:
   - node-link + embedded matrices → **NodeTrix** (dense sub-communities as
     matrices inside a sparse overall graph);
   - position nodes by attribute, overlay edges → **semantic substrate**;
   - small multiples of a standard view for comparison or over time;
   - matrix with a custom cell glyph; arc/hive variants for ordered/typed nodes;
   - a standard layout with **custom constraints** (ELK/cola) to enforce
     grouping, alignment, or flow.

## Special data shapes and how to approach them

- **Hypergraph** (edges join >2 nodes): bipartite expansion (nodes + hyperedge
  nodes), or set-visualization techniques (drawn regions / UpSet-style).
- **Multilayer / multiplex** (same nodes, several edge types/layers): small
  multiples per layer, stacked/2.5-D layers, or edge color/style per layer with a
  shared layout.
- **Graph-of-graphs / compound**: compound nodes (Cytoscape.js), or nested
  layouts (lay out communities, then lay out within each).
- **Weighted temporal graph**: storyline for trajectories, animated/differenced
  matrices or small multiples for structural change.
- **Attributed graph where attributes dominate**: semantic substrate beats any
  topology layout — anchor position to the attributes people reason about.

## When to stop

If a configured standard tool gets the task 90% of the way, ship that instead of a
bespoke build — the maintenance and legibility cost of custom work is real. Custom
is worth it when the task is central, recurring, and genuinely unserved. Document
the encoding (what position/color/size mean) prominently, since a novel view has
no learned conventions to lean on.
