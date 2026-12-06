# Chapter 10: Knowledge Management Principles

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**Part**: Part III — Communicating Knowledge
**PDF pages**: 135–152
**Analysis depth**: detailed

## What This Chapter Is About

Chapter 10 lays out the overarching principles for how to organize, store, and present knowledge in software organizations. It argues that most documentation failures are structural — organized around the wrong unit (projects instead of products), written in the wrong form (wall-of-text instead of visual abstractions), and aimed at no particular reader. The chapter covers three major concepts: Products over Projects, Abstractions over Text, and Perspective-Driven Documentation.

## Key Concepts

### Products over Projects

Knowledge organized by project becomes orphaned when the project ends. Knowledge organized by product remains discoverable across all future projects that touch that product. This is a structural choice that has outsized impact on whether documentation is actually found and used.

A **project mindset** stores artifacts per-sprint or per-initiative; finding prior documentation requires knowing that a previous project existed at all. A **product mindset** centralizes all knowledge about a product and references projects from there, not the other way around.
> Source: CP p. 135–137

Practical organization methods include:
- **Centralize documentation**: a single portal, organized by product; link outward when needed
- **Tag instead of folder**: folders force single-category placement; tags allow multi-category membership (product + project + type + author)
- **Use metadata**: YAML frontmatter or equivalent lets tools filter, sort, and auto-build perspectives from the same source artifacts
- **Perspective-driven approach**: organize into stakeholder-facing views (more on this below)
> Source: CP p. 138–139

### Abstractions over Text

Presenting information visually while abstracting away detail is more effective than walls of text. Visuals and text serve different cognitive functions and should be used together, not interchangeably.

**Lists** are most effective when:
- Started with the most important point
- Each item begins with the same part of speech
- Kept to a few sentences per item maximum
- Used with consistent capitalization and grammar
> Source: CP p. 140–141

**Tables** are appropriate when information is relational, comparative, or repeated. They are inappropriate for irregular content that could be quickly summarized. Best uses in architecture: requirements traceability matrices, component interface specs, stakeholder analysis, performance metrics.
> Source: CP p. 141–142

**Visual abstractions** include:
- *Star ratings* (0–5 scale, accessible with border contrast for colorblindness)
- *Harvey balls* (filled-circle scale, one symbol per value — more compact than stars)
- *Traffic lights* (red/amber/green — must include a symbol alongside color for accessibility)
- *Word clouds* (useful for open-ended feedback, stakeholder buy-in sessions, and scanning)
- *Charts, graphs, and diagrams* — communicate trends and patterns without accompanying text
- *Infographics* — good for user-facing docs; must have accessible text equivalent
> Source: CP p. 142–145

### Perspective-Driven Documentation

A **perspective** is a collection of one or more artifacts (diagrams, text, tables) that address one or more concerns of a particular stakeholder. The pattern organizes documentation around *who needs it and why* rather than around what the author happened to write.

Documentation exists for stakeholders — developers, architects, product owners, security teams, customers — each with completely different needs and timing. Traditional word-processor-based documentation cannot address this without massive duplication.
> Source: CP p. 146

**DRY Perspectives**: A key principle is Don't Repeat Yourself. An artifact should exist in exactly one place and be *embedded* into multiple perspectives. Tools must support embedding (not copying) so that when the original updates, all perspectives update automatically. Brittle links (broken by moves/renames) are a risk; dynamic links (maintained by the tool) are preferred.
> Source: CP p. 147

**Fractal Perspectives**: Perspectives can be nested. A reusable grouping of artifacts becomes its own perspective, which can be embedded in another perspective, which can be embedded in yet another. This enables templates and checklists for common stakeholder concerns.
> Source: CP p. 148

**Implementing Perspectives** — tool requirements:
- Tags and metadata on artifacts (for filtering and auto-assembly)
- Embedding and referencing support (not just linking)
- Flat structure (tags replace folder hierarchies)
- Templates and checklists (for repeatable perspective types)
- Layers in diagramming tools (so one master diagram produces multiple audience-specific views)
> Source: CP p. 149–150

## Patterns and Antipatterns

| Pattern | What it prescribes | Antipattern | What goes wrong |
|---|---|---|---|
| Products over Projects | Organize all docs under the product they describe; reference from projects | Project-organized docs | Knowledge is lost when the project closes; new teams can't find it |
| Abstractions over Text | Use lists, tables, visuals, and diagrams alongside prose | Wall of text | Readers skip, scan poorly, miss key information |
| Perspective-Driven Documentation | One artifact, embedded in multiple stakeholder views | Duplicated documents | Copies diverge; maintenance burden explodes |
| DRY Perspectives | Single authoritative artifact instance, referenced everywhere | Copy-paste documentation | Updates must be made in N places; drift is inevitable |
| Tags over Folders | Multi-tag artifacts to allow multiple classification schemes | Folder hierarchy | Artifact can only live in one folder; cross-cutting views are impossible |
| Fractal Perspectives | Nest perspectives for reuse; create templates | One-off per-stakeholder pages | Every new stakeholder requires building from scratch |

## Most Useful For

- Deciding how to structure a documentation portal or wiki
- Choosing between folder hierarchies and tag-based systems
- Designing documentation for multiple simultaneous audiences (the central writing assistant use case)
- Understanding why documentation gets stale and how to prevent it
- Choosing knowledge management tooling (Confluence, Notion, Obsidian, SharePoint)

## Go Deeper

To read the full treatment, open the PDF at pages 135–152.

## Cross-References

- See also: [ch11-knowledge-and-people.md](ch11-knowledge-and-people.md) — shares the load and feedback principles extend these ideas
- See also: [ch12-effective-practices.md](ch12-effective-practices.md) — ADRs and Documentation as Code are the implementation patterns for knowledge management
- See also: [INDEX.md](INDEX.md) — Part III overview
