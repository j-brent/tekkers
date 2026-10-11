# Debugging and error analysis (chapter 8, pp. 157-174)

Page numbers are the 3rd edition's printed pages.

Debugging is what follows a successful test case. It is a problem-solving process, not a search; an efficient debugger can locate most errors without going near a computer. This file matters to the pair in two places: when a generated case fails, and when the critic asks why an error was not caught earlier.

## Five ways to find a bug (pp. 158-168)
1. **Brute force**: dumps, scattered prints, running everything under a debugger. Most common, least efficient: it makes the machine do the thinking and buries you in irrelevant data. Last resort, or an aid to thought.
2. **Induction**: reason from specific to general. Collect the relevant data (what went right as well as wrong), organise it to expose patterns (what differs about the failing cases), form a hypothesis that explains **all** the relationships, then prove it instead of assuming it.
3. **Deduction**: reason from general to specific. List every conceivable cause, use the data to eliminate, refine the survivors, prove the one left.
4. **Backtracking**: start where the wrong result appeared and walk the logic backwards, deducing what the state must have been, until the state stops being what it should be. Works in small programs.
5. **Testing**: once you have a hypothesis, write narrow new cases aimed at the suspected region to confirm or kill it. A complement to induction and deduction.

## Locating an error: principles (pp. 168-170)
Think (mental analysis of symptoms is the most effective method); at an impasse sleep on it (after about thirty minutes on a small program, a few hours on a large one, efficiency collapses); at an impasse describe the problem to someone else; use tools only as a second resort (people who avoid dumps and traces outperform those who rely on them); avoid experimentation ("change it and see" has a minuscule chance of working and may add a second error).

## Repairing: six principles plus one (pp. 170-172)
Where there is one bug there is likely another; fix the error, not a symptom (a fix must account for every clue); the fix is not guaranteed correct (corrections are more error-prone than original code, so test them harder); odds worsen with size (in one large program, one in six new errors was a bad earlier correction); a valid fix can still create a new error, so test the error situation **and** run regression; repair is a return to design, so apply the same inspections to fixes. Plus: change the source, never the object code.

## Six questions after the fix (error analysis, pp. 172-174)
1. Where was the error made? (hardest, most valuable: ambiguous spec sentence? an earlier correction? a misread requirement?)
2. Who made it? (to know where education helps, not for blame)
3. What was done incorrectly? (unclear writing, unfamiliar language, typo, invalid assumption, ignored valid input)
4. How could it have been prevented?
5. Why wasn't it caught earlier? (why did it survive earlier test phases, inspection, design review?)
6. How could it have been caught earlier? If a test caught it, that was a successful test case: what made it successful, and can that be generalised?

Almost nobody does this analysis. For the pair: a critic's finding of the form "this class of error survives the suite" is question 5 answered; a designer's new case added after a failure is question 6 acted on.

## When a generated case fails
**[derived]** First apply "test the tests first" (`02-module-testing.md`): the expected result may be the wrong half. If the spec supports the expected result, report the discrepancy as a found error with the case, the prediction, the observed behaviour, and the spec basis. Do not edit the prediction to match the code. Locating and repairing the fault is debugging and belongs to the code's author.
