# Part III: Communicating Knowledge — Index

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**PDF pages**: 133–194
**Part summary**: Three chapters covering how to organize, maintain, and effectively produce knowledge artifacts in software organizations.

## Part Overview

Part III moves from *what* to communicate (Parts I and II) to *how to manage the knowledge itself*. The core argument: most documentation fails not because people don't write it, but because it is organized around the wrong unit (projects instead of products), aimed at no particular reader, maintained by too few people, and created too early or too speculatively.

The part introduces three categories of solution:
1. **Structural principles** (Ch. 10): Products over Projects, Abstractions over Text, Perspective-Driven Documentation
2. **People patterns** (Ch. 11): Feedback loops, sharing the load, just-in-time creation
3. **Concrete practices** (Ch. 12): ADRs, Architecture Characteristics, Documentation as Code

## Chapters

| File | Chapter | Pages | Key Concepts |
|---|---|---|---|
| [ch10-knowledge-management.md](ch10-knowledge-management.md) | Ch. 10: Knowledge Management Principles | 135–152 | Products over Projects, Abstractions over Text, Perspective-Driven Documentation, DRY, Fractal Perspectives |
| [ch11-knowledge-and-people.md](ch11-knowledge-and-people.md) | Ch. 11: Knowledge and People | 153–167 | Feedback Early and Often, Share the Load, Nonproprietary Formats, Just-in-Time Architecture |
| [ch12-effective-practices.md](ch12-effective-practices.md) | Ch. 12: Effective Practices | 169–194 | ADR structure and template, Architecture Characteristics, Documentation as Code |

## Key Principles at a Glance

- **Organize by product, not project.** Documentation tied to projects disappears when projects close.
- **Prefer embedding over copying.** One source artifact, referenced from multiple stakeholder perspectives (DRY).
- **Visuals abstract, text explains.** Use lists, tables, diagrams, and visual scoring as primary communication, not decoration.
- **Get feedback before investment compounds.** The sunk cost fallacy is the enemy of good documentation.
- **Use nonproprietary formats.** Markdown, draw.io, Git — anything that doesn't require a license to read or edit.
- **Write ADRs for hard-to-reverse decisions.** Document the reasoning, not just the outcome. Use the Consultation section to show your work.
- **Keep ≤7 architecture characteristics.** Name your priorities explicitly; use them as criteria in ADRs.
- **Treat documentation as code.** Version control, review, automated build, automated publish.

## Most Relevant for Writing Assistant Use Cases

- **Choosing documentation structure**: Ch. 10 (Perspective-Driven Documentation, Products over Projects)
- **Arguing for plain-text formats**: Ch. 11 (Nonproprietary Formats, Share the Load)
- **Writing a decision document**: Ch. 12 (ADR structure template at p. 171)
- **Deciding what NOT to write**: Ch. 11 (Just-in-Time Architecture)
- **Presenting information clearly**: Ch. 10 (Abstractions over Text — lists, tables, visual scoring)

## Cross-References (Outside Part III)

- Part IV (Chs. 13–15) covers remote communication channels — see [../part-4-remote/INDEX.md](../part-4-remote/INDEX.md)
- The ADR template also appears in Ch. 9 (p. 130) in the context of logos/argumentation
- Architecture Characteristics are referenced in Ch. 15's Remote Tools section (p. 248) for tool selection
