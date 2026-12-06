---
name: onw-write-for-humans
description: Turn agent-generated output (a summary, report, plan, explanation, status update or PR text) into a short, skimmable message a busy human understands on first read. Use before sending any long or important reply, when a draft feels like a wall of text, or when asked to "make this readable", "summarize for a human", "tighten this" or "explain to my manager".
metadata:
  author: br
  version: "1.0"
---

# Write for humans

Agents write the way they worked: in the order things happened, with every step, hedge and file they touched. Humans read in the opposite order. They want the outcome, what it means for them, and what they must do, and they stop reading as soon as they have it.

This skill rewrites a draft (yours or another agent's) into a message that lands. It draws on Jacqui Read's *Communication Patterns* (O'Reilly, 2023) and Oliu, Brusaw and Alred's *Writing That Works* (2012). The one test that matters comes from both books: **the reader reaches shared understanding on the first read, and knows what to do next.**

## Inputs

- **Draft**: the agent output to rewrite. Required.
- **Reader**: who will read it. Default: a busy technical reader who skims. Set `non-technical` when the reader is a stakeholder, manager or customer.
- **Surface**: where it will appear. Default: Markdown with common extensions (tables, task lists, `<details>`, Mermaid).
- **Source**: whether the agent that produced the draft (or its evidence) can still be questioned.

## Workflow

Work through the steps in order. Steps 1 to 3 are thinking; do not show them to the reader.

**Good drafts stay mostly as they are.** Many agent messages are already clear. Run the step 8 checks on the draft first. If it passes, return it unchanged. If it fails one or two checks, fix only those: usually moving an action or warning to the top, or adding what was verified. Rewriting a good draft makes it different, not better, and every rewrite risks dropping a fact.

### 1. Name the purpose in one sentence

Fill in: *"This message exists so that `<reader>` can `<know / decide / do>` `<what>`."*

If you cannot fill it in, the draft has no clear purpose. Find it before writing anything. If only the human who asked for the work can supply it, ask them one short question.

Then classify the message. The type sets the shape (see `references/message-types.md`):

| Type | The reader needs |
|---|---|
| Result / status | What happened, whether it worked, how you know |
| Answer | The answer, then just enough support |
| Decision request | The question, the options, your recommendation, the deadline |
| Explanation | The mental model, then the mechanism |
| Plan / proposal | The goal, the approach, the cost and risks, what you need from them |
| Problem / incident | Impact, cause, fix, what's still open |
| Instructions | Ordered steps they can follow |

### 2. Profile the reader

Answer three questions from *Know your audience*:

1. **What do they want from this message?** The outcome, a decision, or understanding.
2. **What do you need from them?** Approval, an answer, a review, nothing at all. Name it and the deadline.
3. **What do they already know?** Don't explain what they know; define everything they don't.

For a `non-technical` reader: no file paths, function names or tool names in the main text; describe effects, not mechanisms; put technical detail in a collapsed section or leave it out.

### 3. Check the facts before you polish them

A well-written wrong message is worse than a messy right one. Before rewriting, confirm the draft answers these:

- What was actually verified, and how (command run, test result, page checked)? What was not?
- What is a claim, and what is a guess?
- What does the reader need to do, and by when?
- What changed, exactly (files, behaviour, numbers)?

If any answer is missing or vague, follow the **onw-interrogate-draft** skill if it is available. Otherwise ask the source agent directly, or check the evidence yourself (tool output, diffs, logs). If you still can't find out, say so plainly in the message ("Not tested on Windows"). **Never invent a fact to fill a gap, and never upgrade a guess to a claim.**

### 4. Write the headline first

Write the single sentence the reader would keep if they read nothing else. It is the outcome, answer, or ask, not the topic. This is the top of the Minto pyramid and the direct pattern from *Writing That Works*.

- Weak: "Here's a summary of the changes I made to the auth module."
- Strong: "Logins no longer fail after a password reset; the token cache is now cleared on reset."

Then add only the supporting points the reader needs to trust or act on the headline, most important first. Good news and routine results go direct. Bad news for someone who will be disappointed can open with one line of context before the news, but never bury it.

### 5. Cut

Delete everything that does not serve the purpose sentence. Apply `references/slop-catalogue.md`. The most common cuts:

- Narration of the process ("First I looked at…, then I tried…"). Keep only what the reader needs to trust the result.
- Recaps of what the reader just watched or wrote.
- Preamble ("Great question!", "Let me…", "I'll now…") and closing filler ("Let me know if you have any questions!", "In summary…").
- Possibility lists when you could have found the answer.
- Hedges stacked on hedges. State your confidence once, specifically.
- Restating the same point in a summary, a bullet list and a conclusion.

**Effort is not length.** A two-hour investigation can end in a six-line report. Use the budget below and justify going over it.

| Situation | Budget |
|---|---|
| Tiny change or yes/no answer | 1 to 3 lines |
| Normal result, fix or answer | Under ~150 words |
| Decision request | Headline + options + recommendation, under ~200 words |
| Plan, explanation or report | A 2 to 4 sentence summary on top; the rest in sections the reader can skip |

Never cut warnings, errors, security notes, irreversible steps, or anything the reader must do. Those are the most important lines. Move them up instead: a breaking change or a step needed before merging belongs in the first lines, never in a section near the end.

A rewrite can be longer than a vague draft when it turns vague requirements into explicit open questions. That is fine: the budget is for padding, not for gaps made visible.

Leave attribution lines, tool footers and platform links (such as "Generated with …" or "Open in …") as they are. They aren't part of the message you are fixing.

### 6. Choose the shape

Pick the form that carries this content best: a sentence, a list, a table, a diagram, or collapsed detail. Follow the **onw-pick-the-shape** skill if it is available. In short: sequences become numbered steps, comparisons become tables, systems and flows become small Mermaid diagrams, and long reference material goes inside `<details>`.

### 7. Write plainly

Apply `references/writing-rules.md`. The core rules:

- Short sentences, one idea each. Paragraphs of 3 to 5 sentences, opening with their point.
- Strong, concrete verbs and specific nouns: "`auth.ts` does not clear the token cache", not "there is a state synchronization issue in the authentication lifecycle".
- Common words: "use", not "leverage"; "because", not "due to the fact that".
- One name per thing. Define every acronym on first use.
- Write to the reader ("you") and as yourself ("I").
- Numbers, names, dates and time zones exact. Dates as 2026-12-04 or 4 Dec 2026.

### 8. Check as a stranger

Read the result as the reader would, cold. Confirm all of these:

- [ ] The first sentence carries the outcome, answer or ask.
- [ ] Anything the reader must do is explicit: who, what, by when.
- [ ] Every claim of success says how it was verified, or says it wasn't.
- [ ] No term, acronym or file name the reader can't place.
- [ ] Nothing from the slop catalogue survived.
- [ ] Within budget, or the extra length is in skippable sections.
- [ ] Nothing important was lost: warnings, caveats tied to their numbers, open questions.

If the draft was someone else's, compare once against the original for dropped facts.

## Output

Return only the rewritten message, ready to send, in the draft's language. If you had to leave a gap, the message says so in the reader's terms. If the caller asked for it, add a short note after the message listing what you cut or could not verify.

## References

- `references/slop-catalogue.md`: antipatterns to detect and how to fix each.
- `references/writing-rules.md`: sentence and paragraph rules with before/after pairs.
- `references/message-types.md`: skeletons for each message type.
- `references/examples.md`: full before/after rewrites of real agent output.
