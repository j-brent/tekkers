# Message types

Skeletons for the message types in SKILL.md step 1. Each has a fixed order, and each line is optional except the first. Leave a slot out when it has nothing useful to say. Never write "N/A" sections.

Headings in angle brackets show the slot; don't print them as headings in short messages.

## Result / status (work done)

The "human report layer": result, cause, change, verification, next action.

```
<Result: one sentence: what now works or what happened.>
<Cause, if a problem was fixed: the concrete root cause.>
<Change: what changed, at the reader's level (files for devs, behaviour for others).>
<Verification: what you ran or checked, and the result. Also what you did NOT check.>
<Next: only if the reader must act, or a decision is pending.>
```

Example:

> Password-reset logins work again. `src/api/auth.ts` kept the old token in its cache after a reset; it now clears the cache in `resetPassword()`. Verified with `pnpm test --filter auth` (42 passed) and a manual reset in Chrome. Not checked in Safari.

For progress on longer work: done, in progress, blocked (and on whom), next milestone with a date.

## Answer

```
<The answer, in the first sentence: yes / no / the value / the recommendation.>
<The one or two facts that justify it, with sources.>
<Conditions or exceptions that change the answer.>
<Where to read more (link), if useful.>
```

Avoid restating the question; open with the answer itself.

## Decision request

```
<The ask: "Should we X or Y? I need a decision by <date, time, zone>.">
<Recommendation and the main reason.>
<Options: 2–3 at most, each with its main benefit and its main cost.> → often a table
<What happens if no decision arrives by the deadline.>
<Background, if needed: collapsed or linked.>
```

Three options at most (*Communication Patterns*, ch. 12: more choices slow decisions and lower satisfaction). Score them against named criteria when the choice is close.

## Explanation (how something works or why it happened)

```
<The idea in one or two sentences, in the reader's terms.>
<A picture or analogy if the mechanism has parts or a flow.> → Mermaid
<The mechanism, step by step, big picture first.>
<What this means for the reader / what to do with it.>
```

Start at the highest level the reader needs; go down one level at a time (*the big picture comes first*). Use one analogy, and check it doesn't mislead.

## Plan / proposal

```
<Goal and the outcome the reader cares about.>
<Approach in 3–5 steps or phases, with dates if known.>
<Cost, effort and risks, with the biggest risk named.>
<What you need from the reader, and by when.>
<Alternatives considered and why not, briefly.>
```

Persuasion (*Writing That Works*, ch. 13): show you understand their problem, state benefits in their terms, support claims with evidence, and acknowledge objections before they raise them.

## Problem / incident report

```
<Impact: who or what is affected, since when, how badly.>
<Status: resolved / mitigated / ongoing.>
<Cause: confirmed or suspected (say which).>
<Fix or mitigation, and what remains.>
<Timeline, if it helps: times with zone.> → table or Mermaid timeline
<Prevention: what will stop a repeat.>
```

Be exact, objective and blameless (*Writing That Works*, ch. 10). Separate facts from interpretation.

## Instructions

```
<What this achieves and roughly how long it takes.>
<Prerequisites: access, tools, versions.>
1. <One imperative action per step.>
2. <…with the expected result where it helps: "You should see …">
<Warnings inside the step they apply to: hazard, consequence, how to avoid.>
<How to tell it worked; what to do if it didn't.>
```

Imperative mood, numbered steps, exact commands in code blocks. Write warnings explicitly: "This deletes the production database", not "may have unintended consequences".

## Research findings / review

```
<Bottom line: the main finding or verdict.>
<Findings, most important first, each with its evidence.> → list or table
<Confidence and gaps: what you couldn't check.>
<Recommendation, if asked.>
<Sources.>
```

## Pull request description

```
<What this PR does, in one or two sentences: the user-visible change.>
<Why: the problem or ticket.>
<How, only where the diff isn't self-explanatory: the key decision or trade-off.>
<Testing: what was run, and the result.>
<Risk and rollout: migrations, flags, breaking changes. Explicit, never buried.>
```

The diff already shows the code. The description explains intent, reasoning and risk.
