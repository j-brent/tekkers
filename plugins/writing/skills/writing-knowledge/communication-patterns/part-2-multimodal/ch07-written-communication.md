# Chapter 7: Written Communication

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**Part**: Part II — Multimodal Communication
**PDF pages**: 87–99
**Analysis depth**: detailed

## What This Chapter Is About

Chapter 7 provides the core toolkit for clear, concise, and impactful technical writing. It covers nine named patterns and techniques — Simple Language, Acronym Hell, Structured Writing, Syntax of Technical Writing, Strong Verbs, Short Sentences, Precise Paragraphs, Consistent Vocabulary, and Audience Empathy — each with concrete prescriptions and antipatterns. The chapter applies equally to emails, documentation, diagram labels, ADRs, slide text, and any other written artifact. It is the single most directly applicable chapter in the book for proofreading and rewriting sessions.

---

## Key Concepts

### 1. Simple Language
**What it is**: A writing pattern that instructs you to use plain, everyday vocabulary rather than complex or impressive-sounding words.

**What the pattern prescribes**:
- Use common, regularly-used words over complex or formal alternatives (see Table 7-1, p. 89 for a full substitution list).
- Keep sarcasm and idioms out of technical writing — they cause comprehension problems for neurodivergent readers, nonnative speakers, and anyone using translation software.
- Define any business, technical, or domain-specific vocabulary you must use; include a glossary where possible.
- Adopt Domain-Driven Design (DDD) ubiquitous language: use the business's vocabulary consistently so that naming across the codebase and documentation matches.

**What the antipattern looks like**:
- Using complex vocabulary to sound clever or authoritative — readers think less of you because they didn't understand.
- Assuming everyone knows your domain words. Vocabulary varies by education, age, culture, geography, and role.
- Using idioms ("bite the bullet," "ball park") in international or mixed-audience contexts.
- Not providing a glossary, leaving readers to guess the definition of order details, patron, dispatch, etc.

**Key substitution examples** (Table 7-1, p. 89):

| Complex / less used | Simple / regularly used |
|---|---|
| acquire | buy |
| toward | to |
| adopt | use |
| dispatch | send |
| locate | find |
| patron | customer |
| a majority of | most |
| as a result of | because of / due to |
| is able to | can |
| determine the location of | find |
| for the purpose of | for |
| have a tendency to | tend to |
| on two occasions | twice |
| make decisions about | decide on |
| is of the opinion | thinks / believes |
| in order to | to |

**Neurodiversity note**: Large blocks of ungrouped text and complex sentences are a larger hindrance for people with dyslexia or ADHD than for neurotypical readers. Those with autism often struggle with sarcasm and idioms (p. 87).

**Nonnative speaker note**: Native English speakers have ~15,000–20,000 word families; nonnative speakers need ~4,000 word families to understand 95% of news writing. Your audience may use translation software — simple language without idioms yields better translations (p. 88).

> Source: CP pp. 87–89

---

### 2. Acronym Hell
**What it is**: The antipattern state you enter when your text, diagram, table, or visual contains acronyms that are not defined for the audience.

**What the antipattern looks like**:
- Using acronyms without defining them anywhere in the document, diagram, or presentation.
- Assuming your audience shares your understanding of an acronym — this is an instance of the *curse of knowledge* (p. 90): the more expert you are, the harder it is to remember what it's like not to know something.
- Every industry, domain, and company has its own version of acronyms. The same acronym can have radically different meanings:
  - **DFD**: data flow diagram / deployment flow diagram / Document Freedom Day / disk failure diagnostic / Development Finance Division / decision feedback detection / detailed functional design / design for discard / design for development…
  - **SPA**: single-page application / single point of access / special protocol assessment / serial port adapter / smart process application / sales and purchase agreement…
  - **BLT**: business leadership team / basic language translator / bulk loading tool / business liaison team / bottom line technology / build load test / binary large object / bit-level tracing… and bacon, lettuce, and tomato.

**What the pattern prescribes**:
- Always define acronyms. In text: include the definition first with the acronym in parentheses, or vice versa — and repeat after the first use in each section or chapter.
- When speaking: say the acronym and full version together so people learn both.
- In diagrams or visuals: spell out acronyms in a legend or footnote.
- Include acronyms in a document or slide-deck glossary alongside other vocabulary (your ubiquitous language).
- Make definitions easily accessible wherever they are placed.

> Source: CP pp. 90–91

---

### 3. Structured Writing
**What it is**: A pattern for planning and ordering technical writing using the *Minto pyramid principle* — starting with the key idea or message, breaking it into logical arguments, then supporting data.

**What the pattern prescribes**:
- Use pyramid (tree) structure, not stream-of-consciousness or graph structure. The key message goes at the top; supporting arguments branch below it; supporting data/evidence hangs below each argument.
- State the key message or answer first. Readers may stop after the first paragraph — they should still know the most important thing.
- Each level of the pyramid answers the reader's questions raised by the level above it.
- Applied to email: lead with what you need (the request or conclusion), then explain the context and constraints.
- Applied to documents: lead with key takeaways, then provide detail.
- Applied to slide decks: the structure of the deck mirrors the pyramid traversal.

**What the antipattern looks like**:
- Writing in the order ideas come into your head (Example 7-1, p. 93): burying the actual request or conclusion at the end after all the backstory.
- Presenting background, constraints, and context before the reader knows what the communication is for.

**Concrete before/after** (pp. 93–94):
- Antipattern email: leads with "our supplier can't make the kick-off... I've checked the diary... school pick-ups affect several of us... does Tuesday 10am work?"
- Pattern email: leads with "We need to reschedule the project kick-off meeting. Can you let me know ASAP if Tuesday at 10am works for you?" — then supporting context.

**Newspaper analogy**: The pyramid principle is like a newspaper — the headline tells the whole story; each subsequent paragraph adds detail. You can stop at any point and still know the key points (p. 95 tip box).

> Source: CP pp. 92–94

---

### 4. Syntax of Technical Writing
**What it is**: Technical writing differs from creative writing in purpose, audience, format, style, and structure. The syntax of technical writing governs how writing is structured to be clear and informative.

**Key rule**: Clarity is the most fundamental rule of technical writing (p. 95).

**Distinguishing characteristics**:
- Technical writing targets a specific audience (developers, customers, stakeholders) and aims to inform or instruct.
- Creative writing has no specific audience and aims to entertain.
- Because of these differences, format, style, and structure differ significantly.

**What this section governs**: The subsections Strong Verbs, Short Sentences, Precise Paragraphs, Consistent Vocabulary, and Audience Empathy are all part of the syntax of technical writing.

> Source: CP p. 95

---

### 5. Strong Verbs
**What it is**: A technique for choosing active, precise verbs over weak or inactive ones to make writing more specific, clear, and powerful.

**What the pattern prescribes**:
- Choose strong, precise, active verbs — words that describe actions, states, or occurrences with specificity.
- Avoid weak/inactive verbs: *be*, *was*, *happen*, and constructions like *there is* / *there are* (which can often be deleted entirely).
- Balance strong verbs against audience familiarity: if the audience may not understand a stronger verb, a weaker one is acceptable. You do not need to eliminate *all* weak verbs.

**Transformation examples** (p. 95):
| Weak (antipattern) | Strong (pattern) |
|---|---|
| The error notification *happens* when… | The service **generates** the notification when… |
| There are three things that have *made* us decide to… | Three issues **convinced** us to decide to… |
| *I am* very careful to ensure… | I carefully **ensure**… |
| Once the vector *is entered*, it *is changed*… | Once the service **receives** the vector, it **transforms**… |

**Strong verb examples**: govern, amend, extract, realize, notify, convince, inspect, guide, scan, serve, transform, raise, generate, ensure (p. 95).

**Avoid**: *there is*, *there are* — these can almost always be cut with minor additional changes. "You should know three critical things about cloud computing" is clearer and more persuasive than "There are three critical things you should know about cloud computing" (p. 96 tip box).

> Source: CP pp. 95–96

---

### 6. Short Sentences
**What it is**: A technique prescribing that sentences be kept short to increase reading speed, reduce errors, and strengthen the message.

**What the pattern prescribes**:
- Remove superfluous words to reduce sentence length — and document length.
- Apply the *single responsibility principle* to sentences: each sentence should have only one reason to exist.
- Short sentences deliver a more powerful message and are easier to maintain (fewer bugs/mistakes).

**What the antipattern looks like**:
- Long sentences that pack in multiple clauses, qualifications, and ideas simultaneously.
- Filler phrases that pad length without adding meaning.

**Key principle**: Just as shorter code is easier to maintain and has fewer bugs, shorter documentation is easier to maintain and has fewer errors (p. 96).

> Source: CP p. 96

---

### 7. Precise Paragraphs
**What it is**: A technique for structuring paragraphs so each one covers exactly one topic and serves one overall purpose.

**What the pattern prescribes**:
- The opening sentence is the most important — it grabs attention and either covers the central point or uses a rhetorical question. Readers scan and pick which parts to read based on first sentences.
- Apply the single responsibility principle to paragraphs: each paragraph should exist for one overall reason (compare: a sentence is a method; a paragraph is a class).
- Each paragraph should cover: **what** you are telling the reader, **why** it is important, and **how** the reader can use or verify the knowledge.
- Sweet spot length: **3 to 5 sentences**. Going over 7 sentences creates a wall of text that readers will avoid.
- If you have many short paragraphs, reorganize into coherent 3–5 sentence paragraphs or convert to a list.

**What the antipattern looks like**:
- Paragraphs that run on past 7 sentences, creating walls of text.
- Paragraphs that cover multiple unrelated topics.
- Opening sentences that are generic or weak, failing to capture the point of the paragraph.

> Source: CP p. 96

---

### 8. Consistent Vocabulary
**What it is**: A technique requiring that the same word or term be used consistently throughout a piece of writing whenever the same meaning is intended.

**What the pattern prescribes**:
- Pick one word for one concept and stick to it throughout the document. Do not alternate between synonyms.
- Common interchangeable pairs to resolve and unify: application / program / software; engineer / developer; user / client / customer.
- When you introduce a long name and then a shortened version or acronym, choose one form and use it consistently. Do not cycle between the long and short versions.
- If you use a similar word to refer to something *different*, explicitly call out the difference.

**What the antipattern looks like**:
- Switching between *application*, *program*, and *software* in the same document when they all mean the same thing — this is like changing the name of a variable in the middle of a method. The code will not compile; the reader's understanding will not compile either (p. 97).
- Introducing "User Authentication Service" and then alternating between that, "UAS," and "the auth service."

**Tip**: Always define any acronyms you use (cross-reference: Acronym Hell, p. 90).

> Source: CP p. 97

---

### 9. Audience Empathy
**What it is**: A technique for adapting writing to the specific knowledge state, needs, and goals of your audience before you start writing.

**What the pattern prescribes**:

**Questions about audience knowledge** (p. 97–98):
- *How much does your audience know about what you are writing about?* — Build on existing knowledge; avoid stating basics they already know (it can feel patronizing).
- *Does your audience know something similar?* — Make comparisons to familiar concepts to aid understanding.
- *Does your audience have knowledge they haven't used in a long time?* — Provide an overview with more detailed optional reading.
- *Does your audience have out-of-date knowledge?* — Provide comparisons of new and old; explain advantages and disadvantages of the changes.

**Questions about audience needs** (p. 98):
- *What is your audience trying to accomplish?* — Structure your answer by completing: "After reading, the audience will be able to…"
- *What does your audience need to learn to accomplish their goal?* — The gap between current knowledge and the goal is what you must teach. Structure by completing: "After reading, the audience will have learned…"
- *Does your audience need to do this in a certain order?* — If yes, use a numbered list. If prerequisites exist, sequence accordingly.

**Tips for Technical Documents** (pp. 98–99 sidebar):
- *Begin with the key points*: put takeaways up front; readers may read only the first page or paragraphs.
- *State the scope*: set expectations for what is included.
- *State the nonscope*: explicitly tell readers what is not covered (saves their time).
- *State the intended audience*: helps readers self-select; prevents wrong-audience reads.
- *State required prerequisite knowledge or reading*: link to resources they need to consume first.

**What the antipattern looks like**:
- Writing as though the audience has your own knowledge level and background.
- No scope or audience statement at the top of a document.
- Teaching concepts the audience already knows, boring them or making them feel underestimated.
- Skipping prerequisites, leaving the audience unable to follow.

> Source: CP pp. 97–99

---

## Patterns and Antipatterns Summary Table

| Pattern | What it prescribes | Antipattern | What goes wrong |
|---|---|---|---|
| Simple Language | Use plain, common words; define domain terms; avoid idioms and sarcasm | Complex vocabulary | Readers feel excluded or confused; nonnative speakers and neurodivergent readers struggle more |
| Define Acronyms (avoid Acronym Hell) | Define every acronym on first use; include in glossary/legend | Acronym Hell | Same acronym means different things to different people; message is misunderstood |
| Structured Writing (Pyramid) | Key message first, supporting arguments second, supporting data third | Stream-of-consciousness order | Reader must read everything to find the point; busy readers miss the message entirely |
| Strong Verbs | Use precise active verbs; eliminate weak constructions like "there is/are" | Weak/inactive verbs (be, was, happen, there is) | Writing is vague, imprecise, and less persuasive |
| Short Sentences | One idea per sentence; remove superfluous words | Long run-on sentences | Slower reading speed; harder to maintain; less impact |
| Precise Paragraphs | One topic per paragraph; 3–5 sentences; strong opening sentence | Wall-of-text paragraphs (7+ sentences) | Readers avoid the block; key points are buried |
| Consistent Vocabulary | One word per concept throughout the document | Synonym switching | Reader confusion; feels like different things are being described |
| Audience Empathy | Know your audience's knowledge level, needs, and goals before writing | Writing for yourself | Content is at the wrong level; structured incorrectly; fails to teach what's needed |

---

## Most Useful For

- Proofreading emails, documentation, ADRs, and technical reports for clarity and precision
- Rewriting existing content to improve structure (applying pyramid principle)
- Replacing weak verbs and passive constructions with strong active ones
- Auditing documents for acronyms that need definitions
- Checking paragraph length and opening sentence quality
- Ensuring vocabulary is consistent across a document
- Planning a new document's structure and audience framing

---

## Go Deeper

To read the full treatment, open the PDF at pages 87–99.

Key passages:
- p. 87 (Simple Language intro, neurodiversity note)
- p. 88 (nonnative speaker vocabulary statistics; translation software tip)
- p. 89 (Table 7-1: full substitution vocabulary list; glossary recommendation)
- p. 90 (Acronym Hell definition; Curse of Knowledge sidebar)
- p. 91 (Many Possible Meanings sidebar: DFD, SPA, BLT examples; how to define acronyms in text, speech, and diagrams)
- p. 92 (Structured Writing / Minto pyramid principle intro)
- pp. 93–94 (Email and program introduction before/after examples)
- p. 95 (Syntax of Technical Writing; Strong Verbs with transformation examples; strong verb list)
- p. 96 (Short Sentences; Precise Paragraphs with 3–5 sentence rule)
- p. 97 (Consistent Vocabulary; Audience Empathy knowledge questions)
- pp. 98–99 (Audience Empathy needs questions; Tips for Technical Documents sidebar)

---

## Cross-References

- See also: `ch09-rhetoric-triangle.md` — Logos section (logical argumentation reinforces structured writing); Pathos section (vivid language, strong action words align with Strong Verbs)
- See also: `ch08-verbal-nonverbal.md` — Influence and Persuasion section (bold language, strong verbs, headline statements apply to written persuasion too)
- See also: `INDEX.md` for Part II overview
