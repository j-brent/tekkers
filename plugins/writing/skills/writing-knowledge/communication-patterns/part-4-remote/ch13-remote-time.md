# Chapter 13: Remote Time

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**Part**: Part IV — Communicating Remotely
**PDF pages**: 197–214
**Analysis depth**: standard

## What This Chapter Is About

Chapter 13 addresses the core challenge of distributed work: time. When colleagues are in different time zones, have different working patterns, and receive notifications from the same shared channels, time itself becomes a communication variable that must be actively managed. The chapter covers time zone awareness, respecting working patterns, controlling notifications, and managing energy.

## Key Concepts

### Time Zone Management

Working across time zones requires explicit coordination that co-located teams never need. The key failure mode is scheduling meetings and deadlines in one person's local time without considering what that maps to for everyone else.

Practical patterns:
- Always communicate times in UTC or include all relevant time zones (e.g., "10 a.m. CET / 9 a.m. UTC / 4 a.m. ET")
- Use tools that display multiple time zones simultaneously (world clocks, meeting schedulers that show local times per attendee)
- Rotate meeting times so the inconvenient slots are shared equitably across the team rather than consistently falling on the same people
- Be explicit about which time zone a deadline applies to — ambiguity creates stress and errors
> Source: CP p. 197–200 (approx.)

### Respect Working Patterns

Different team members have different working hours, and remote work makes this more visible and more varied. Some work early, some late; some have caregiving responsibilities that create gaps in the day. Trying to enforce a uniform working pattern on a distributed team damages both productivity and wellbeing.

Patterns for respecting working patterns:
- Agree on **core hours** — a window when everyone is expected to be available for synchronous communication — and protect time outside those hours from synchronous demands
- Treat time outside core hours as asynchronous by default
- Document and share individual working patterns explicitly (this is the purpose of *personal user manuals* / readme files — see below)
- Recognize that flexibility is the point: don't undermine it with implicit expectations of always-on availability
> Source: CP p. 200–205 (approx.)

**Personal user manuals** (also called readme files): Each team member writes a short document about how they like to work, their goals, their communication preferences, and relevant personal context. Shared asynchronously with the team. Particularly effective for remote team-building because they create context that would arise naturally in person through informal interaction.
> Source: CP p. (sidebar, approx. p. 234 in Ch. 14 — cross-referenced here)

### Control Notifications

Uncontrolled notifications are one of the most significant productivity killers in remote work. Notifications interrupt deep work and create pressure to respond immediately, which undermines the core benefit of asynchronous communication.

Patterns:
- Configure notification settings explicitly — do not accept tool defaults
- Use **Do Not Disturb** modes during focused work and outside working hours
- Set and communicate **response time expectations** for each channel so colleagues are not anxious when a response doesn't arrive immediately
- Distinguish between *urgent* channels (where fast response is genuinely expected) and *async* channels (where response within hours or by end of day is appropriate)
- Prefer pulling information (checking channels at defined intervals) over pushing interruptions (real-time notifications for everything)
> Source: CP p. 205–210 (approx.)

### Energy Management

Remote work removes many of the physical cues that naturally regulate energy in office environments — commuting that creates transitions, lunch with colleagues, walking between meetings. Without these, energy management becomes an active responsibility.

Key practices:
- Build transitions into the workday deliberately (short walks, distinct start/end rituals)
- Schedule cognitively demanding work during personal peak energy hours
- Recognize that video calls are significantly more draining than in-person meetings (participants must actively manage more social signals simultaneously)
- Take real breaks — don't eat lunch at the desk in a meeting
- Protect deep work time by batching meetings and blocking calendar time
> Source: CP p. 210–214 (approx.)

## Patterns and Antipatterns

| Pattern | What it prescribes | Antipattern | What goes wrong |
|---|---|---|---|
| UTC/multi-timezone scheduling | State times in UTC plus local zones for all participants | Local-time-only scheduling | Remote colleagues calculate wrong or attend at inconvenient times |
| Core hours + async default | Define a shared window; treat outside it as async | Always-on expectation | Burnout; inequitable burden on team members in inconvenient zones |
| Notification control | Set explicit response expectations per channel; use DND | Default notification settings | Constant interruption; no deep work; pressure to respond instantly |
| Personal user manuals | Write and share working preferences and context | Assumed shared context | Mismatches in expectation; remote team members feel unknown |
| Energy-aware scheduling | Schedule demanding work during peak hours; batch meetings | Meetings scattered all day | Cognitive fatigue; shallow work all day; no recovery time |

## Most Useful For

- Setting up communication norms for a distributed or hybrid team
- Understanding the cost of synchronous meetings and when to replace them with async
- Structuring a workday for sustainable remote productivity
- Designing onboarding processes that account for time zone and working-pattern diversity

## Go Deeper

To read the full treatment, open the PDF at pages 197–214.

## Cross-References

- See also: [ch14-remote-principles.md](ch14-remote-principles.md) — synchronous vs. asynchronous choice is the deeper principle underlying notification and time management
- See also: [ch15-remote-channels.md](ch15-remote-channels.md) — specific channel choices (email, IM, video) determine how time expectations play out in practice
- See also: [INDEX.md](INDEX.md) — Part IV overview
