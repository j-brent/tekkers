# Chapter 5: Notation

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**Part**: Part I — Visual Communication
**PDF pages**: 55–66
**Analysis depth**: detailed

## What This Chapter Is About

Chapter 5 addresses the system of symbols used to create diagrams — and the mistakes made when choosing or applying notation. The four antipatterns here all stem from the same root error: prioritizing the notation over the audience. Whether that means using icons as if they were universally understood, forcing UML on an audience that cannot read it, mixing two diagram categories in one artifact, or breaking mental models without justification, the result is a diagram that tests the audience rather than serves them. This chapter is primarily about visual notation but contains principles — especially around mental models and single responsibility — that transfer to written communication.

## Key Concepts

### Using Icons to Convey Meaning (Antipattern)
Cloud provider and technology icons (Azure, AWS, Java, SQL Server, etc.) have become an almost-formal notation in technical diagrams. The antipattern is using icons as the *sole or primary* means of communication, without labels, on the assumption that the audience knows what every icon represents. This assumption will fail for any audience member who is not deeply familiar with that provider's icon set — and icon sets change frequently.

The fix: use icons *in addition to* labels and other textual information. The diagram should remain understandable if all icons are removed. If you cannot add labels to an existing icon-only diagram, add a legend defining each icon used. Test this by mentally removing all icons and checking whether the message survives.

Do not lift diagrams directly from cloud provider documentation for use with a mixed audience — those diagrams assume the reader knows the icon vocabulary.

In writing: the analogue is using acronyms, jargon, or domain-specific shorthand as if they are universally understood. Like unlabeled icons, undefined acronyms work only for insiders and exclude everyone else. Fix: define terms on first use; include a glossary.

> Source: CP pp. 55–56

### Using UML for UML's Sake (Antipattern)
UML is a useful notation when used appropriately, but the antipattern is defaulting to UML regardless of whether it serves the audience or the diagram's goal. UML has 14 diagram types; few professionals use most of them; many audiences — including technical ones — cannot reliably read a UML diagram without help. UML can also go out of date quickly (especially in Agile environments) and requires expert knowledge to create and update correctly, creating a bottleneck.

The key question before using any formal notation: *What am I trying to communicate? Who is my audience? What knowledge do they have?*

Alternatives to full UML: provide a legend that explains the symbols being used (useful when you cannot edit the diagram); simplify UML by replacing method names and formal notation with descriptive labels (Figure 5-5 in the book shows this works well); use a simpler notation like C4 that communicates more to more people with a lower knowledge barrier; or create an informal notation with a legend.

You do not have to use UML exactly as specified if it does not meet your needs. Adapt the notation to the audience, and communicate any variations explicitly.

In writing: formal templates (e.g., strict ADR formats, RFC structures) can suffer from the same antipattern — filling in the template for its own sake rather than asking whether the format serves the reader. The fix is the same: understand the purpose, adapt to your audience, and communicate any deviations from convention.

> Source: CP pp. 57–60

### Mixing Behavior and Structure (Antipattern)
UML and most diagram types separate into two categories: *structural* diagrams (showing the *what* and *where* — components, relationships, location) and *behavioral* diagrams (showing the *how* and *to whom* — data flows, state changes, sequences). The antipattern is including both in one diagram, violating the *single responsibility principle* (one diagram, one message).

A diagram that tries to simultaneously show system structure and data flow ends up communicating neither clearly. The fix: apply the single-responsibility principle to diagrams. Split structural and behavioral concerns into separate diagrams. Each should have one clear message.

The single-responsibility principle transfers directly to writing: a paragraph should have one topic; a section should have one purpose; a document should have one primary audience and one primary goal. Mixing description, analysis, recommendation, and implementation detail in one undifferentiated block is the text equivalent of mixing structure and behavior.

> Source: CP pp. 61–63

### Going Against Expectations (Antipattern)
Your audience has built *mental models* throughout their lives — internal representations of how things work, including how colors, shapes, symbols, and layouts communicate meaning. The *going against expectations* antipattern occurs when a diagram breaks a mental model without good reason, causing confusion.

Examples: using red as a positive indicator when audiences associate red with danger or error; using triangles to indicate stability when they conventionally indicate dynamic tension or action; using a layout that flows right-to-left for a left-to-right-language audience.

Color meanings vary by culture (red means danger in Western contexts; good luck in some Asian contexts). Shape meanings also vary. Breaking conventions in technology choices similarly requires strong justification.

The fix: use audience mental models deliberately and to your advantage. Follow conventional meanings for colors, shapes, and symbols. If you must break a convention (for a good reason), introduce the new convention explicitly and explain the benefits. Be conscious of the deviation rather than accidental about it.

In writing: this is the principle of meeting genre expectations. A reader who picks up what appears to be a technical specification expects a certain structure and tone. A document that looks like a specification but reads like a narrative essay is going against expectations without justification. Format choices (tone, register, document structure) should match audience expectations — and conscious deviations should be flagged.

> Source: CP pp. 64–65

## Patterns and Antipatterns

| Pattern | What it prescribes | Antipattern | What goes wrong |
|---|---|---|---|
| Icons with Labels | Use icons as supplements to labels; ensure diagram works without icons | Using Icons to Convey Meaning | Audience unfamiliar with icon set cannot read the diagram |
| Audience-Appropriate Notation | Choose notation based on audience knowledge and diagram goal; adapt as needed; provide legend | Using UML for UML's Sake | Audience cannot read the notation; diagram goes stale; bottleneck in creation/updates |
| Single-Responsibility Diagrams | Separate structure diagrams from behavior diagrams; one diagram = one message | Mixing Behavior and Structure | Neither message communicates clearly; audience receives a confusing hybrid |
| Meet Mental Models | Use conventional color, shape, and symbol meanings; signal deliberate deviations explicitly | Going Against Expectations | Audience is confused by unexpected conventions; communication fails |

## Most Useful For

- Choosing whether to use a formal notation or a simpler alternative
- Reviewing a diagram (or document) for mixed purposes that should be separated
- Any artifact for an audience with variable familiarity with notation or domain conventions
- Evaluating whether to follow a template or adapt it to the audience

## Text-Applicability Note

Three of the four antipatterns transfer to writing:
- **Using Icons to Convey Meaning** → using unexplained acronyms, jargon, or insider shorthand
- **Using UML for UML's Sake** → filling in a template or format for its own sake rather than the reader's benefit
- **Mixing Behavior and Structure** → the single-responsibility principle applied to paragraphs, sections, and documents
- **Going Against Expectations** → violating genre conventions or reader expectations without signaling the deviation

The single-responsibility principle is the most broadly applicable concept in this chapter: one message per artifact, one topic per section, one purpose per paragraph.

## Go Deeper

To read the full treatment, open the PDF at pages 55–66.
Key passages: p. 55 (icons-as-notation problem introduced), p. 56 (test: remove icons and check if message survives), p. 57 (UML antipattern defined; the key question), p. 60 (simplifying UML with descriptive labels), p. 61 (single-responsibility principle defined and applied to diagrams), p. 62 (structural vs. behavioral separation), p. 64 (mental models defined; cultural color variation), p. 65 (how to handle deliberate convention-breaking).

## Cross-References

- See also: `knowledge/communication-patterns/part-1-visual/ch01-communication-essentials.md` § Know Your Audience for the prerequisite of understanding audience knowledge before selecting notation
- See also: `knowledge/communication-patterns/part-1-visual/ch03-accessibility.md` § Include a Legend for when and how to provide notation keys
- See also: `knowledge/communication-patterns/part-2-multimodal/ch07-written-communication.md` § Acronym Hell for the written-communication equivalent of icon-only notation
- See also: `knowledge/PRINCIPLES.md` § Single Responsibility for synthesized version
