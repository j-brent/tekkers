# Chapter 11: Knowledge and People

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**Part**: Part III — Communicating Knowledge
**PDF pages**: 153–167
**Analysis depth**: detailed

## What This Chapter Is About

Chapter 11 argues that knowledge management is fundamentally a people problem, not a tooling problem. The chapter covers four interlocking concerns: getting feedback early and often, sharing the documentation load through formats and collaboration, assigning roles and responsibilities, and adopting just-in-time architecture to prevent waste. The underlying premise is that documentation created in isolation, or maintained by a single person, will always fail.

## Key Concepts

### Get Feedback Early and Often

The longer you wait to get feedback, the more expensive corrections become. This is the same principle as Agile's fast feedback loop applied to documentation and architecture artifacts. Waiting plays into the **sunk cost fallacy**: the more effort invested, the harder it is to accept that an assumption was wrong.

Key feedback triggers:
- When documenting assumptions — get sign-off before those assumptions affect downstream design
- At pull request / review checkpoints built into the documentation workflow
- When documentation is in preview (before publish) — get stakeholder review
- After publishing — feedback comes from customers, support, and colleagues
> Source: CP p. 153–156

ADRs are particularly useful for structured feedback: the Consultation section invites explicit input from stakeholders before a decision is finalized.

Feedback methods:
- Simply show work (no explicit request required, but junior team members may need encouragement)
- Pull request reviews for documentation in repositories
- Existing stand-ups and review meetings
- RFC (request for change) processes where they exist
> Source: CP p. 156

### Share the Load

Documentation creation and maintenance should never fall to one person or role. Two structural levers make sharing easier: **nonproprietary formats** and **collaboration tools**.

**Nonproprietary formats** expand the pool of who can create, edit, and review documentation:
- Fewer license constraints
- Higher editor accessibility (many free options)
- Higher interoperability (open formats can be used in multiple apps)
- Reduced vendor lock-in

Recommended formats: Markdown, AsciiDoc, Git, draw.io/PNG (open source graphics), YAML (metadata), HTML, ODF.

Key warning: *Email is not a knowledge repository.* It is accessible only to sender and recipient, hard to search, deleted when people leave, and regularly purged. Move knowledge out of email into searchable, secure, accessible systems.
> Source: CP p. 157–161

**Collaboration tools** (Google Docs, Microsoft Teams, Slack, online whiteboards) allow synchronous co-authoring and async review. Working together on documentation also enables coaching — pairing or ensemble-style documentation sessions are explicitly recommended.
> Source: CP p. 161

### Roles and Responsibilities

Assign documentation roles by type of artifact, not by default to one person. Design for understudies — every documentation role should have backup coverage. Single points of failure in documentation maintenance are a risk: people go on sick leave, resign, or are made redundant.

One approach: separate the *creation* role from the *review* role for each artifact type. This distributes both the work and the quality control.
> Source: CP p. 162

### Further Techniques

**Knowledge-sharing sessions** (lunch-and-learns): should produce artifacts (notes, recordings, diagrams) that new team members can use later. The session itself is a one-time event; the artifact is the lasting output.

**Templates**: reusable patterns for artifacts that are created repeatedly. Templates reduce the cognitive load of starting from scratch and ensure consistency across products and projects.

**Documentation sprints**: dedicated time blocks for documentation work — useful when ongoing time pressure crowds it out.
> Source: CP p. 162–163

### Just-in-Time Architecture

Applying YAGNI (You Aren't Gonna Need It) to documentation: only create artifacts for decisions and knowledge you need *now*, not predictions of what you'll need. Deferred decisions are also better decisions — you have more information when you finally make them.

Benefits of just-in-time documentation:
- **Reduction of waste**: artifacts not created speculatively don't need to be revised when requirements change
- **Greater agility**: the documentation reflects current reality, not historical predictions
- **Efficient use of resources**: team effort is focused on what matters now
- **Up-to-date information**: artifacts are created when information is freshest
- **Improved clarity**: documentation is shorter and easier to navigate (no "forest for the trees" problem)
- **Better fit with Agile**: architecture tasks can sit on a Kanban or Scrum board alongside code tasks
> Source: CP p. 163–165

Trade-offs of just-in-time:
- Some stakeholders want all documentation immediately — show them working examples; mark things explicitly as "draft" or "pending"
- Estimation pressure: just-in-time is not compatible with long-range prediction, but this is true of all Agile approaches
- Risk of losing important ideas that aren't yet "needed" — create a parking lot (wiki page) for ideas that might matter later
> Source: CP p. 165–166

**Just-long-enough architecture** is a companion principle: retire documentation and artifacts that have served their purpose and are no longer current. This prevents readers from consuming outdated information.

## Patterns and Antipatterns

| Pattern | What it prescribes | Antipattern | What goes wrong |
|---|---|---|---|
| Feedback Early and Often | Build review into workflows; seek input at the smallest logical chunks | Big-bang review | Late feedback is expensive; sunk cost fallacy sets in |
| Nonproprietary Formats | Use Markdown, AsciiDoc, draw.io for all durable documentation | Proprietary tool lock-in | License costs, vendor dependency, reduced contributor pool |
| Share the Load | Distribute creation and review roles; use collaboration tools | Single documentation owner | Single point of failure; documentation becomes stale when that person is unavailable |
| Just-in-Time Architecture | Create documentation when needed, defer decisions until necessary | Speculative documentation | Artifacts become outdated before they are used; maintenance waste |
| Just-long-enough Architecture | Retire artifacts that are no longer current | Accumulating stale docs | Readers waste time on outdated information; trust in docs erodes |
| Knowledge-sharing sessions | Produce artifacts from sessions for future reference | One-off learning events | Knowledge stays in attendees' heads; new team members can't access it |

## Most Useful For

- Designing documentation workflows that actually get maintained
- Arguing for Markdown/plain-text formats over Word/Notion lock-in
- Building feedback checkpoints into writing and review processes
- Understanding when NOT to write documentation (just-in-time principle)
- Structuring team documentation roles to avoid bottlenecks

## Go Deeper

To read the full treatment, open the PDF at pages 153–167.

## Cross-References

- See also: [ch10-knowledge-management.md](ch10-knowledge-management.md) — structural principles that this chapter puts into practice
- See also: [ch12-effective-practices.md](ch12-effective-practices.md) — ADRs formalize the feedback and decision-recording practices described here
- See also: [INDEX.md](INDEX.md) — Part III overview
