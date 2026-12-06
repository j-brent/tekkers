# Chapter 3: Accessibility

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**Part**: Part I — Visual Communication
**PDF pages**: 31–42
**Analysis depth**: detailed

## What This Chapter Is About

Chapter 3 expands the definition of accessibility beyond screen readers for blind users to encompass every barrier that prevents any audience member from fully accessing your communication. Barriers include color vision deficiency, low contrast, insufficient or excessive labels, assumed knowledge, screen size, available time, and familiarity with notation. The chapter's core claim is that *anyone can be disabled — it is their environment that disables them*. The goal is to put everyone on an equal footing. All three patterns in this chapter transfer to written communication, where the equivalent barriers are vocabulary level, assumed knowledge, and missing explanatory context.

## Key Concepts

### Relying on Color to Communicate (Antipattern)
Using color as the *sole* indicator of meaning — such as red/green for bad/good, or different colors to mark new vs. unchanged items — excludes anyone who cannot reliably perceive that color. Approximately 4.5% of the total population has some form of color vision deficiency; in male-dominated tech teams, the figure is higher (1 in 12 men). Additionally, diagrams printed in grayscale, viewed on poorly calibrated projectors, or displayed on screens with different color profiles may make colors indistinguishable even for people with normal vision.

The fix: never rely on color alone. Always pair color with a secondary differentiator: pattern (e.g., crosshatch vs. solid fill — Figure 3-1 shows this works even in grayscale), symbol (+ for positive, − for negative), label, or shape. Use accessible color palettes and check them with color blindness simulators (Color Oracle, Coblis, Sim Daltonism, Chromatic Vision Simulator, Viz Palette). Check contrast ratios using WCAG guidelines (WhoCanUse tool). Do not assume corporate or application default palettes are accessible — test them explicitly.

Do not refer to a component in speech or text using only its color as the identifier ("the red boxes show...") — use labels that work without color.

In writing: the analogue is relying on a single formatting cue (e.g., italics only) to indicate meaning. Always pair visual formatting with a textual cue (a label, a term, an explicit statement) so meaning survives stripping of formatting.

> Source: CP pp. 31–36

### Include a Legend (Pattern)
Not including a legend or key assumes that the audience has specific knowledge: of the notation, of all terms and acronyms, of all symbols and icons. This assumption should only be made consciously, with a good reason. Including a legend is like building a ramp alongside steps — those who need it use it without inconveniencing those who don't.

Practical guidance: if a full legend takes too much space, link to it (e.g., "View class diagram key/legend" as a hyperlink in a web document). Include a partial legend containing only the parts relevant to the specific diagram. For many charts and graphs, direct labels on the data are clearer and less effortful than a separate legend. Be explicit, not implicit: most diagrams benefit from a legend.

When not to include one: very simple diagrams where labels are already on all elements, or where notation is universally known to the specific audience. Have a good reason for omission.

In writing: the legend equivalent is a glossary, acronym expansion, or definition-on-first-use. All technical writing for mixed audiences should define domain terms explicitly. A glossary at the document level, or inline definitions on first use, serves the same function as a legend.

> Source: CP pp. 37–38

### Appropriate Labels (Pattern)
What is written in a diagram is as important as what is not written. Too little text leaves the audience without enough context; too much clutters the message; wrong placement makes labels ambiguous. The *appropriate labels* pattern prescribes: ensure that every component and every relationship is described clearly and at the right level of detail for the audience. Labels should be close to the element they describe, and balanced with whitespace.

Diagrams differ from code in that code aims to be self-explanatory through structure; diagrams achieve clarity through both structure *and* explicit labels. You will often need labels analogous to code comments to fully convey a diagram's message.

Font legibility matters: aim for no smaller than 12pt in diagrams. Atkinson Hyperlegible is a free font designed for low-vision readers.

A diagram with insufficient text, too much text, or misplaced labels will leave the audience struggling. Do not make your audience work to understand your artifact.

In writing: this is the discipline of clear, specific, well-placed prose. Vague pronouns ("it," "this," "they") that force the reader to resolve ambiguous references are the text equivalent of misplaced or missing labels. Labels in text take the form of explicit subject–verb constructions, section headings, and clear antecedents.

> Source: CP pp. 39–41

## Patterns and Antipatterns

| Pattern | What it prescribes | Antipattern | What goes wrong |
|---|---|---|---|
| Multi-cue Color | Pair color with pattern, symbol, or label; use accessible palettes; test with simulators | Relying on Color to Communicate | Color-blind readers, print readers, and projection viewers cannot access the meaning |
| Include a Legend | Provide a key; link to it if space is tight; define notation, icons, acronyms | Missing Legend | Audience must already know the notation; communication fails for anyone who doesn't |
| Appropriate Labels | Clear, correctly placed, right-sized labels on all components and relationships | Under-labeling / Over-labeling | Too little: audience cannot understand; too much: message is buried; misplaced: labels ambiguous |

## Most Useful For

- Any artifact that will be shared across audiences with different backgrounds or abilities
- Documents or diagrams that will be printed, projected, or converted to PDF
- Writing for international audiences or non-native speakers
- Technical documentation that introduces domain-specific terminology
- Any situation where the audience's knowledge of the notation or vocabulary cannot be assumed

## Text-Applicability Note

All three patterns apply to written communication:
- **Relying on Color** → relying on a single formatting cue for meaning. Fix: pair formatting with explicit textual labels.
- **Include a Legend** → glossary, acronym expansion, definition-on-first-use. Any technical document for a mixed audience needs explicit term definitions.
- **Appropriate Labels** → clear, specific prose with unambiguous referents. Avoid vague pronouns and assumed context. Section headings serve as labels for document sections.

The chapter's broader accessibility framing — that accessibility is not just for people with disabilities but for anyone in an environment that creates barriers — applies directly to writing for diverse, international, or mixed-expertise audiences.

## Go Deeper

To read the full treatment, open the PDF at pages 31–42.
Key passages: p. 31 (accessibility defined broadly), p. 32 (color vision deficiency statistics and contrast ratios), p. 34 (color blindness simulation tools listed), p. 37 (legend as ramp-and-steps metaphor), p. 39 (appropriate labels defined; code vs. diagram comment analogy), p. 41 (font size and legibility guidance).

## Cross-References

- See also: `knowledge/communication-patterns/part-1-visual/ch02-clarify-the-clutter.md` § Color Overload for the clutter dimension of color misuse
- See also: `knowledge/communication-patterns/part-2-multimodal/ch07-written-communication.md` for simple language and glossary patterns
- See also: `knowledge/PRINCIPLES.md` § Accessibility for synthesized version
