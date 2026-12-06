# Stating verification and confidence

Use these phrasings so the reader can tell what is known from what is believed. Each level means one thing; don't mix them.

## Verification

| Situation | Write | Don't write |
|---|---|---|
| Ran it and saw it pass | "`npm test`: 212 passed, 0 failed." | "Tests should pass." |
| Ran part of it | "Unit tests pass; I didn't run the end-to-end suite." | "Tested." |
| Checked by hand | "I reset a password in Chrome and logged in successfully." | "Verified it works." |
| Couldn't check | "Not tested on Windows; I don't have access." | (silence) |
| Test plan unchecked, or the test command failed to start | "**Not tested.** `dotnet test` didn't run (command not found)." Put it near the top. | A neutral bullet under "Testing", or an empty checklist with no comment |
| Inferred from code | "From reading `auth.ts`, the cache is never cleared. I haven't reproduced it." | "The cause is the cache." |

## Confidence

Say it once, near the claim it qualifies, with the reason:

- **Confirmed:** reproduced, fixed and re-checked. "Confirmed: …"
- **Likely:** strong evidence, not reproduced. "Likely, because the errors start one minute after the deploy."
- **Possible:** one of several explanations. Say what would tell them apart: "Either the cache or the CDN. Purging the CDN would tell us which."
- **Unknown:** "I don't know why the job retried twice."

Avoid stacked hedges ("might possibly perhaps"), and vague comfort ("should be fine", "everything looks good").

## Numbers

- Give the source and method: "p95 latency 180 ms (Grafana, last 24 h)".
- Mark estimates: "about 2 days of work (rough estimate, no breakdown yet)".
- Keep caveats beside the number they qualify, not in a footnote.
