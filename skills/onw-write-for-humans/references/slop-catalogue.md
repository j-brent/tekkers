# Slop catalogue

These are the patterns that make agent output tiring to read. Each one has a way to spot it and a fix. Scan the draft for every pattern, then fix all of them in one rewrite.

They come from three places: WikiProject AI Cleanup's *Signs of AI writing* (Wikipedia), practitioners' complaints about coding agents, and the antipatterns in *Communication Patterns* and *Writing That Works*.

A pattern is a signal, not proof. A list of three can be fine. Fix the pattern only when it hurts the reader.

## A. Structure and length

| Pattern | Spot it | Fix |
|---|---|---|
| **Buried lead** | The outcome or ask appears after the third sentence, or only at the end. | Move it to sentence one (see SKILL.md step 4). |
| **Chronological narration** | "First I…, then I…, next I…, finally I…". | Report the result; keep at most one line of how, as evidence. |
| **Recap of the obvious** | It re-describes a diff, file or conversation the reader just saw. | Delete it. Point to the diff if needed. |
| **Status inventory** | Four headers (Summary / Changes / Testing / Next steps) for a two-line change. | Use prose for small results. Headers only when the reader will scan sections. |
| **Triple summary** | It has an intro summary, a body, then "In summary…" and "Key takeaways". | Keep the top summary; delete the rest. |
| **Effort-shaped length** | Long because the work was long, not because the reader needs it. | Apply the length budget in SKILL.md. |
| **Mixed levels of abstraction** | Strategy and line-level detail in the same paragraph or list. | One level per section. Big picture first; detail below or in `<details>`. |
| **Wall of text** | Paragraphs over ~7 sentences, or a screen with no visual break. | Split into 3–5 sentence paragraphs, a list, or a table. |
| **Next-step menu** | "Would you like me to: 1. … 2. … 3. …" after every reply. | Offer one follow-up at most, in one sentence, only if it's likely wanted. |

## B. Evidence and honesty

| Pattern | Spot it | Fix |
|---|---|---|
| **Unverified success** | "Everything should work now." "This fixes the issue." | Say what was run and what happened: "`pnpm test --filter auth`: 42 passed. Not tested in the browser." |
| **Possibility dump** | "Possible causes: 1. cookies 2. CORS 3. caching…" when tools could have narrowed it down. | Find out, then state the cause. If you truly can't, rank by likelihood and say what would tell them apart. |
| **Vague abstract cause** | "A state synchronization issue in the authentication lifecycle." | Name the file, function, value or line: "`src/api/auth.ts` doesn't clear the token cache on reset." |
| **Hedge stacking** | "It might potentially be possible that this could…" | State confidence once and specifically: "I'm fairly sure, but haven't reproduced it." |
| **Invented precision** | Numbers, dates or names not found in the evidence. | Remove them, or check them. |
| **Vague attribution** | "Experts say…", "Several sources suggest…", "It is widely known…" | Name and link the source, or cut the claim. |
| **Overclaiming significance** | "This marks a pivotal moment", "a testament to", "plays a crucial role". | State the concrete effect, or delete. |

## C. Tone

| Pattern | Spot it | Fix |
|---|---|---|
| **Preamble** | "Great question!", "Let me take a look", "I'd be happy to help", "Certainly!" | Start with the answer. |
| **Sycophancy** | "You're absolutely right!", praise for the question or the code. | Delete it. Agree with the substance only when it adds information. |
| **Closing filler** | "Let me know if you have any questions!", "Hope this helps!", "Happy coding!" | Delete it. |
| **Promotional puffery** | "robust", "seamless", "powerful", "comprehensive", "cutting-edge", "elegant solution". | Describe what it does, measurably, or delete. |
| **False reassurance** | "Don't worry", "No problem at all", "Rest assured". | Give the facts that would actually reassure. |
| **Apology loops** | Repeated "I apologize for the confusion". | One plain acknowledgment, then the correction. |

## D. Words and sentences

| Pattern | Spot it | Fix |
|---|---|---|
| **AI vocabulary** | delve, tapestry, landscape, realm, leverage, utilize, robust, seamless, crucial, pivotal, foster, navigate (non-literally), intricate, multifaceted, holistic, ensure (overused), streamline, empower, unlock, elevate | Use the plain word: look at, use, important, help, complex, check. |
| **Copula avoidance** | "serves as", "stands as", "functions as", "features", "boasts" | Use "is" and "has". |
| **Negative parallelism** | "It's not just X, it's Y." "Not X, but Y." | State Y directly. |
| **Rule of three** | Lists of exactly three adjectives or items, by reflex. | Use the real number of items. Often one is enough. |
| **Elegant variation** | One thing called "the service", "the component", "the module", "the system". | Pick one name and keep it, like a variable. |
| **Dangling "-ing" significance** | Sentence ends "…, highlighting the importance of X" or "…, ensuring Y". | Cut the clause, or make it its own sentence with evidence. |
| **Jargon stacks and invented terms** | "durable canonical component-artifact substrate", "stale-state persistence anomaly". | Say what happened in ordinary words: "The cache wasn't cleared." Keep standard terms such as "race condition". |
| **Acronym hell** | Undefined acronyms (ADR, SLO, DFD) or internal codenames. | Spell out on first use, or replace with the plain term. |
| **Weak verbs and "there is/are"** | "There are three issues that…", "The error happens when…" | "Three issues…", "The service throws the error when…" |
| **Passive evasion** | "Mistakes were made", "It was decided". | Name who did it, including "I". |

## E. Formatting

| Pattern | Spot it | Fix |
|---|---|---|
| **Bold everywhere** | Several bold phrases per paragraph. | Bold only what a skimmer must not miss. At most one per paragraph, or none. |
| **Inline-header bullets** | Every bullet starts with "**Label:** text". | Use plain bullets, a table if items share fields, or prose. |
| **Title Case Headings** | "Key Findings And Next Steps". | Sentence case, and make the heading state the point: "The cache causes the failures". |
| **Over-nested lists** | Bullets three levels deep. | Flatten, split into sections, or use a table. |
| **Emoji decoration** | ✅ 🚀 ✨ on headings and bullets. | Remove. A ✅/❌ column in a pass/fail table is fine. |
| **Em-dash habit** | Several em dashes per paragraph for asides. | Use commas, colons, parentheses, or a new sentence. |
| **Tiny tables** | A 2×2 table that reads better as one sentence. | Write the sentence. |
| **Headings on short text** | Headings over 1–2 lines of content each. | Remove them; use paragraphs. |
| **Horizontal-rule confetti** | `---` between every section. | Remove; headings already separate sections. |
| **Code-fence everything** | Ordinary words in `backticks`, or prose in code blocks. | Backticks only for code, paths, commands and literal values. |

## F. Diagrams (from *Communication Patterns*, Part I)

| Pattern | Spot it | Fix |
|---|---|---|
| **Diagram as decoration** | A diagram that repeats a two-item list. | Delete it. |
| **Spiderweb** | More than ~9 nodes, or crossing edges. | Split by level or concern; one diagram, one message. |
| **Mixed structure and behaviour** | Boxes for components and numbered steps in one chart. | Two diagrams, or pick the one the reader needs. |
| **Unlabelled edges** | Arrows with no verb. | Label every edge with what flows or what happens. |
| **Colour-only meaning** | Red/green nodes with no text cue. | Add text, symbols or line styles, plus a legend. |
