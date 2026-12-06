# Principles of Good Writing

Cross-cutting principles synthesized from both books in the knowledge store. Each principle is supported by at least one source with page references. Follow links to chapter files for deeper treatment.

**Sources:**
- **CP** = *Communication Patterns*, Jacqui Read (O'Reilly, 2023)
- **WTW** = *Writing That Works*, Oliu/Brusaw/Alred (Bedford/St. Martin's, 2012, 11th ed.)

For the full topic index, see `knowledge/INDEX.md`.

---

## 1. Know Your Audience First

Audience analysis is the non-negotiable first act of any writing task. Before choosing a structure, a tone, a vocabulary level, or a medium, you must know who will read what you write and what they need from it. Writing that skips this step fails reliably: it pitches at the wrong level, uses the wrong vocabulary, and structures information in ways the reader cannot use.

CP distills this into four concrete questions to ask before producing any artifact [CP pp. 3–6]: What does the audience want from you? What do you want from them? What is their technical understanding? What level of detail do they need? WTW extends it into five dimensions of audience analysis [WTW pp. 6–9]: the reader's role (superior, peer, subordinate, external), knowledge level (expert, informed, or uninformed), emotional attitude (favorable, neutral, or hostile), physical and time context (skim vs. deep read), and the presence of multiple audiences with conflicting needs.

In application: complete the purpose formula before writing anything — "My primary purpose is to ___ so that my audience ___" [WTW p. 5]. For technical documents, state the intended audience, scope, and prerequisite knowledge at the top [CP pp. 98–99]. When multiple audiences exist, segment the document — executive summary for decision-makers, technical body for implementers — rather than writing vaguely to serve everyone and satisfying no one [WTW p. 9].

Exception: for very short, low-stakes, routine internal communication between known colleagues, full audience analysis can be abbreviated. The cognitive investment should scale with the stakes of the document.

---

## 2. Purpose Drives Structure

Know why you are writing before deciding how to organize. Purpose is not the same as topic. The topic is what the document covers; the purpose is what the document must accomplish — inform, persuade, instruct, or request — and what the reader must be able to do as a result [WTW pp. 5–6]. Structural choices that feel arbitrary become obvious once purpose is clear.

WTW provides the purpose formula as an organizing anchor: "My primary purpose is to ___ so that my audience ___" [WTW p. 5]. CP frames the same idea through structured writing: lead with the key message, then supporting arguments, then supporting data — the Minto pyramid principle [CP pp. 92–94]. Both sources agree that the writer's purpose should be visible to the reader immediately, not buried at the end.

In application: before drafting, write your purpose statement in one sentence. If you cannot complete the formula, stop — you do not yet know why you are writing. Then let the purpose select the organizing pattern. Persuasive purposes call for evidence-first or assertion-with-evidence structures; instructional purposes call for sequential structures; informational purposes for decreasing-importance structures [WTW pp. 40–63]. The Minto pyramid is the most broadly applicable default: key message first, detail second, supporting data third [CP p. 92].

Exception: when the audience is known to be hostile or skeptical, an increasing-importance (evidence-first) structure may be more effective than leading with the conclusion, because a hostile reader who encounters a conclusion they dislike may stop reading before the evidence that supports it [WTW pp. 51–55].

---

## 3. Clarity Is a Design Decision

Clarity is not merely a word-choice question. It is a structural, organizational, and visual decision made at every level of a document. A document can use simple words and still be unclear because it mixes levels of abstraction [CP pp. 7–10], buries the key message [CP pp. 92–94], or lacks visual separation between sections [WTW p. 121].

CP's sharpest statement is its most fundamental rule of technical writing: clarity is not optional [CP p. 95]. WTW defines plain language as writing that is "logically organized and understandable on the first reading" — a definition that treats organization as prior to word choice [WTW p. 116]. Both books treat structure as a clarity instrument: a well-organized document reduces the cognitive work required to extract its meaning, even before a single word is changed.

In application: apply clarity at three levels. At the document level, lead with key takeaways, state scope and non-scope, and use heading hierarchy to make structure visible [CP pp. 98–99; WTW pp. 100–101]. At the paragraph level, open every paragraph with its central point; keep paragraphs to 3–5 sentences [CP p. 96; WTW pp. 101–103]. At the sentence level, prefer active voice, strong verbs, and short sentences [CP p. 95; WTW pp. 105–106]. Visual formatting — white space, consistent typeface, page numbers, margins — signals care and enables navigation [WTW p. 121].

Exception: narrative writing and persuasive writing sometimes benefit from deliberate delay of the key point. Clarity of purpose still applies; clarity of immediate presentation may yield to rhetorical strategy.

---

## 4. The Paragraph as Unit of Thought

A paragraph is not a container for words — it is a container for one idea. Every sentence in a paragraph must contribute to developing that single central idea. Paragraphs that contain sentences developing different ideas are incoherent; readers experience this as a jarring shift in meaning, even when they cannot name what went wrong.

WTW identifies paragraph unity as the foundation of coherent writing [WTW pp. 101–103]: place a topic sentence at the beginning of every paragraph in workplace writing, then develop only that idea in the sentences that follow. CP maps this to the single responsibility principle: a paragraph should have one reason to exist, just as a class in code should [CP p. 96]. Both sources identify length as a practical constraint — WTW prescribes that paragraphs must be long enough to develop the central idea but short enough not to intimidate; CP prescribes 3 to 5 sentences as the target, with 7 sentences as the maximum before the paragraph becomes a wall of text readers will skip [CP p. 96].

In application: write the topic sentence first, then ask whether every subsequent sentence develops it. If a sentence belongs to a different idea, move it to a new paragraph or cut it. Check opening sentences: a weak or generic opening causes readers to skip the paragraph entirely [CP p. 96]. Transitions between paragraphs — summary sentences, repeated key terms, transitional expressions — should tell readers where they have been and where they are going [WTW pp. 103–104].

Exception: short paragraphs are sometimes acceptable for emphasis (a single-sentence paragraph after a long argument), narrative pacing, or visual contrast. The principle is coherence, not mechanical sentence-counting.

---

## 5. Active Voice and Strong Verbs

Active voice is the default. In active-voice sentences, the grammatical subject performs the action: the reader moves from actor to action to object without detour. Passive voice reverses this, forcing the reader to travel through the object first and locate the actor at the end — or to discover there is no named actor at all. This matters because passive voice obscures agency, inflates sentence length, and reduces precision.

WTW treats this as a revision imperative: "Use active voice. It is more direct, more concise, and easier for readers to understand" [WTW pp. 105–106]. CP reinforces it through the Strong Verbs pattern: choose precise, active verbs over weak constructions like *be*, *was*, *happen*, and *there is/are* [CP pp. 95–96]. The CP substitution table is specific: "The error notification *happens* when" becomes "The service **generates** the notification when"; "There are three things that have *made* us decide" becomes "Three issues **convinced** us to decide" [CP p. 95].

In application: revise by hunting for *is*, *was*, *were*, *there is*, and *there are* — each is a candidate for replacement. Ask: who or what is doing the action? Make that the subject. Note that WTW identifies a specific ethical obligation: do not use passive voice to evade accountability. "Mistakes were made" hides who made them; name the actor [WTW p. 106].

Exception: passive voice is appropriate when the receiver of the action is more important than the performer, in scientific writing where the data matter more than the researcher, or when the actor is genuinely unknown or irrelevant [WTW pp. 105–106]. Balance strong verbs against audience familiarity — if a stronger verb would be unfamiliar to the audience, a weaker but understood verb is acceptable [CP p. 95].

---

## 6. Conciseness Without Loss

Cutting words is not a cosmetic exercise. Wordiness creates a barrier between writer and reader: it buries the key information, slows reading speed, and signals poor judgment about what the reader needs. The goal is to remove every word that contributes no meaning — not to reach a word count, but to respect the reader's time.

WTW identifies two main forms of wordiness to eliminate [WTW pp. 113–114]: redundancy (modifiers that repeat what the noun already contains — "completely finished," "basic essentials," "final outcome") and padded phrases (constructions that use several words to say what one word would say — "due to the fact that" instead of "because," "in order to" instead of "to"). CP frames the same principle through the Short Sentences pattern: apply the single responsibility principle to sentences — each sentence should have only one reason to exist, and shorter documentation has fewer errors and is easier to maintain, just as shorter code is [CP p. 96].

In application: scan for phrases containing *case, fact, field, factor, manner, nature* — these are almost always reducible [WTW p. 113]. Eliminate *in order to*, *due to the fact that*, *on two occasions* (→ *twice*), *is able to* (→ *can*) [CP p. 89]. Cut *there is* and *there are* constructions by restructuring the sentence around an active verb [CP p. 96].

Exception: some longer phrasing adds emphasis or clarifies meaning that a shorter version would lose. The test is not length but necessity: evaluate each expression individually. Cutting too aggressively can strip context that the reader genuinely needs.

---

## 7. Audience Empathy

Writing from the reader's perspective means consistently asking what the reader knows, what they need to learn, and what they are trying to accomplish — and then structuring the document around those answers rather than around the writer's own knowledge or organizational logic.

CP formalizes this as the Audience Empathy pattern with two question sets [CP pp. 97–99]. The knowledge questions: How much does the audience already know? Do they know something similar? Do they have out-of-date knowledge? The needs questions: What is the audience trying to accomplish? What do they need to learn to accomplish it? Does the order of steps matter? WTW captures the same principle through the five-dimension audience analysis: the reader's role, knowledge level, attitude, context, and the multiplicity of audiences all shape what to say and how [WTW pp. 6–9]. Misidentifying knowledge level is identified explicitly as the most common writing error in workplace documents [WTW p. 7].

In application: write the learning objective before drafting: "After reading, the audience will be able to..." and "After reading, the audience will have learned..." [CP p. 98]. This forces the document's content to be organized around the reader's gap rather than the writer's expertise. For technical documents, state scope and non-scope explicitly; a reader who knows what the document does *not* cover saves the time they would have spent looking for it [CP p. 98].

Exception: audience empathy should not translate into condescension. Writing too simply for an expert audience wastes their time and may undermine credibility. The goal is calibration — not simplification for its own sake.

---

## 8. Organizing for the Reader's Journey

The organizing pattern is not a stylistic choice — it is a functional one. Different audiences in different situations have different needs for how information is sequenced, and different purposes call for different structures. Choosing the wrong pattern produces writing that is difficult to follow regardless of how well the individual sentences are written.

WTW names nine organizing patterns and specifies the conditions that call for each [WTW pp. 40–63]: sequential (instructions, where order of execution matters), chronological (documenting what happened), spatial (physical arrangements), division/classification (breaking wholes into parts or grouping items into categories), decreasing importance (busy decision-maker audiences who may not finish), increasing importance (skeptical audiences who need evidence before the conclusion), general-to-specific (the default workplace pattern — state the conclusion, then support it), specific-to-general (data-first documents where the conclusion must be earned), and comparison (evaluating alternatives). CP maps the same idea through the Minto pyramid and the narrative principle: big picture first, then detail; context before content [CP pp. 92–94; CP pp. 43–46].

In application: choose the pattern before drafting, not after. The pattern is determined by audience and purpose, not by subject matter. The same content (a product description) organized for a sales brochure (persuasive, general-to-specific) differs entirely from the same product organized for a maintenance manual (instructional, sequential) [WTW pp. 37–40]. For most workplace writing, general-to-specific (key message first) is the correct default [WTW p. 53; CP p. 92].

Exception: increasing-importance (evidence-first) and specific-to-general structures are strategically appropriate when the audience is hostile or skeptical. The risk — that a busy reader stops before reaching the conclusion — must be weighed against the persuasive benefit of building the case first [WTW pp. 51–55].

---

## 9. Tone and Register

Tone is the relationship the writing enacts between writer and reader. It is set by word choice, sentence structure, formality level, use of first versus third person, and the degree of directness. Getting tone wrong — too formal, too casual, too aggressive, too hedged — undermines the communication before the content has a chance to work.

WTW addresses tone through the "you" attitude: write from the reader's perspective rather than the writer's interests, and frame messages to emphasize what is relevant to the reader rather than what is convenient for the writer [WTW Ch. 3]. It also distinguishes point of view: first person (*I, we*) is appropriate for informal emails and personal correspondence; impersonal third person is appropriate for formal reports where the subject should take precedence over the writer's personal presence [WTW pp. 110–111]. CP approaches tone through Audience Empathy [CP pp. 97–99]: the reader's role and knowledge level determine how formal the vocabulary should be, how much technical terminology is appropriate, and whether explanations are needed or patronizing.

In application: match formality to the relationship and the stakes. A first-time message to a senior external client is not an email to a colleague. A formal report to a regulatory body is not an internal memo. Avoid the two failure modes: excessive formality that creates distance where trust is needed, and excessive casualness that signals insufficient seriousness. Avoid referring to yourself as "one" or "the writer" instead of "I" — this is a tone artifact, not a formality requirement [WTW pp. 110–111].

Exception: organizational culture and individual reader preferences vary widely. When in doubt about register, err toward slightly more formal than you judge necessary; it is easier to relax from formal than to recover from casual.

---

## 10. The Rhetoric Triangle

Persuasive communication requires three elements to work together: ethos (credibility), pathos (emotional connection), and logos (logic). A communication that is logically sound but delivers it from an unknown or untrusted source (ethos failure) will not persuade. One that is emotionally compelling but lacks supporting evidence (logos failure) will not survive scrutiny. One that is credible and logical but fails to engage the reader emotionally (pathos failure) will be correct and forgettable.

CP applies Aristotle's rhetoric triangle directly to technical communication [CP pp. 115–131]: ethos is built through stated credentials, cited sources, transparency about bias, and demonstrated mastery of terminology; pathos is built through storytelling, vivid language, metaphor, and authenticity; logos is built through cited data, logical structure, transition words that make connections explicit, and preemptive engagement with counterarguments. WTW reinforces the logic dimension through its treatment of evidence, scope, and argumentation in persuasive documents [WTW Ch. 1, pp. 14–15], and the credibility dimension through its emphasis on accuracy: a single factual error causes readers to question everything else in the document [WTW pp. 119–120].

In application: before submitting a persuasive document, check all three legs. Ethos: are your credentials or qualifications visible where they are needed? Have you cited trustworthy sources? Have you disclosed any conflict of interest? Pathos: have you used at least one concrete story or vivid example? Logos: is the argument structured so the reader can follow the reasoning? Have you preemptively addressed the strongest counterargument [CP pp. 129–131]?

Exception: the balance between ethos, pathos, and logos should vary with the audience and context. Technical audiences in decision-making roles typically weight logos most heavily. General audiences and high-stakes relationship communications typically weight pathos. Both require sufficient ethos as a baseline.

---

## 11. Plain Language

Plain language means using the simplest word that accurately expresses the intended meaning. It is not "dumbing down" — it is removing the noise between the writer's idea and the reader's understanding. Complex vocabulary, jargon, and affectation do not signal expertise; they signal poor judgment about what the reader needs.

CP's Simple Language pattern is direct: use common, regularly used words over complex or formal alternatives [CP pp. 87–89]. Table 7-1 gives a substitution list: *acquire* → *buy*; *patron* → *customer*; *a majority of* → *most*; *in order to* → *to*. WTW identifies four causes of affectation — the desire to impress, insecurity, imitation of bad models, and overuse of field jargon by the newly trained — and prescribes the same cure: choose simple words that say exactly what you mean [WTW pp. 117–118]. Both sources note that plain language is also an accessibility issue: complex vocabulary is harder for neurodivergent readers, nonnative speakers, and anyone relying on translation software [CP pp. 87–88].

In application: after drafting, scan for formal or obscure words and ask whether a simpler word would communicate the same meaning. Avoid idioms in any document with a broad, international, or mixed audience. Define any domain-specific or technical term that the audience may not share — include a glossary where possible [CP p. 89]. Use active voice and second-person (*you*) phrasing to write directly to the reader [WTW p. 116].

Exception: within a specialist audience that shares the vocabulary, technical terms are not jargon — they are precise shorthand that saves time and reduces ambiguity. The rule applies to the gap between what the writer knows and what the audience knows, not to technical vocabulary within its proper domain.

---

## 12. Consistent Vocabulary

Use one word for one concept throughout a document. Do not substitute synonyms for variety. In creative writing, varying word choice prevents repetition and sustains interest. In technical and workplace writing, it creates confusion — the reader does not know whether a new term refers to the same thing or something different.

CP makes this explicit: switching between *application*, *program*, and *software* in the same document when all three mean the same thing is like changing the name of a variable in the middle of a method — the reader's understanding will not compile [CP p. 97]. Common pairs to resolve: *application / program / software*; *engineer / developer*; *user / client / customer*. WTW states the same rule in its plain language checklist: "Use the same words consistently for the same things; never vary terms for stylistic variety" [WTW p. 116].

In application: before drafting, establish a vocabulary for the document — pick one term for each concept and list the choices if the document is long. When you introduce a long name and an abbreviation, choose one and use it consistently; do not cycle between them [CP p. 97]. If you must use a similar word to refer to something *different*, explicitly signal the distinction to prevent misreading. Define acronyms at first use — the same acronym can have radically different meanings across industries and contexts [CP pp. 90–91].

Exception: this principle applies primarily to technical and workplace writing where precision matters. In general-audience or narrative writing, some variation may be acceptable where exact identity of terms is not at stake. The rule is strongest when the text is being used to build shared understanding of a domain.

---

## 13. Structured Writing

Predictable document structure reduces the cognitive work required to read. When readers know where to find the key message, where to find the evidence, and where to find the supporting detail, they can navigate efficiently. When structure is unpredictable, readers must read everything in order just to locate the information they need.

CP's Structured Writing pattern applies the Minto pyramid principle: key message at the top, supporting arguments below, supporting data at the bottom [CP pp. 92–94]. The newspaper analogy: the headline tells the whole story; each subsequent paragraph adds detail; the reader can stop at any point and still know the key point [CP p. 95]. WTW provides the organizing patterns that give documents their predictable internal structure, plus the reverse-outline technique for checking whether a completed draft actually has the structure it was intended to have [WTW pp. 40–63; WTW p. 100].

In application: apply structure at every scale. For documents: lead with key takeaways, then context, then evidence, then appendices. For emails: state what you need in the first sentence, then explain the context [CP pp. 93–94]. For paragraphs: topic sentence first [WTW pp. 101–103]. Use headings to make the structure visible and to let readers navigate directly to what they need. After drafting, write a reverse outline to verify that the structure in the draft matches the structure intended [WTW p. 100].

Exception: strict top-down structure can work against persuasion with hostile audiences, where the conclusion stated first may cause readers to disengage before reading the evidence. In those cases, structured writing's principle — that readers should always be oriented — remains valid, but the conclusion may be held until the evidence is presented.

---

## 14. Revision as Separate Act

Revising is not editing while you write. Drafting and revising are different cognitive modes that interfere with each other when combined. Drafting requires generative fluency — getting ideas out without evaluating them. Revision requires critical distance — evaluating ideas as a stranger would, with no attachment to what was originally written.

WTW makes this the opening principle of Chapter 4 [WTW pp. 98–100]: Lincoln revised the Gettysburg Address many times over several weeks; natural-sounding writing requires the most effort to produce because it requires revising out the awkwardness that characterizes all first drafts. The prescribed strategies: allow a cooling period before revising; pretend a stranger wrote the draft; revise in multiple passes from largest scale to smallest — content and organization first, then coherence and emphasis, then language, then mechanics last. Read the draft aloud — the ear catches what the eye skips.

In application: do not revise a draft the same day it was written if at all possible. On the first revision pass, use a reverse outline to evaluate structure before touching sentences [WTW p. 100]. On subsequent passes, work through the revision categories systematically: paragraph unity, transitions, voice, subordination, parallel structure, conciseness, plain language [WTW pp. 101–119]. Do not edit sentences before the structure is confirmed — fixing a sentence in a section that will be cut or moved is wasted effort.

Exception: for short, routine, low-stakes writing, a single integrated review may be sufficient. The principle scales to the length and stakes of the document. A tweet does not need a cooling period; a formal proposal to an external client benefits from days between draft and revision.

---

## 15. Proofreading as Final Layer

Proofreading is distinct from revision. Revision addresses structure, argument, and language at the strategic level. Proofreading addresses correctness at the mechanical level: grammar, punctuation, spelling, formatting consistency, and factual accuracy in data, names, and figures. Doing revision and proofreading simultaneously means doing neither well.

WTW prescribes a three-stage proofreading sequence [WTW pp. 119–120]: first-stage review checks format and typographical consistency (headings, spacing, fonts); second-stage review checks grammar, punctuation, abbreviations, capitalization, spelling of names and places, web addresses, figures, and cut-and-paste errors from edited passages; final-stage review checks that the document still accomplishes its stated goals, examines appearance, and — for high-stakes documents — includes a review by a colleague. The accuracy imperative: one misplaced decimal point can produce a staggering financial error; one incorrect instruction can cause injury; and factual errors damage credibility throughout the document [WTW p. 119]. The Part 4 revision guide provides lookup references for all grammar, punctuation, and sentence-level rules: pronoun case, subject-verb agreement, modifier placement, comma rules, semicolons, colons, apostrophes, and more [WTW pp. 621–655].

In application: do not rely uncritically on spell checkers or grammar checkers. Spell checkers miss correctly spelled wrong words (*coarse* instead of *course*); grammar checkers cannot understand sentence meaning and regularly flag correct constructions as errors [WTW p. 120]. Print the document and read it slowly on paper — formatting errors and typographical inconsistencies are easier to catch in print than on screen [WTW p. 121]. For names, figures, and URLs, verify each one against the source rather than relying on memory.

Exception: spell-check and grammar-check tools are useful as a first pass and should not be skipped, only not trusted exclusively. Their false-negative rate (errors they miss) and false-positive rate (correct constructions they flag) both require human judgment to resolve.
