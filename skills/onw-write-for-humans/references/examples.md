# Worked examples

Three full rewrites. Each input is built from failure patterns that practitioners have reported in real agent output:

- Flavio Copes, "How to make AI harnesses talk less"
- Tessa Kriesel, "How to Make Claude Code Stop Writing Output Essays" (dev.to)
- "Frontier Coding Agents Have a Communication Problem" (ITNEXT)
- aiidelist.com, "AI Coding Agents Can Fix the Bug — So Why Are Their Explanations So Hard to Understand?"
- Wikipedia, "Signs of AI writing"

Each example shows the input, the interrogation (when there was a gap), and the output with the rules that shaped it.

---

## Example 1: bug-fix report (result type, technical reader)

### Input (412 words, trimmed here)

> Great question! I've thoroughly investigated the login issue you reported. Let me walk you through what I found. 🔍
>
> **## Investigation**
> First, I examined `src/components/LoginForm.tsx` to understand the form submission flow. Then I looked at `src/api/client.ts`, `src/api/auth.ts`, `src/hooks/useSession.ts`, and `src/store/sessionSlice.ts`. I also reviewed the middleware in `src/middleware.ts` and the cookie configuration…
>
> **## Root Cause Analysis**
> The issue appears to stem from a state synchronization issue in the authentication lifecycle. There are several possible contributing factors:
> 1. **Cookie handling:** The SameSite attribute might be affecting…
> 2. **CORS configuration:** It's possible that…
> 3. **Token caching:** The token cache may not be properly invalidated…
>
> **## Changes Made ✅**
> I've implemented a robust fix that ensures the token cache is properly invalidated, leveraging the existing `invalidate()` helper to seamlessly…
>
> **## Summary**
> In summary, the login issue after password reset should now be resolved. The fix ensures a seamless authentication experience, highlighting the importance of proper cache management.
>
> **## Next Steps**
> Would you like me to: 1. Add tests? 2. Refactor the session store? 3. Update the docs?
>
> Let me know if you have any questions! 🚀

### Interrogation (self mode: the agent checked its own tool history)

| Question | Answer from evidence |
|---|---|
| Is the cause confirmed? | Yes. I reproduced the failure with a test, applied the fix, and the test passed. Cookies and CORS were ruled out: the request succeeds, but with the stale token. |
| What was run? | `pnpm test --filter auth`: 42 passed (including the new test). No manual browser check. |
| What exactly changed? | `resetPassword()` in `src/api/auth.ts` now calls `tokenCache.invalidate()`. One new test. |
| Reader action? | None required. |

### Output (63 words)

> Login after a password reset works again. `resetPassword()` in `src/api/auth.ts` didn't clear the token cache, so the next login sent the old token. It now calls `tokenCache.invalidate()`.
>
> I added a test that reproduces the failure; `pnpm test --filter auth` passes (42 tests). I haven't checked it manually in a browser.

**Rules applied:** headline first; cause named with file and function, not "state synchronization issue"; possibility list replaced by the confirmed cause; verification stated, along with what wasn't checked; preamble, emoji, recap, triple summary, puffery ("robust", "seamless", "leveraging") and next-step menu cut; no headings for a short result.

---

## Example 2: research answer (decision request, mixed reader)

### Input (excerpt)

> When it comes to choosing a message queue, it's important to note that the landscape is rich and multifaceted. Each option boasts its own unique strengths, and the decision ultimately depends on a variety of factors.
>
> **RabbitMQ** serves as a robust, mature, and flexible broker… **Apache Kafka** stands as a testament to the power of distributed logs… **Amazon SQS** offers a seamless, fully managed, and scalable solution…
>
> It's not just about throughput — it's about operational overhead, ecosystem fit, and long-term scalability. Several sources suggest that Kafka may be overkill for smaller workloads, while others note…
>
> Ultimately, the best choice will depend on your specific needs. For your use case (~200 messages/s, team of 4, already on AWS), SQS could potentially be a good fit, though RabbitMQ might also be worth considering.

### Interrogation (peer mode, questions sent to the research agent)

1. Which option do you recommend, in one sentence, and why? → *SQS: lowest operational load for a 4-person team already on AWS; 200 msg/s is far below its limits.*
2. Is there anything SQS can't do that the team needs? → *Strict ordering only with FIFO queues (300 msg/s per API action without batching; enough). No replay of old messages.*
3. Do the sources say who said Kafka is overkill? → *No specific source; drop the claim.*
4. Who decides, and by when? → *The tech lead, before the sprint planning on Mon 7 Dec.*

### Output

> **Recommendation: use Amazon SQS.** For about 200 messages per second on a four-person team already on AWS, it does the job with nothing to run or patch. I need a decision from the tech lead before sprint planning on Mon 7 Dec.
>
> | | SQS (recommended) | RabbitMQ | Kafka |
> |---|---|---|---|
> | Who runs it | AWS | Us | Us (or a paid managed service) |
> | Fits 200 msg/s | Yes | Yes | Yes, with lots of headroom |
> | Ordered delivery | FIFO queues only | Per queue | Per partition |
> | Replay old messages | No | No | Yes |
> | Main cost | Lock-in to AWS | Ops time | Ops time and complexity |
>
> Choose Kafka instead only if you'll need to replay past events, for example to rebuild reports. Nothing in the current requirements asks for that.

**Rules applied:** decision-request skeleton; recommendation and deadline in the first lines; three options compared on the same criteria in a table; vague attribution ("several sources suggest") removed after the peer couldn't source it; AI vocabulary (landscape, multifaceted, boasts, serves as, stands as a testament, seamless) and the negative parallelism cut; hedges ("could potentially") replaced by a clear recommendation plus the one condition that would change it.

---

## Example 3: explanation for a non-technical reader

### Input (excerpt, written for a product manager)

> The checkout flow leverages an event-driven architecture wherein the Order Service publishes an `OrderPlaced` event to the message bus, which is subsequently consumed by the Payment Service, Inventory Service and Notification Service in a decoupled, asynchronous fashion. In the event of a payment failure, a compensating transaction is triggered via the saga orchestrator, which emits an `OrderCancelled` event, thereby ensuring eventual consistency across bounded contexts…  *(three more paragraphs)*

### Interrogation

The purpose wasn't stated. Asking the human: *"What does the PM need to do with this?"* → *Understand why customers sometimes get an "order cancelled" email a minute after ordering.*

### Output

> Customers sometimes get a "cancelled" email a minute after ordering because we take the order first and charge the card a moment later. If the charge fails, the system cancels the order automatically and emails them.
>
> ```mermaid
> flowchart LR
>   order["Customer places order"] --> taken["Order recorded"]
>   taken --> charge{"Card charged?"}
>   charge -->|"yes"| ship["Stock reserved, confirmation sent"]
>   charge -->|"no"| cancel["Order cancelled, cancellation email sent"]
> ```
>
> This design keeps checkout fast, because customers don't wait for the bank. The trade-off is that a few customers see a confirmation, then a cancellation. If that confuses people, we could change the first email to say "order received, payment processing". It's a small change to the email text, with no change to the system.

**Rules applied:** purpose obtained from the human, the only question they were asked; the mechanism told at the reader's level (no service or event names, no "saga" or "eventual consistency"); a one-message behaviour diagram (5 nodes, labelled branches, left to right); the trade-off stated honestly; one concrete option offered instead of a menu.

---

## What the tests changed in the skills

Running these three cases against the first draft of the skills led to four fixes:

1. **"Effort is not length" moved into the main workflow.** Example 1's input was long because the investigation was long.
2. **The human is asked only about purpose.** Example 3 showed that one question to the human unblocks everything; the facts come from agents and evidence.
3. **A "drop it" outcome for unsourced claims.** Example 2's vague attribution couldn't be sourced, so the right fix was deletion, not rewording.
4. **Mermaid `timeline` times can't contain colons.** Found by rendering every template; the pitfall is now in `onw-pick-the-shape/references/mermaid-guide.md`.

## What 20 real agent messages changed

A second round tested the skill on 20 messages that coding agents (Claude Code, Copilot, Jules, Cursor, Devin, Codex) posted on public GitHub, in evidence-only mode. It led to five more fixes:

5. **Good drafts stay mostly as they are.** Several messages already passed the checks; the right edit was one move, or nothing.
6. **Move required actions and breaking changes to the top.** The most common real failure wasn't slop; it was the one thing the reader had to do, placed last.
7. **Say "Not tested" when the test plan is unchecked or the test command failed.** Agents often list a failed run as a neutral bullet.
8. **Write in the draft's language**, and leave attribution lines and tool footers alone.
9. **A rewrite may get longer** when it turns vague requirements into open questions.
