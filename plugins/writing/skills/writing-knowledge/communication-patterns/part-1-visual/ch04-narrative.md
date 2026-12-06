# Chapter 4: Narrative

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**Part**: Part I — Visual Communication
**PDF pages**: 43–54
**Analysis depth**: detailed

## What This Chapter Is About

Chapter 4 shifts focus from *what* to include in a diagram to *how* to order and arrange diagrams — and the content within them — so they tell a coherent story. Where earlier chapters addressed what to include or exclude, this chapter addresses sequence and flow. The core insight is that humans are wired for narrative; even technical audiences need context before detail, and flow before content. All three patterns in this chapter have direct writing equivalents and are highly applicable to structuring documents, arguments, and explanations.

## Key Concepts

### The Big Picture Comes First (Pattern)
Diagrams do not exist in isolation — they are part of a narrative. The *big picture comes first* pattern prescribes that you always give your audience context and the high-level "why" before diving into details. Most diagrams are not the beginning of the story; they are mid-story. Even if your audience wants the fine details, they need to be engaged, oriented, and hooked before they can absorb those details.

The analogy used: when you look at the cover of a LEGO box, you see the exciting assembled model — not a picture of each individual brick (Gregor Hohpe, *The Software Architect Elevator*). Start at the highest relevant level of abstraction and work down. A C4 context diagram should precede a container diagram; a system overview should precede a process diagram; a business context should precede a technical design.

When you skip context, you lose your audience and are unlikely to get your desired response. Ordering your materials to create a narrative — starting with the big picture — is the fix.

In writing: this is the principle of top-down organization. Start with the executive summary, the problem statement, or the thesis before the evidence and implementation detail. Structure a document as: context → rationale → detail → conclusion. In emails and proposals, state the purpose and key message first.

> Source: CP pp. 43–46

### Match Diagram Flow to Expectations (Pattern)
All diagrams have a flow of information — the order in which the audience will naturally read them. The *match diagram flow to expectations* pattern prescribes designing that flow to match the audience's reading conventions. For left-to-right languages, the starting point should be top-left or middle-left. The general flow should be top to bottom and left to right. Requests should flow in the direction of text (left to right); responses should flow in the opposite direction.

Structural diagrams place infrastructure elements at the bottom, systems and containers in the middle, and actors/users at the top. Layered architecture diagrams should have the user-facing layer at the top and work down. Sequence diagrams start top-left and flow left to right with responses returning right to left.

If you cannot rearrange an existing diagram, add a "Start here" label or arrow to guide the audience.

In writing: this is the principle of progressive disclosure — structure a document so that each paragraph or section sets up the next, and no section requires knowledge of a later one. Within paragraphs, put the topic sentence first. Sentences should flow from given (known) information to new information.

> Source: CP pp. 47–50

### Clear Relationships (Pattern)
A diagram has two main elements: components and the relationships between them. Relationships lead the audience through the story. *Clear relationships* prescribes: prefer unidirectional (one-direction) relationships with labels that describe the relationship *in the direction shown*. Bidirectional arrows should be used only when a process truly operates in both directions simultaneously — which is rare. Use pattern and color to differentiate relationship types, paired with a legend.

Five types of relationships identified: hierarchical (parent-child), sequential (ordered steps or process), causal (cause and effect), proportional (relative size or quantity), and spatial (physical arrangement or position).

The principle: make the story that your relationships tell clear and easy for your audience to understand. Without clear relationships, your message gets lost or misinterpreted — leading to wrong implementations, failed approvals, or missed requirements.

In writing: relationships between ideas are expressed through sentence structure, connective words (therefore, however, because, which means), and paragraph sequencing. Ambiguous pronoun references, missing transition words, and unclear causality are the text equivalents of bidirectional or unlabeled arrows. Fix: use explicit connective language, clear antecedents, and logical sequencing.

> Source: CP pp. 51–54

## Patterns and Antipatterns

| Pattern | What it prescribes | Antipattern | What goes wrong |
|---|---|---|---|
| Big Picture Comes First | Start with context and the high level; work down to detail in narrative order | Starting with Detail | Audience lacks context; they cannot absorb the detail or understand why it matters |
| Match Flow to Expectations | Align diagram reading direction with audience convention (left-to-right, top-to-bottom for English) | Counter-Conventional Flow | Audience starts in the wrong place and reads the story backwards or in fragments |
| Clear Relationships | Unidirectional, labeled arrows; distinguish relationship types; avoid bidirectional unless genuinely bidirectional | Ambiguous Relationships | Message is lost or misinterpreted; design is implemented incorrectly; approvals not obtained |

## Most Useful For

- Structuring a document, presentation, or proposal for a new audience
- Ordering sections in technical documentation (overview → architecture → detail → operations)
- Email and message writing (state purpose first, then context, then detail)
- Argument construction (thesis → evidence → conclusion, not the reverse)
- Any multi-artifact deliverable where the audience needs to consume artifacts in a specific order

## Text-Applicability Note

This is arguably the chapter in Part I with the strongest direct applicability to writing:
- **Big Picture Comes First** → executive summary, abstract, topic sentences, problem-statement-first email structure
- **Match Flow to Expectations** → progressive disclosure in document structure; given-to-new sentence construction; paragraph topic sentences
- **Clear Relationships** → explicit connective language (because, therefore, however); avoiding ambiguous pronoun reference; making causal and logical structure explicit

The chapter's opening quote — "After nourishment, shelter, and companionship, stories are the thing we need most in the world" (Philip Pullman) — frames narrative as a fundamental human need that technical communicators should exploit deliberately.

## Go Deeper

To read the full treatment, open the PDF at pages 43–54.
Key passages: p. 43 (narrative as the "how," not just the "what"), p. 43 (LEGO box analogy), p. 45 (losing your audience without context), p. 47 (match diagram flow defined; reading direction), p. 49 (requests vs. responses; directional convention), p. 51 (two main elements of a diagram: components and relationships), p. 53 (five types of relationships).

## Cross-References

- See also: `knowledge/communication-patterns/part-1-visual/ch01-communication-essentials.md` § Mixing Levels of Abstraction for the prerequisite skill of separating levels before ordering them
- See also: `knowledge/communication-patterns/part-1-visual/ch05-notation.md` for how notation choices affect the clarity of relationships
- See also: `knowledge/communication-patterns/part-2-multimodal/ch07-written-communication.md` for written-specific narrative and structure patterns
- See also: `knowledge/PRINCIPLES.md` § Narrative for synthesized version
