# Chapter 1: Communication Essentials

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**Part**: Part I — Visual Communication
**PDF pages**: 3–16
**Analysis depth**: detailed

## What This Chapter Is About

Chapter 1 is the mandatory foundation for all of Part I. It introduces the three core patterns that every diagram (and, by extension, every communication artifact) must get right before any other improvements matter: knowing who your audience is and what they need, keeping each artifact to a single level of abstraction, and linking related artifacts together so audiences can navigate between them. Without these essentials, every other pattern in the book is built on sand. The chapter is highly relevant to writing assistance because all three patterns apply directly to written communication, not just diagrams.

## Key Concepts

### Know Your Audience
The *know your audience* pattern (also called *understanding your customer*) is the central act of designing any communication artifact. Your diagram's — or document's — purpose is to communicate successfully with a specific audience. You cannot do this without knowing who they are, what they need from you, what you need from them, what their technical understanding is, and what level of detail they require. Different audiences (developers, architects, product owners, customers, business analysts) need different diagram types, different vocabulary, and different levels of detail. Identifying the audience is the first act; asking the four questions below is the second.

The four audience questions to ask before creating any communication artifact:
1. *What do they want from you?* — their needs and expectations; what information will let them act or decide.
2. *What do you want from them?* — sign-off, a decision, agreement; make this explicit.
3. *What is their technical understanding?* — determines vocabulary, diagram type, and notation.
4. *What level of detail do they need?* — determines granularity; more detail is not always better.

Also consider: are audience members native speakers of your language? Do they have different cultural backgrounds?

> Source: CP pp. 3–6

### Mixing Levels of Abstraction (Antipattern)
*Mixing levels of abstraction* is a communication antipattern with a direct counterpart in code (a "code smell"). Putting information from multiple levels of detail into one diagram — or one document — creates clutter and confusion. *Levels of abstraction* refers to the granularity or generality of information: high-level views show major components and relationships; low-level views show implementation detail. Each artifact should operate at exactly one level. The C4 model (Context, Container, Component, Code) is the book's primary illustration of how to create separate artifacts for each abstraction level and allow audiences to navigate between them.

This antipattern applies directly to writing: a document that mixes executive summary, detailed technical specification, and implementation notes in undifferentiated prose is committing the same error. Each document, section, or paragraph should operate at a consistent level of detail.

> Source: CP pp. 7–10

### Representational Consistency
*Representational consistency* is the pattern of linking discrete artifacts — diagrams, documents, sections — together so that audiences can navigate between them and see how they fit together. When your audience has to work hard to understand how artifact A relates to artifact B, you risk unsuccessful communication. C4 diagrams achieve representational consistency by using a dashed box at the container level that matches the central box at the context level. Data flow diagrams achieve it by using shared numbers and letters across levels. For informal diagrams, you can create explicit links using similar labeling.

In writing, representational consistency means: use cross-references, shared terminology, and explicit links between documents and sections. Refer to diagrams explicitly in text ("Figure 1: System X context diagram"). Reduce your audience's cognitive load by making connections explicit rather than expecting them to be inferred.

> Source: CP pp. 11–15

## Patterns and Antipatterns

| Pattern | What it prescribes | Antipattern | What goes wrong |
|---|---|---|---|
| Know Your Audience | Identify who will read/view the artifact, ask the four questions, design to their needs | Undifferentiated audience assumption | Artifact works for no one; wrong level of detail, wrong vocabulary, wrong diagram type |
| Single Level of Abstraction | Each artifact covers one level of detail only; create separate artifacts for other levels | Mixing Levels of Abstraction | Clutter and confusion; audiences cannot determine what the artifact is trying to say |
| Representational Consistency | Link related artifacts explicitly so audiences can navigate between them | Isolated artifacts | Audiences cannot understand how artifacts relate; cognitive load spikes at transitions |

## Most Useful For

- Any writing task where the audience is mixed or unknown (forces audience analysis before writing)
- Deciding how to structure a document — what belongs in this document vs. a separate one
- Technical documentation that must serve both technical and business audiences
- Any situation where you are producing a set of related artifacts (documents, diagrams, sections) that need to work together coherently
- Reducing the length and complexity of a document by identifying what belongs at a different level of abstraction and separating it out

## Text-Applicability Note

All three patterns in this chapter apply equally to written communication:
- **Know Your Audience** — is the foundational act of any writing task. Applies verbatim.
- **Mixing Levels of Abstraction** — equivalent to mixing executive summary, specification, and implementation notes in one unstructured document. Fix: separate into distinct sections or documents, each at one level.
- **Representational Consistency** — equivalent to cross-referencing, shared terminology, and explicit document hierarchy. Fix: use explicit references, consistent naming, and navigational aids (tables of contents, links, numbered sections).

## Go Deeper

To read the full treatment, open the PDF at pages 3–16.
Key passages: p. 3 (pattern/antipattern definitions for the whole of Part I), p. 6 (the four audience questions), p. 7 (levels of abstraction defined), p. 10 (C4 model as levels-of-abstraction example), p. 11 (representational consistency defined), p. 15 (cognitive load and explicit linking tip).

## Cross-References

- See also: `knowledge/communication-patterns/part-1-visual/ch02-clarify-the-clutter.md` for reducing cognitive load once audience is known
- See also: `knowledge/communication-patterns/part-1-visual/ch04-narrative.md` for ordering artifacts so they serve the audience's narrative needs
- See also: `knowledge/PRINCIPLES.md` § Audience-First for synthesized version
