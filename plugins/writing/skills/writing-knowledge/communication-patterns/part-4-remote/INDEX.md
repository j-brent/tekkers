# Part IV: Communicating Remotely — Index

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**PDF pages**: 195–253+
**Part summary**: Three chapters covering the principles, practices, and channels of remote and distributed communication.

## Part Overview

Part IV addresses the specific challenges of working and communicating remotely. The central insight is that remote work is not a degraded version of in-person work — it is a different mode that requires different defaults, explicit norms, and deliberate design. Most organizations treat remote as an afterthought ("remote-friendly") rather than as the primary design case ("remote-first").

The part covers:
1. **Time as a design variable** (Ch. 13): Time zones, working patterns, notifications, energy
2. **Sync vs. async as a principle** (Ch. 14): When each mode is appropriate; what remote-first actually requires
3. **Channel-level practice** (Ch. 15): Email writing, online presentations, tool selection and governance

## Chapters

| File | Chapter | Pages | Key Concepts |
|---|---|---|---|
| [ch13-remote-time.md](ch13-remote-time.md) | Ch. 13: Remote Time | 197–214 | Time zone management, core hours, notification control, energy management, personal user manuals |
| [ch14-remote-principles.md](ch14-remote-principles.md) | Ch. 14: Remote Principles | 215–237 | Synchronous vs. asynchronous, async to think, remote-first vs. remote-friendly, evolving to remote-first |
| [ch15-remote-channels.md](ch15-remote-channels.md) | Ch. 15: Remote Channels | 239–253+ | Symmetrical Email (detailed), online presentations, infodecks vs. slideuments, remote tool taxonomy, data proliferation |

## Key Principles at a Glance

- **Default to asynchronous.** Most communication does not require real-time presence. Sync should be reserved for relationship-building, sensitive conversations, and genuine collaborative problem-solving.
- **Async to think first.** Share information before meetings so meetings are for decision and dialogue, not for information delivery.
- **Remote-first, not remote-friendly.** Remote-first means designing all processes so that remote participation is the default experience — not an accommodation.
- **Make email expectations explicit.** Use subject-line tagging (`[URGENT]`, `[FYI]`, `[Response required - Name]`) and per-recipient callouts in the body.
- **One topic per email.** Multiple requests in one email create ambiguity and partial responses.
- **Link, don't attach.** Attachments create diverging copies; links maintain a single source of truth.
- **Separate slide decks from infodecks.** A deck designed for a presenter cannot also serve as a standalone document.
- **Govern tools explicitly.** Use ADRs and architecture characteristics for tool selection; SSO for authentication governance.

## Most Relevant for Writing Assistant Use Cases

- **Writing effective emails**: Ch. 15 (Symmetrical Email — subject line, per-recipient clarity, time estimates, robotic language)
- **Deciding sync vs. async for a message**: Ch. 14 (Async by Default, Async to Think)
- **Structuring a communication agreement**: Ch. 15 (Email Reasons section)
- **Creating online presentation content**: Ch. 15 (Presentation Content, Infodecks vs. Slideuments)
- **Choosing remote tools**: Ch. 15 (Remote Tool Taxonomy, Tool Selection with ADRs)

## Symmetrical Email — Quick Reference

The three problems email addresses: different personal habits, unclear channel choice, missing expectations.

The three solutions:
1. **Email Reasons**: Communication agreement defining what goes in email vs. other channels
2. **Email Expectations**: Subject-line urgency and response tagging, communicated in the body too
3. **Email Clarity**: Per-recipient callouts; time estimates for all requests; start with the main point; one topic; link don't attach

Subject line patterns:
- `[URGENT, response required by DATE/TIME TIMEZONE] Topic`
- `[FYI] Topic`
- `[Response required - PersonName] Topic`

## Cross-References (Outside Part IV)

- Part III (Chs. 10–12) covers knowledge management — async communication "documents by default," connecting to Ch. 10's perspective-driven documentation: [../part-3-knowledge/INDEX.md](../part-3-knowledge/INDEX.md)
- Ch. 12 ADRs and Architecture Characteristics are referenced in Ch. 15 for remote tool selection decisions
