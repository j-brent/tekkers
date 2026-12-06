---
name: onw-pick-the-shape
description: Choose the best visual form for a piece of agent-to-human communication in Markdown (a sentence, list, table, Mermaid diagram, collapsible details or headed sections) and build it well. Use when content is a sequence, comparison, system, flow, timeline or long reference, when a reply needs structure, or when the onw-write-for-humans skill reaches its shaping step.
metadata:
  author: br
  version: "1.0"
---

# Pick the shape

The same facts can be a wall of text or a glance. This skill decides which form each part of a message should take, then builds it to the standards in *Communication Patterns* (Part I on visuals, ch. 10 "Abstractions over text") and *Writing That Works* (ch. 2 on organizing patterns, ch. 7 on design, ch. 15 on writing for screens).

The default surface is Markdown with common extensions: tables, task lists, `<details>`, GitHub alerts and Mermaid. See `references/markdown-patterns.md` for surface caveats.

## Principle

**Use the lightest form that carries the meaning.** Prose is the default for one idea. Every list, table, heading or diagram must earn its place by making something faster to find, compare or follow. Structure for its own sake is slop too.

## Decide by the shape of the content

Look at what the content *is*, not how long it is:

| The content is… | Use | Not |
|---|---|---|
| One point, a yes/no, a short result | 1–3 sentences | Headings, bullets |
| An argument or explanation with reasons | Short paragraphs, point first | Bullet fragments that lose the "because" |
| Steps someone will follow in order | Numbered list, one action per step | Prose |
| Parallel items in no particular order | Bulleted list | Numbered list |
| Items compared on the same attributes | Table (rows = items, columns = attributes) | Bullets with "**Label:**" headers |
| Options to choose between | Table with a recommendation row or column, plus a sentence | Long pros/cons prose |
| Exact values, metrics, before/after | Table | Chart-like prose |
| Components and how they connect | Mermaid `flowchart` (structure) | Paragraphs of "X calls Y which calls Z" |
| Who talks to whom, in what order | Mermaid `sequenceDiagram` | Numbered prose |
| States and transitions | Mermaid `stateDiagram-v2` | Prose |
| Events over time | Table with times, or Mermaid `timeline` / `gantt` | Narrative |
| A decision tree / triage | Mermaid `flowchart` with labelled branches | Nested bullets |
| Long reference material (logs, full lists, raw output) | `<details>` block, or a link | Inline wall |
| A document readers will scan by section | Headings in sentence case that state each section's point | One long block |
| Something the reader must not miss (warning, irreversible step) | One GitHub alert (`> [!WARNING]`) or a bold lead-in | Many bolds or many alerts |

The order of sections follows *Writing That Works* (ch. 2): decreasing importance for most messages; sequential for procedures; chronological for incidents; comparison for options; general-to-specific for explanations.

## Build rules

### Lists
- Most important item first. Numbers only when order matters (readers assume numbers mean something).
- Same grammatical form for every item; similar lengths. Introduce the list with a full sentence and colon.
- One level deep, two at most. If you need a third, use sections or a table.
- Between 2 and ~7 items. One item is a sentence; 12 items is a table or groups.

### Tables
- Introduce with a sentence that says what the table shows.
- One kind of data per column; short headers; units in the header.
- At most about two sentences per cell; otherwise use a list or sections.
- Don't make a table for 2×2 information a sentence can carry.
- Keep it under ~6 columns so it fits narrow screens.
- Put the conclusion in text above the table. The table supports the conclusion; it doesn't replace it.

### Headings
- Only for messages long enough to scan (roughly 300+ words) or with clearly separate parts.
- Sentence case; make them say the point ("Option B is cheaper over three years"), not the topic ("Cost analysis").
- Never more headings than paragraphs.

### Collapsible detail
Use `<details><summary>…</summary>…</details>` for anything a few readers need and most don't: full logs, file lists, method notes, raw data. The summary line says what's inside and why someone would open it ("Full test output (212 tests)"). Never hide warnings, asks or caveats.

### Emphasis
At most one bold per paragraph, for what a skimmer must not miss. No emoji decoration; ✅/❌ in a status table column is fine. Use `code` only for code, paths, commands and literal values.

### Diagrams
Use a Mermaid diagram when the reader must understand relationships, flow or sequence that prose would describe in a tangle. Follow `references/mermaid-guide.md`. The essentials:

- **One diagram, one message, one level of abstraction.** Big picture first; a second diagram for detail if needed.
- **Structure or behaviour, not both** in one diagram.
- **Small:** about 9 nodes or fewer. Split rather than shrink.
- **Labels on every node and edge**, written for the reader. Edges get verbs ("sends order", "reads"). Edges go one way, with labels that read in the arrow's direction.
- **Flow matches reading:** `LR` for pipelines and requests, `TD` for hierarchies and decisions. Start at top-left.
- **Never colour alone** for meaning; use text or line style, and add a legend line under the diagram if styling carries meaning.
- **A sentence before it** stating what it shows; the diagram supports that sentence.

## Check the shaped message

- [ ] The first lines still carry the headline; structure didn't push it down.
- [ ] Each list, table, heading and diagram makes something faster to find, compare or follow.
- [ ] Nothing important is only inside a table, diagram or `<details>`; the text says the conclusion.
- [ ] It reads well on a narrow screen: short tables, no wide code lines in prose.
- [ ] Diagrams render (valid Mermaid, quoted labels with special characters).

## References

- `references/mermaid-guide.md`: diagram rules from *Communication Patterns* Part I, with syntax templates and pitfalls.
- `references/markdown-patterns.md`: ready-to-use Markdown snippets and notes on each surface.
