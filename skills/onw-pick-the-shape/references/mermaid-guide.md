# Mermaid guide

These are the rules from *Communication Patterns* Part I (chapters 1–6), applied to Mermaid diagrams in Markdown. They come with templates and syntax pitfalls.

## Before you draw

Answer these, or don't draw:

1. **Who is it for, and what should they take away?** Write that takeaway as the sentence that goes above the diagram.
2. **Which one level of abstraction?** Context (the system and its neighbours), container (the main parts inside), component, or code. Pick one per diagram (*mixing levels of abstraction*).
3. **Structure or behaviour?** Structure shows what exists and where (flowchart of components). Behaviour shows how and in what order (sequence, state, flow). One per diagram (*mixing behaviour and structure*).
4. **Is a diagram better than a sentence or list?** If it has two or three nodes in a line, write a sentence.

## Rules

| Rule | From | In practice |
|---|---|---|
| Know your audience | ch. 1 | Business readers get plain labels and no tech names; developers can get service names. |
| One level of abstraction | ch. 1 | Don't put "Payment system" next to "Redis cache". |
| Representational consistency | ch. 1 | If there is a detail diagram, label its subgraph exactly as the node in the overview. |
| Avoid colour overload | ch. 2 | Default styling. Add one `classDef` at most, with meaning. |
| Avoid boxes in boxes | ch. 2 | One level of `subgraph` nesting, rarely two. |
| Avoid the spiderweb | ch. 2 | About 9 nodes or fewer; few crossing edges; split by concern. |
| Balance text | ch. 2 | Node labels of 1–5 words; detail goes in the text, not the node. |
| Don't rely on colour | ch. 3 | Meaning in text or line style (`-.->` for async, `==>` for the main path), plus a legend line. |
| Include a legend | ch. 3 | One line under the diagram when shapes or line styles carry meaning. |
| Appropriate labels | ch. 3 | Every node says what it is; every edge says what it does. |
| Big picture first | ch. 4 | Overview diagram before any detail diagram. |
| Match flow to expectations | ch. 4 | Start top-left; `LR` for pipelines and requests, `TD` for hierarchies and decisions; responses flow back. |
| Clear relationships | ch. 4 | One-way arrows labelled in the arrow's direction; two-way only when truly symmetric. |
| Labels, not icons | ch. 5 | No icon-only nodes; logos and emoji add nothing a label doesn't. |
| Meet expectations | ch. 5 | Databases as cylinders `[(…)]`, people or actors at the top or left, infrastructure at the bottom. |
| Visual balance | ch. 6 | Roughly symmetric fan-out; don't hang one long branch off a compact graph. |

## Templates

### Structure: system context or containers (`flowchart`)

Use it for what talks to what. A sentence before the diagram says the takeaway.

```mermaid
flowchart LR
  user["Customer"] -->|"places order"| web["Web shop"]
  web -->|"charges card"| pay["Payment service"]
  web -->|"saves order"| db[("Orders DB")]
  pay -.->|"payment event (async)"| mail["Email service"]
```
*Dashed line = asynchronous message.*

### Behaviour: request flow over time (`sequenceDiagram`)

Use it for who calls whom, in order. Requests go left to right; responses return.

```mermaid
sequenceDiagram
  participant U as User
  participant A as Auth API
  participant C as Token cache
  U->>A: Reset password
  A->>C: Clear old token
  A-->>U: Confirmation email sent
```

### Decision or triage (`flowchart TD`)

```mermaid
flowchart TD
  start{"Did tests pass?"} -->|"yes"| ship["Ship to staging"]
  start -->|"no"| flaky{"Same test failed before?"}
  flaky -->|"yes"| rerun["Re-run once, then file a flaky-test ticket"]
  flaky -->|"no"| fix["Fix before shipping"]
```

### States (`stateDiagram-v2`)

```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Decided: owner decides
  Decided --> Superseded: new ADR replaces it
```

### Timeline (`timeline`) for incidents and history

```mermaid
timeline
  title Checkout outage, 4 Dec (UTC)
  14.00 : Deploy v2.3
  14.02 : Error rate rises to 12%
  14.20 : Rolled back
  14.25 : Errors back to normal
```

### Plan (`gantt`), only when dates and overlap matter

```mermaid
gantt
  dateFormat YYYY-MM-DD
  title Migration plan
  section Prepare
  Schema changes :a1, 2026-12-07, 3d
  section Move
  Copy data      :after a1, 2d
  Switch traffic :1d
```

## Syntax pitfalls (avoid render failures)

- Quote labels that contain spaces, punctuation, parentheses, slashes or colons: `A["Auth API (v2)"]`, `-->|"reads/writes"|`.
- Node IDs: letters, digits and underscores only; put the human text in the label. Avoid `end` as an ID; it is reserved.
- No Markdown inside labels (bold, links). Use `<br>` sparingly for line breaks.
- In `sequenceDiagram`, avoid semicolons and `#` in messages; aliases (`participant A as Auth API`) keep lines short.
- In `timeline`, the first colon separates the time from the event, so write times as `14.00`, not `14:00`.
- `timeline` and `gantt` are newer; if the surface may not support them, use a table.
- Test in your head: every edge has a label, every node is connected, and there are no orphans.

## When not to use Mermaid

- Two or three items in a line: write a sentence.
- Exact numbers: use a table.
- The reader will see it in a surface without Mermaid (plain terminal, Slack): use a numbered list or table instead, or attach a rendered image if the surface supports it.
