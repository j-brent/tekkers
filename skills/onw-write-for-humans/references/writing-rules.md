# Writing rules

These are the sentence- and paragraph-level rules from *Communication Patterns* (ch. 7, 9) and *Writing That Works* (ch. 1–4, 8, 15). Each comes with a before/after pair. Apply them after the content is right, never instead of getting it right.

## 1. Purpose and reader first

- Write the purpose as one sentence: "My purpose is to ___ so that my reader ___." (*Writing That Works*, ch. 1). A precise purpose tells you what to include and what to cut.
- Write from the reader's side, the "you" viewpoint.
  - Before: "We must receive the receipt before we can process a refund."
  - After: "So you get your refund quickly, please send the receipt."
- Use the direct pattern by default: main point, then details, then any closing. Use the indirect pattern (context, reason, news, goodwill) only for unwelcome news to someone who will be disappointed. Even then, the news arrives in the first paragraph.

## 2. Structure: the pyramid

From Barbara Minto, cited in *Communication Patterns*, ch. 7:

1. Start with the single key message.
2. Below it, group the supporting arguments; each group answers the question the key message raises ("why?", "how?", "so what?").
3. Order the groups logically and support each one in turn.

Readers can stop at any level and still have the main point, like reading a newspaper.

> **Before:** Our supplier can't make the planned kick-off, or Friday, or before 3 p.m. Monday. Some developers are on leave from Wednesday. With school runs, Tuesday at 10 a.m. looks best. Does that work?
>
> **After:** We need to move the kick-off. Can you make Tuesday at 10 a.m.? The supplier can no longer make the original slot, two developers are on leave from Wednesday, and 10 a.m. avoids school runs.

## 3. Sentences

- **One idea per sentence.** A sentence, like a method, should have one reason to exist.
- **Strong, precise verbs.** Replace "be / happen / occur / there is" with the real action.
  - "The error notification happens when…" → "The service sends the error notification when…"
  - "There are three issues that made us decide…" → "Three issues convinced us…"
- **Active voice; name the actor.** Passive is fine only when the actor is unknown or irrelevant.
- **Concrete nouns.** Name the file, function, number, person or date.
- **Cut padding.**

| Padded | Plain |
|---|---|
| due to the fact that | because |
| in order to | to |
| is able to | can |
| at this point in time | now |
| a majority of | most |
| for the purpose of | for |
| make a decision about | decide |
| has a tendency to | tends to |
| it is important to note that | (delete) |
| completely finished, basic essentials, plan ahead | finished, essentials, plan |

- **Common words.** acquire → buy, utilize → use, locate → find, dispatch → send, commence → start, leverage → use, facilitate → help.
- **No idioms or sarcasm** when readers may be non-native, neurodivergent or using translation tools.
- **Bold commitments when you mean them.** "The plan is to ship by 15 Jan", not "We will hopefully try to ship…". Keep real uncertainty, stated once.

## 4. Paragraphs

- Open with the point; a skimmer reads only first sentences.
- 3 to 5 sentences. Over 7 is a wall. Many one-sentence paragraphs in a row should become a list.
- Each paragraph covers one topic: what, why it matters, how the reader can use or trust it.
- Show the links between ideas with transitions (because, so, but, therefore) instead of stacking unconnected facts.

## 5. Vocabulary

- **Consistent names.** Switching between "user", "customer" and "client" for one thing is like renaming a variable halfway through a method. Pick one.
- **Define acronyms** on first use: "architecture decision record (ADR)". Spell out internal codenames or avoid them.
- **Keep standard terms** such as "race condition", "idempotent" or "hydration" for a technical reader; explain them for a non-technical one.
- **Plain description over invented labels.** "The cache wasn't cleared", not "a stale-state persistence anomaly".

## 6. Evidence (logos)

- Back each claim with its evidence, inline: "Tests pass (`npm test`, 212/212)". "Load time fell from 3.1 s to 1.2 s (Lighthouse, 3 runs, median)."
- Separate findings from interpretation: "Errors started at 14:02 UTC (log). I think the deploy at 14:00 caused them, but haven't confirmed it."
- Cite and link sources; state limitations next to the numbers they qualify.
- Present trade-offs honestly: every option has a downside, including your recommendation.

## 7. Credibility and tone (ethos)

- Be transparent about what you did, didn't do, and don't know.
- Polite, modest and specific beats enthusiastic and vague.
- Respect the reader's time: say how long anything you ask for will take ("a 10-minute review").

## 8. Time, numbers and lists

- Dates: `2026-12-04` or `4 Dec 2026`; never `04/12/26`.
- Times: always with a time zone, preferably the reader's ("3 p.m. CET").
- Deadlines: an exact time, never "EOD" or "ASAP".
- Lists: most important item first; same grammatical form for every item; numbers only when order matters; items of similar length.

## 9. Read as a stranger

*Writing That Works* (ch. 4) revises in passes, from large to small:

1. Content and order: is everything the reader needs here, in the right sequence?
2. Emphasis: does the important thing stand out?
3. Language: plain, concise, consistent, unbiased.
4. Proofread: names, numbers, links, dates.

For important messages, read it aloud. Anything you stumble over, rewrite.
