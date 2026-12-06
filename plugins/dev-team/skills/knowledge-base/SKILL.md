---
name: knowledge-base
description: >
  Collective accumulated knowledge store shared by all agents. Contains
  validated learnings organized by language, domain, and tool. Use when you
  want to consult prior project experience or record a new learning for future
  sessions.
metadata:
  author: br
  version: "1.0"
---

# knowledge-base

The knowledge store for the dev-team agents in this repository. Entries are accumulated
from real project work, validated over time, and promoted when proven reliable.

## Where the knowledge lives

This skill ships no data. Knowledge belongs to the repository the plugin is
installed in, because a plugin's own folder is a read-only cache that is
replaced on update. All reads and writes go under the project's `.claude/`
directory:

```
.claude/learnings/
  general.md              — Cross-cutting observations
  by-language/<lang>.md   — Language idioms and pitfalls
  by-domain/<domain>.md   — Domain knowledge
  by-tool/<tool>.md       — Tool-specific behavior
.claude/promoted/         — Entries that met the promotion criteria
```

If `.claude/learnings/` does not exist, create it. `seed/learnings/` in this
skill's folder holds example entries (cpp, css, javascript, git, emscripten,
testing); copy any that apply to the project and ignore the rest.

## How to use

When starting work in a domain, read the relevant file(s) under
`.claude/learnings/` first. When you finish a significant task and have a
generalizable observation, write a new entry using the format below.

## Entry format

```markdown
## [YYYY-MM-DD] Lesson: <descriptive title>
**ID**: <8-char-hash>
**Category**: language|domain|tool|general
**Context**: <specific conditions when this applies>
**Learning**: <the insight, actionable if possible>
**Evidence**: <what happened that taught you this>
**Confidence**: low
**Validations**: 0
**Projects**: <project-name>
```

## Promotion criteria

| Destination | Criteria |
|---|---|
| `learnings/` | New, unvalidated observation |
| `promoted/` | High confidence, 5+ validations, 2+ projects |
| `CLAUDE.md` | 10+ validations, 3+ projects, user-approved |

See `../continuous-learning/SKILL.md` for full capture/validate/promote procedures.
