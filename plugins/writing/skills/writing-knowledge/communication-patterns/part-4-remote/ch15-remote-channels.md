# Chapter 15: Remote Channels

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**Part**: Part IV — Communicating Remotely
**PDF pages**: 239–253+
**Analysis depth**: detailed (Symmetrical Email section especially)

## What This Chapter Is About

Chapter 15 covers the specific communication channels used in remote and hybrid work: email, online presentations and screen sharing, and remote tool governance. The chapter's most distinctive contribution is the **Symmetrical Email** pattern — a structured approach to email writing that addresses the three root causes of email dysfunction. The chapter also covers online presentation techniques and a taxonomy of remote tools with data governance considerations.

---

## Symmetrical Email (pp. 239–243)

*Symmetrical email* is a pattern to govern the process of sending and responding to emails. It addresses three root problems:

1. **Different people deal with email in radically different ways** — some check constantly, others once a day; some treat it as urgent, others as low-priority
2. **When to use email vs. other channels is unclear** — the choice between email, IM, wiki, and meeting is rarely made intentionally
3. **Expectations and clarity are missing from the emails themselves** — recipients don't know what's required of them or by when

> Source: CP p. 239

### Email Reasons

A **communication agreement** within a team, department, or company establishes shared standards for what email is and is not used for. Without this, some colleagues treat every email as requiring immediate response; others miss genuine urgency entirely.

The agreement should:
- Define which types of communication belong in email (e.g., external stakeholder updates, project announcements, newsletters) and which belong elsewhere (IM for quick questions, wiki for decisions, etc.)
- Be shared with external parties where possible, or formalized as an SLA
- Include examples — clear enough that someone outside the agreement could understand them
- Be reviewed 2–4 weeks after creation, then every 6–12 months

To build the agreement: list all the types of communication your team sends, then classify each as better suited to sync, async-fast (IM), async-slow (email), or persistent (wiki/docs).
> Source: CP p. 240

### Email Expectations

Once you know *when* to use email, the next step is making the urgency and response requirement explicit — in the **subject line**, where it is front and center for the recipient before the email is even opened.

**Subject line format examples:**
- `[URGENT, response required by 1 p.m. CET today, 24th July] Request for telemetry data`
- `[FYI] Minor update to project budget`
- `[Response required - Libby] Architecture meeting update`

Antipattern: overusing `URGENT`. If everything is urgent, nothing is. The "boy who cried wolf" effect erodes the signal entirely.

Include specifics from the subject line in the email body as well — recipients shouldn't need to scroll back to the top to find the deadline after reading the message.
> Source: CP p. 240–241

### Email Clarity

The core principle: **the author should do the cognitive work so the recipient doesn't have to.** An unclear email is not just inconvenient — it generates a reply thread, which generates more replies, multiplying the cost across everyone involved.

**Per-recipient expectations**: When emailing multiple recipients, state explicitly what you expect from each person. Do not expect recipients to infer their role from whether they're in To, Cc, or Bcc.

**Example email demonstrating clear per-recipient expectations (Example 15-1, p. 241):**

```
from: kim@polyglotmedia.com
to: gino@polyglotmedia.com
cc: sander@polyglotmedia.com, elissa@glidani.com
subject: [Response required by Friday - Gino] Change of plan for kick-off meeting

Hi Gino, Elissa, and Sander,

The kick-off meeting arranged for next Thursday needs to be moved. Elissa has
suggested Friday at 10 a.m.-12 p.m. CET or 2 p.m.-4 p.m. CET.

@Gino, can you please let me know by 4 p.m. (CET) this Friday which one of
Elissa's suggestions is preferred by you and your team, or any days and times
your team can make it the following Monday or Tuesday if Friday is not possible.

@Sander, this is FYI but please let me know if you have any concerns.

@Elissa please let me know if the availability you gave me for the following
Monday and Tuesday changes.

Kind regards,
Kim
```

> Source: CP p. 241

**Time estimates for requests**: When asking someone to do something, specify how long it should take.
- Meeting request: "Can we please meet for 30 minutes?"
- Survey: "The form should take no longer than 5–7 minutes to complete."
- Review request: "Please spend no longer than 30 minutes reviewing the draft architecture decision."

This respects the recipient's time and reduces anxiety about open-ended obligations.
> Source: CP p. 242

---

### Email Tips (pp. 242–243)

A checklist of practices that improve email communication:

| Tip | Rationale |
|---|---|
| Start with your main point | Ensures the most important thing is seen even if the reader doesn't read the whole email. Applies the pyramid/inverted-pyramid principle. |
| Stick to one topic per email | Send separate emails for separate reasons to avoid miscommunication about which part someone is responding to |
| Use hyperlinks | Link to any referenced document or resource — don't make the recipient search for it |
| Link to documents, don't attach copies | Attaching creates a copy per recipient; the link keeps a single source of truth |
| Default to Reply, not Reply All | Change your email client's default; most replies should go only to the sender |
| Turn on Undo Send | A 10–20 second delay (available in Gmail and Outlook) gives time to catch errors before they're irreversible |
| Be polite and assume good intent | Writing is easy to misread as brash or impolite; extend the same charity you'd want |
| Be as concise as possible | Get to the point quickly |
| Proofread before hitting Send | At minimum, scan for easy-to-spot errors |

> Source: CP p. 242–243

---

### Avoiding Robotic Language (sidebar, p. 243)

Emails and automated notifications often contain unnatural, robotic language. Guidance:

- **Make it personal**: Use *you* and *I*. "You should be proud of the effort you put into the design" rather than "The design is an effort to be proud of."
- **Write as you speak**: Imagine talking to the person. "Can you please give me feedback on the context diagram by 4 p.m. IST?" rather than "Feedback on the context diagram should be returned by 4 p.m. IST, please."
- **Read aloud before sending**: A good check — if it sounds wrong spoken, it reads wrong too.

> Source: CP p. 243

---

## Online Presentations (pp. 244–247)

Online presenting is harder than in-person: audience attention is lower, distractions are higher, reading reactions is harder, and managing Q&A is more complex.

### Audience Engagement

- Ask your audience to engage questions in the way you want to receive them (Q&A chat vs. raised hands)
- Use someone else to monitor chat/Q&A if possible so you can focus on presenting
- Use real-time emoji reactions as a substitute for reading facial expressions
- Turn your camera on — "You aren't likely to impress or influence anyone as an icon on a screen"
> Source: CP p. 244

### Keeping Attention

- Use **more slides** than you would in person — advancing slides faster keeps attention; more slides allow larger text and more negative space
- Split content into shorter segments with visual breaks (blank slides, images, memes)
- Attention spans are approximately 20 minutes — break content and give actual breaks every 45–60 minutes
- Use **presenter mode** (picture-in-picture) when available — exaggerate facial expressions and gestures for the small view
- Use polls and word clouds (Claper, Mentimeter) for participation
- Minimize presentation time; maximize discussion and interaction
> Source: CP p. 244–245

### Presentation Content

- **Don't use agenda slides** — they are boring and unnecessary for most presentations. Instead, open with the challenge or pain point you're addressing
- Start with an image, bold statement, statistic, or story to frame the main message
- End with the same main message or takeaway for emphasis
- Close with next steps or a specific ask — remote presentations make it easy to share a clickable link or poll
- Send asynchronous follow-up with more information and action items
> Source: CP p. 246

### Infodecks vs. Slide Decks vs. Slideuments

- A **slideument** is a slide deck that contains all the text the presenter would say — the audience reads the slides instead of listening. This fails as both a presentation and a document.
- A **slide deck** is the visual element of a presentation; the presenter provides the audio. One doesn't work without the other.
- An **infodeck** is a slide deck designed to stand alone without a presenter, containing information rather than presentation support. Convert to PDF or embed in a web page for distribution.
> Source: CP p. 247

---

## Remote Tools and Governance (pp. 248–253)

### Tool Selection

Use **architecture characteristics** (see Ch. 12) to prioritize tool requirements and use **ADRs** to structure the tool selection decision. Score options against criteria; note trade-offs.

Apply YAGNI to tool features: don't choose a tool for features you won't use. Tools with overlapping features may be candidates for consolidation. Tool choice also communicates culture — a heavyweight enterprise tool signals permanence; a shared whiteboard signals "work in progress."
> Source: CP p. 248–249

### Remote Tool Taxonomy

| Category | Purpose | Examples |
|---|---|---|
| Online diagramming | Collaborative diagram creation | draw.io, Excalidraw, Lucidchart |
| Q&A platforms | Searchable internal knowledge base | Codidact, Question2Answer, Stack Overflow |
| Wikis / knowledge management | Organize async communication artifacts | AppFlowy, TiddlyWiki, Obsidian, XWiki, Notion, Confluence |
| Forums and social tools | Rapport building; non-work community | HumHub, Viva Engage, Whaller |
| Video conferencing | Synchronous face-to-face, presentations | Jitsi Meet, Zoom, Google Meet, Skype, Teams |
| Instant messaging | Sync/async text, images, files | Mattermost, Slack, Teams, Google Chat |
| Email | External comms, long-form internal, newsletters | Mozilla Thunderbird, Mailspring, Gmail, Outlook |
| Digital whiteboards | Infinite canvas, sticky notes, EventStorming | OpenBoard, Mural, Miro, Microsoft Whiteboard |
| Project management | Task assignment, async status | Redmine, Taiga, Basecamp, Jira |
| File sharing | Link-based source of truth (not attachments) | Seafile, Dropbox, Google Drive, OneDrive |
| Collaborative documents | Live co-editing and async comments | ONLYOFFICE, Microsoft 365, Google Drive |

> Source: CP p. 250–251

### Data Proliferation

The proliferation of tools creates a proliferation of data — duplicated, out-of-sync, and hard to govern. Each tool has its own authentication, its own data store, and its own copy of shared data (user accounts, department lists, etc.).

Key risks:
- **Authentication sprawl**: each tool requires a separate account; stale accounts are a security vector
- **Data synchronization**: multiple tools using the same data need a "golden copy" (single authoritative source); sync is complex and error-prone
- **Security and compliance**: data residency, encryption, GDPR/HIPAA/PCI compliance must be evaluated per tool

Mitigation: prefer **SaaS tools** (accessible from anywhere, SSO-compatible, reduce external access management); use a **single sign-on** (SSO) solution to simplify authentication and deprovisioning.
> Source: CP p. 252–253

## Patterns and Antipatterns

| Pattern | What it prescribes | Antipattern | What goes wrong |
|---|---|---|---|
| Symmetrical Email | Communication agreement + subject-line expectations + per-recipient clarity | Default email culture | Recipients don't know urgency, don't know what's asked of them, respond at random intervals |
| One topic per email | Separate emails for separate requests | Multi-topic emails | Partial responses; unclear which thread to continue; some topics fall through |
| Link, don't attach | Share documents via link to a single source | Email attachments | A copy per recipient; diverging versions; update nightmares |
| Subject-line urgency tagging | `[URGENT]`, `[FYI]`, `[Response required - Name]` prefixes | Bare subject lines | Recipient doesn't know what's needed before opening; urgency is invisible |
| Infodeck vs. slide deck | Separate the presentation from the standalone reference document | Slideument | Audience reads instead of listens; document is poor for both purposes |
| Tool selection via ADR + arch characteristics | Score tools against explicit criteria; document trade-offs | "Let's just use what we know" | Cultural fit ignored; unhappy developers; tool proliferation without governance |
| SSO for tool governance | Central auth simplifies onboarding/offboarding; reduces attack surface | Per-tool accounts | Stale accounts; deprovisioning gaps; security exposure |

## Most Useful For

- Writing clearer emails with explicit per-recipient expectations
- Establishing team communication agreements (what goes where)
- Designing subject lines that communicate urgency without noise
- Choosing between infodecks and slide decks for a particular artifact
- Evaluating and governing a remote tool stack

## Go Deeper

To read the full treatment, open the PDF at pages 239–253. The Symmetrical Email section with the worked example is at pages 239–243.

## Cross-References

- See also: [ch14-remote-principles.md](ch14-remote-principles.md) — async vs. sync principles underpin which channel to choose
- See also: [ch13-remote-time.md](ch13-remote-time.md) — notification control and working patterns affect how email expectations should be set
- See also: [../part-3-knowledge/ch12-effective-practices.md](../part-3-knowledge/ch12-effective-practices.md) — ADRs and Architecture Characteristics are the tools for making remote tool selection decisions
- See also: [INDEX.md](INDEX.md) — Part IV overview
