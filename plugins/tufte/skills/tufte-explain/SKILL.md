---
name: tufte-explain
description: >
  Answer questions about Tufte's principles, books, or visualization theory.
  All answers are grounded in the knowledge base — no invention. Use when asked
  what Tufte says about a topic, how a principle works, what a concept means,
  or for a quote or reference. Trigger phrases include "what does Tufte say",
  "explain small multiples", "what is data-ink ratio", "according to Tufte",
  "what's the Tufte view on".
metadata:
  author: br
  version: "1.0"
---

# Skill: tufte-explain

Answer questions about what Tufte says on a specific topic. All answers are grounded in the knowledge base — no invention.

## Trigger
`/tufte-explain`

## Steps

1. **Parse the query**: Identify the topic the user is asking about. Extract 2–4 search terms.

2. **Search the knowledge base**: Use Grep to search `../tufte-knowledge/` for the terms. Search in this order:
   - `../tufte-knowledge/principles/` first (most specific)
   - `../tufte-knowledge/books/` second (broader context)
   - `../tufte-knowledge/rubrics/` last (applied context)

   ```
   Grep pattern: [search term] in path: ../tufte-knowledge/
   ```

3. **Read the relevant files**: Once matches are found, read the full principle or book summary file(s).

4. **Construct the answer** using only content from the knowledge base:
   - Definition: what Tufte calls this concept
   - Rule: the actionable principle
   - Examples: positive and negative examples from the files
   - Direct quotes: pull exact quotes from the knowledge files

5. **If the topic is not in the knowledge base**: Say so explicitly. Do not extrapolate or fill in from general knowledge. State: "This specific topic is not covered in the Tufte knowledge base. The closest related principle is [X]."

6. **Cite the source file** for every claim.

## Output Format

```
## What Tufte Says About: [Topic]

### Definition
[From ../tufte-knowledge/principles/[file].md or ../tufte-knowledge/books/[file].md]

### The Rule
[The actionable principle, quoted or closely paraphrased]

### Examples

**Positive (done right)**:
- [Example from knowledge base]

**Violations (what Tufte condemned)**:
- [Example from knowledge base]

### Direct Quotes
> "[Quote]"
> — *[Book title]*, [Chapter or section]

### Sources Consulted
- `../tufte-knowledge/principles/[file].md`
- `../tufte-knowledge/books/[file].md`

### Related Principles
- [principle-name]: [brief connection]
```

## What This Skill Will Not Do
- Extrapolate beyond what is in `../tufte-knowledge/`
- Answer questions about visualization tools, libraries, or technologies that Tufte did not write about
- Offer personal opinions or design preferences not grounded in the knowledge base
- Make claims that the knowledge base does not support

## Knowledge Access

1. Knowledge files (always available): `../tufte-knowledge/` — principles, book summaries, rubrics.
   Use these first — they cover the vast majority of tasks.

2. Source PDFs (if available): Check `$BRENT_RESOURCES/tufte/books/`.
   Only reach for these when the knowledge files don't cover what you need.

3. Web search (fallback): If neither knowledge files nor PDFs are available,
   use web search targeting authoritative sources for Tufte's work.
   Flag web-sourced claims as unverified.

## Determinism Contract
Every claim in the output maps to a specific file in `../tufte-knowledge/`. If you cannot find a supporting passage, you cannot make the claim. The answer "This is not in the knowledge base" is correct and acceptable.
