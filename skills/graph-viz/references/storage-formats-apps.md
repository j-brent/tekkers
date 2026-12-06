# Storage, Interchange Formats & Exploration Apps

Knowing the data-side ecosystem matters as much as the rendering side: it
determines how you get data *into* a tool, and which off-the-shelf explorer to
reach for before building anything. The recurring move is **let the format be the
bridge** — analyze in one tool, render in another, via a standard interchange
format, instead of reimplementing.

## Table of contents

1. [Interchange formats](#1-interchange-formats)
2. [Graph databases](#2-graph-databases)
3. [Desktop & GPU exploration apps](#3-desktop--gpu-exploration-apps)
4. [Choosing a format / handoff](#4-choosing-a-format--handoff)

---

## 1. Interchange formats

| Format | Shape | Carries attributes? | Ecosystem | Use when |
|--------|-------|---------------------|-----------|----------|
| **Node-link JSON** (`{nodes:[], links:[]}`) | General graph | Yes (arbitrary) | D3, Cytoscape.js, NetworkX (`node_link_data`), pyvis | Web rendering; the lingua franca for JS libs. |
| **GraphML** (XML) | General graph | Yes, typed | NetworkX, Gephi, Cytoscape, yEd, igraph | Rich, portable, tool-agnostic archival/exchange. The safe default for round-tripping. |
| **GEXF** (XML) | General + **dynamic** | Yes, incl. time | Gephi, NetworkX | Gephi-native; supports temporal graphs. |
| **DOT** (Graphviz) | General, great for DAG/tree | Yes (style + data) | Graphviz, pydot, many | Auto-layout via Graphviz; also human-writable. |
| **CSV edge list** (`source,target[,weight,…]`) | General | Limited (columns) | Everything; pandas | Simplest ingest; pair with a node CSV for attributes. |
| **Adjacency list / matrix** | General | Weight only | NetworkX, igraph, numpy | Compact for dense graphs; matrix for matrix views. |
| **Pajek `.net`** | General | Some | Gephi, igraph | Legacy network-analysis format; still common in academia. |
| **RDF / Turtle / N-Triples** | Triple store (subject-predicate-object) | Yes (typed edges) | SPARQL stores, knowledge graphs | Semantic/knowledge graphs; query with SPARQL. |
| **Cypher / openCypher** | Property graph (query + create) | Yes (labels + props) | Neo4j, Memgraph | Property-graph DBs; export/query, not a file archive per se. |

Practical notes:
- **NetworkX is a convenient hub**: it reads/writes GraphML, GEXF, DOT, edge
  lists, adjacency, node-link JSON — use it to convert between ecosystems.
- Keep **node attributes and edge attributes** with the graph (GraphML/GEXF/JSON)
  rather than in a side file that drifts out of sync.
- For the web, **node-link JSON** is almost always the target; generate it from
  whatever you analyzed in.

## 2. Graph databases

When relational data is *stored* as a graph, start with the database's own
tooling for exploration, then export for polished/published output.

| Database | Model | Query | Built-in visualization |
|----------|-------|-------|-------------------------|
| **Neo4j** | Property graph | Cypher | **Neo4j Browser** (query results as node-link), **Bloom** (business-user exploration), viz libraries (neovis.js). |
| **Memgraph** | Property graph | Cypher | **Memgraph Lab** with graph view; streaming-friendly. |
| **ArangoDB** | Multi-model (graph + doc) | AQL | Built-in graph viewer. |
| **Amazon Neptune** | Property graph + RDF | Gremlin / SPARQL | Neptune workbench / graph-explorer. |
| **TigerGraph** | Property graph | GSQL | GraphStudio visual explorer. |
| **JanusGraph** | Property graph | Gremlin | Via external tools (Graphexp, Cytoscape). |
| **RDF stores** (GraphDB, Blazegraph, Stardog) | Triples | SPARQL | Store-specific explorers; often export to Gephi. |

Guidance:
- For **ad-hoc exploration** of what's in the DB → native browser/explorer
  (Neo4j Browser/Bloom, Memgraph Lab). Fast, no build.
- For a **product feature** → query the DB, ship node-link JSON to a JS library
  (Cytoscape.js/Sigma.js); some DBs offer embeddable viz libs (neovis.js).
- For **analysis** → pull into NetworkX/igraph via a query + export.

## 3. Desktop & GPU exploration apps

For interactively exploring a *real, large* network — the thing browsers and
notebooks struggle with. These aren't build targets; they're where a human goes to
understand a big graph, then exports a view or metrics.

| App | Best at | Notes |
|-----|---------|-------|
| **Gephi** | Large-scale exploration, community detection, ForceAtlas2 layout, network metrics | The standard free tool for "I have a big network, help me see and measure it." Imports GraphML/GEXF/CSV; exports images/SVG/PDF and data. |
| **Cytoscape** (desktop) | Biological networks, rich plugins (apps) | Deep in bioinformatics; general enough for other domains. |
| **yEd** | Hand-curated diagrams with good auto-layout | Great when you want manual control *plus* automatic layout; not for analysis. |
| **Graphistry** | GPU-accelerated exploration of very large graphs | Handles millions of edges; hosted/commercial. |
| **KeyLines / ReGraph / Ogma** (Cambridge Intelligence / Linkurious) | Production link-analysis UIs | Commercial JS SDKs for fraud/intel-style investigations. |
| **Neo4j Bloom** | Business-facing graph exploration | Natural-language-ish querying over a property graph. |

Guidance:
- **"I need to understand this large network"** → Gephi first (free, powerful).
- **Publication figure from a big graph** → lay it out and style in Gephi, export
  SVG/PDF, finish in a vector editor.
- **Bio data** → Cytoscape desktop.
- **Millions of nodes, interactive** → Graphistry or a GPU/rasterized web stack.

## 4. Choosing a format / handoff

Common handoffs, and the format that bridges them:

- **Analyzed in Python, render on web** → NetworkX → node-link JSON → D3/Cytoscape.js.
- **Explore in Gephi, then publish** → GraphML/GEXF → Gephi → SVG/PDF.
- **In a graph DB, want analysis** → Cypher/Gremlin/SPARQL query → edge list or
  JSON → NetworkX/igraph.
- **Round-trip between tools without losing attributes** → GraphML (typed,
  tool-agnostic) or GEXF (if dynamic).
- **Just need it in a doc** → skip formats entirely; generate Mermaid/DOT text
  from the data.
