# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A personal collection of [agent skills](https://docs.claude.com/en/docs/claude-code/skills) — reusable capabilities an agent loads on demand. There is **no build, no test runner, no dependencies**: every artifact is Markdown (`SKILL.md` + supporting files). "Correct" here means a skill that fires when it should and gives the agent exactly what it lacks — judged by the authoring rules below, not a passing test suite.

## Layout

- `skills/<name>/SKILL.md` — one folder per skill. **Folder name == frontmatter `name`** (the skill's id). Supporting files (`reference.md`, scripts, data) live in the same folder, referenced with relative, forward-slash paths.
- `skills/_template/` — copy this to start a new skill.
- `docs/` — reference material on *how to author skills*. This is the source of truth for conventions; consult it before writing or reviewing a skill. Start with `docs/authoring-cheatsheet.md`.

## Adding or editing a skill

1. Copy `skills/_template/` to `skills/<gerund-name>/`.
2. Set frontmatter `name` to match the folder exactly.
3. Write the `description` first and treat it as the deliverable — see below.
4. Fill in the body: a lean table of contents, not the full manual.

When a convention changes, update `skills/_template/` first so new skills inherit the current form (per `README.md`).

## The rules that gate skill quality

These are distilled from `docs/authoring-cheatsheet.md`; read it in full when authoring. The ones that matter most:

- **The `description` is the product.** It is the *only* text the agent sees when deciding whether to load the skill. Third person, ≤1024 chars, stating *what it does* + *when to use it* + the literal words a user would type (`Use when…`, `Trigger phrases include …`). Vague description = skill never fires.
- **Keep `SKILL.md` lean** — under ~500 lines / 5,000 tokens. It's a table of contents; push detail into `reference.md`/`references/`, and **say when to load each file** ("look it up in `reference.md` when the rules don't cover the case"), never a bare "see references".
- **Add only what the model lacks.** If a capable agent gets it right without a line, delete the line. No explaining what HTTP/PDF/etc. is.
- **Naming convention (house style):** kebab-case **gerund form** (verb + -ing) — `hardening-scripts`, not `harden-script`. The name reads as the capability. The open standard only requires lowercase/digits/hyphens; gerund is this repo's stricter choice.
- **No `README.md` / `CHANGELOG.md` inside a skill folder** — community guidance flags these as context bloat. (Repo-root and `docs/` READMEs are fine; they aren't loaded as skills.)
- **No time-sensitive info** baked into a skill body.

## Frontmatter shape

```yaml
---
name: <matches-folder-name>
description: <what + when + trigger phrases>
metadata:
  author: br
  version: "1.0"
---
```

## Commit style

Use [Conventional Commits](https://www.conventionalcommits.org) for commit subjects: `<type>: <summary>`. Common types here:

- `feat` — a new skill.
- `docs` — changes under `docs/` or other authoring material.
- `chore` — repo scaffolding, config, and meta files (`_template/`, `.gitignore`, this file).
- `fix` — correcting a skill that misfires or misleads.

Keep the summary imperative and lowercase, no trailing period.

## Conventions move

Skill format (frontmatter fields, discovery rules, limits) is still evolving. `docs/` captures the open standard and Claude's implementation **as of July 2026** — treat dates as freshness markers, and re-check [agentskills.io](https://agentskills.io) and the [official docs](https://docs.claude.com/en/docs/claude-code/skills) when something looks off rather than trusting a snapshot.
