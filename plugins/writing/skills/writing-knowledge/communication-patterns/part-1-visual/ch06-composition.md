# Chapter 6: Composition

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**Part**: Part I — Visual Communication
**PDF pages**: 67–84
**Analysis depth**: detailed

## What This Chapter Is About

Chapter 6 is the final chapter in Part I and addresses the physical arrangement of diagrams — canvas size, orientation, style, scale, and balance. Where previous chapters addressed what to include and how to order it, this chapter addresses how the artifact is presented as a physical object in its consumption environment. Visual composition is consequential: it communicates status, credibility, and intent independently of the diagram's content, and it determines whether the audience can physically read the artifact at all. Several of these principles transfer to written communication, particularly around how the medium and format shape the message.

## Key Concepts

### Illegible Diagrams (Antipattern)
The *illegible diagrams* antipattern occurs when a diagram is created for the wrong medium. The most common form: creating a diagram on a portrait-orientation canvas (the default in most diagramming tools) when the audience will consume it on a landscape-orientation screen. The diagram ends up with two-thirds of the screen as whitespace, and the actual content becomes too small to read without zooming and panning.

The fix: **select the canvas size and orientation before creating the diagram**. For most modern use cases, use a 16:9 or 16:10 aspect ratio (the standard for monitors, projectors, and presentation screens). Portrait orientation is only appropriate when the diagram will be embedded in a portrait-format printed document.

Additional legibility considerations:
- Font size: minimum 12pt; ensure text remains readable when projected or on small screens.
- If you must present a portrait diagram on a landscape screen: show an overview first, then zoom into cropped sections, retaining the title and legend in each crop (Figures 6-4 to 6-6 in the book illustrate this technique).
- In presentations, audiences either look or listen — they cannot reliably do both. Make diagrams clear enough that they do not require simultaneous verbal explanation to be understood.

In writing: the equivalent is format mismatch — writing a long-form document when the audience needs a one-pager; sending a dense paragraph when the channel calls for a bullet list; producing a PDF when the reader needs an editable document. Always consider the consumption medium.

> Source: CP pp. 67–73

### Style Communicates (Pattern)
The *style communicates* pattern (also called *metastyle*) states that the visual style of a diagram is itself a form of communication, independent of its content. Style conveys information about the stage of a project (sketch style suggests early exploration; polished solid-line style suggests finality), the domain (playful style for consumer products; formal style for healthcare or banking), and the author's credibility and professionalism.

Style choices are usually made by default (whatever the diagramming tool produces) rather than consciously. The prescription: make style choices deliberately, asking what the style communicates to the audience and whether it serves the goal.

The "Style over Substance" example (p. 74) illustrates this with a striking real-world lesson: a proposal that was rejected when presented in one visual style was approved when redrawn in the decision-maker's preferred style, with identical content. Style is not superficial.

In writing: this is the principle that register, tone, and formatting style communicate independently of content. A casual register in a formal proposal undermines credibility. A rigid formal register in a team Slack channel creates distance. A well-formatted document with consistent headings, clear hierarchy, and professional typography communicates competence before the reader reads a single word.

> Source: CP pp. 73–75

### Misleading Composition (Antipattern)
Visual composition can mislead audiences, intentionally or accidentally. The chapter identifies three main forms:

1. **Manipulated baselines** (Figure 6-8 vs. 6-9): Setting a chart baseline above zero makes differences appear larger than they are, exaggerating distinctions between data points. The fix: always start bar chart baselines at 0 unless there is explicit justification, and make any non-zero baseline obvious. The same data can tell completely different stories depending on composition choices.

2. **Inconsistent scales** (Figure 6-11): Placing charts with different scales side by side implies comparability. Audiences will assume the same scale and draw incorrect conclusions. Fix: use the same scale for comparable charts, or make different scales explicitly obvious.

3. **Misleading element size** (Figures 6-12 to 6-15): In diagrams, making one element larger than others implies it has more resources, more importance, or greater capacity. Keep elements the same size unless size is intentionally communicating something — and if so, make that encoding explicit.

Core principle: *Diagrams are an abstraction of reality. Balance abstraction with accuracy where it matters — "all models are wrong, but some are useful." Aim for the useful.*

In writing: misleading composition manifests as selective evidence, misleading statistics, out-of-context quotations, or framing that implies a causal relationship where only correlation exists. The same principle applies: be accurate, make your framing explicit, and do not let presentation choices create false impressions.

> Source: CP pp. 75–80

### Create a Visual Balance (Pattern)
*Visual balance* is a fundamental expectation that human perception brings to any visual artifact. Balance does not mean perfect symmetry (*bilateral symmetry*), but it does mean that the arrangement of elements creates a stable, satisfying composition. The two forms:

- **Approximate symmetry**: elements are roughly balanced across a central axis, with small variations (Figure 6-17 illustrates a balanced C4 diagram).
- **Asymmetric balance**: elements of different visual weight are positioned so that the canvas feels stable, like a seesaw balanced by objects of different sizes at different distances from the fulcrum.

An unbalanced diagram (Figure 6-16) is technically valid but visually unsatisfying — audiences are drawn more to the balanced version without being able to articulate why.

Balance is achieved by considering position, weight (size/density), and direction of elements. Consistency within and across diagrams also contributes to visual ease: diagrams do not have to be pretty, but consistent styling within a set makes them easier on the eye.

In writing: visual balance applies to page layout, paragraph length variation, and the rhythm of a document. A document with all very long paragraphs feels heavy and dense; all very short ones feel lightweight and choppy. Varied paragraph length, consistent heading hierarchy, and appropriate white space (blank lines, margins) create a balanced reading experience.

> Source: CP pp. 81–84

## Patterns and Antipatterns

| Pattern | What it prescribes | Antipattern | What goes wrong |
|---|---|---|---|
| Appropriate Canvas | Choose 16:9 or 16:10 landscape orientation by default; match canvas to consumption medium | Illegible Diagrams | Portrait diagram on landscape screen wastes space; text too small to read |
| Style Communicates | Make style choices deliberately; align style with domain, audience, and project stage | Default Style | Tool defaults communicate unintended messages about the project's maturity or domain |
| Honest Composition | Baseline at 0; consistent scales; consistent element size unless encoding meaning | Misleading Composition | Audience draws incorrect conclusions from visual encoding that distorts data |
| Visual Balance | Arrange elements for approximate symmetry or asymmetric balance; consistent sizing | Unbalanced Layout | Diagram is valid but unsatisfying; audience trust and engagement are subtly reduced |

## Most Useful For

- Preparing diagrams or documents for presentation (choosing the right format for the medium)
- Reviewing charts and data visualizations for accidental misleading composition
- Creating a set of related diagrams with consistent style
- Any situation where credibility and first impressions matter (proposals, executive reviews)

## Text-Applicability Note

Three of the four patterns have clear writing equivalents:
- **Illegible Diagrams** → format mismatch (writing in the wrong format for the consumption channel)
- **Style Communicates** → register, tone, and document formatting as independent communication signals
- **Misleading Composition** → selective evidence, misleading framing, out-of-context quotation
- **Visual Balance** → paragraph rhythm, white space, heading hierarchy, and typographic consistency

The chapter's closing note is worth quoting for writing assistance: *"Technical writing is a skill in itself, some of it separate from visual communication and some of it overlapping... Part II explores technical written, verbal, and nonverbal communication and the techniques you can apply to all three."*

## Go Deeper

To read the full treatment, open the PDF at pages 67–84.
Key passages: p. 67 (composition defined; illegible diagrams introduced), p. 68 (canvas size selection; 16:9 recommendation), p. 73 (style communicates / metastyle), p. 74 ("Style over Substance" example), p. 75 (misleading composition introduced; baseline manipulation), p. 78 (consistent scales across charts), p. 81 (visual balance defined; seesaw metaphor), p. 84 (Part I summary; bridge to Part II).

## Cross-References

- See also: `knowledge/communication-patterns/part-1-visual/ch02-clarify-the-clutter.md` § Balance Text for the content-level equivalent of composition balance
- See also: `knowledge/communication-patterns/part-1-visual/ch03-accessibility.md` for legibility concerns (font size, contrast) that compound composition problems
- See also: `knowledge/communication-patterns/part-2-multimodal/ch07-written-communication.md` for written-communication patterns that complement this chapter
- See also: `knowledge/PRINCIPLES.md` § Composition for synthesized version
