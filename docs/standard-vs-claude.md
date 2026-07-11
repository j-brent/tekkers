# Agent Skills (open standard) vs. Claude skills

Captured July 2026. A common confusion: it sounds like there are two competing standards. There aren't.

## The relationship in one sentence

Anthropic created the skills format, released it as the open **[Agent Skills](https://agentskills.io)** standard, and **Claude Code / Claude implement that standard plus their own extensions**. So it's not standard-vs-standard — it's a **portable open core** and a **Claude superset** built on top.

```
┌─────────────────────────────────────────────┐
│  Claude Code / Claude                        │
│  ┌───────────────────────────────────────┐   │
│  │  Agent Skills open standard           │   │  ← portable: runs in Cursor,
│  │  (folder + SKILL.md, name/description, │   │    Gemini CLI, Copilot, Goose,
│  │   progressive disclosure, scripts/     │   │    Codex, OpenCode, …
│  │   references/ assets/)                 │   │
│  └───────────────────────────────────────┘   │
│  + invocation control, subagent execution,   │  ← Claude-only: ignored or
│    dynamic context injection, discovery       │    unavailable elsewhere
│    locations, path substitutions, trust model │
└─────────────────────────────────────────────┘
```

Write to the open core and your skill runs anywhere skills are supported. Reach for a Claude extension and you gain a capability that other clients simply won't act on.

## Side by side

| Dimension | Agent Skills (open standard) | Claude (implementation + extensions) |
|-----------|------------------------------|--------------------------------------|
| **Governance** | Open standard, community-contributable ([github.com/agentskills](https://github.com/agentskills/agentskills)) | Anthropic product; follows the standard, adds proprietary features |
| **Unit** | Folder + `SKILL.md` (YAML frontmatter + Markdown) | Same |
| **Required frontmatter** | `name`, `description` | Same |
| **`name` rules** | ≤64 chars; lowercase `a-z`/`0-9`/`-`; no leading/trailing or consecutive hyphens; matches folder | Same, **plus** no XML tags and no reserved words (`anthropic`, `claude`) |
| **`description` rules** | 1–1024 chars, non-empty | Same, **plus** no XML tags; must be **third person** (injected into system prompt) |
| **Naming style** | Mechanical only — no verb/gerund/noun preference | Prefers **gerund** (`hardening-scripts`) as house style — advisory, not enforced |
| **Optional frontmatter** | `license`, `compatibility`, `metadata`, `allowed-tools` (experimental) | Same set; `allowed-tools` is a first-class Claude feature (gated by workspace trust) |
| **Progressive disclosure** | Metadata → `SKILL.md` (<500 lines / ~5k tokens) → resources on demand | Same model; same limits |
| **Optional dirs** | `scripts/`, `references/`, `assets/` | Same |
| **Validation** | `skills-ref validate ./skill` | Uses standard validation + the `skill-creator` plugin for eval loops |
| **Discovery** | Client-defined | `~/.claude/skills/` (personal), `.claude/skills/` (project), plugin `skills/`; nested dirs; symlinks; live reload |
| **Invocation** | Client-defined | Auto-load on description match, or `/skill-name`; custom commands merged into skills |
| **Path substitutions** | Not specified | `${CLAUDE_SKILL_DIR}`, `${CLAUDE_PROJECT_DIR}` in body and `allowed-tools` |
| **Runtime / packages** | Client-dependent | claude.ai installs from npm/PyPI; **Claude API has no network access** |

## What's genuinely shared (the portable contract)

If you stick to these, a skill is portable across every skills-compatible client:

- The folder + `SKILL.md` shape, and the `name`/`description` required fields.
- The mechanical `name` charset rules and the ≤1024-char `description`.
- Progressive disclosure and the `scripts/` / `references/` / `assets/` layout.
- Relative, one-level-deep file references.

## What's Claude-only (won't travel)

These are real, useful features — just understand they don't port:

- **Invocation control** — frontmatter deciding whether *you* (`/name`) or Claude auto-invokes a skill.
- **Subagent execution** — running a skill in a subagent.
- **Dynamic context injection** — bash/`${...}` substitutions that inject context at load time.
- **Discovery + trust model** — the `~/.claude` vs `.claude` locations, nested-dir loading, symlinks, and the workspace-trust gate on `allowed-tools`.
- **Naming preference** — gerund form is Anthropic style guidance, absent from the standard.

Non-Claude clients typically **ignore unknown frontmatter and Claude-specific syntax**, so a Claude-flavored skill still *loads* elsewhere — it just won't exhibit the extension behaviors. Portability degrades gracefully; it doesn't break.

## Practical takeaway for this repo

- Keep each `SKILL.md` valid against the **open standard** so the skills stay portable.
- Adopt Claude's advisory conventions where they cost nothing and improve quality — **gerund names**, third-person descriptions, forward-slash paths.
- Only reach for a **Claude-only extension** when the added behavior is worth giving up portability, and note it in that skill when you do.

## Sources

- [Agent Skills overview](https://agentskills.io) · [specification](https://agentskills.io/specification)
- [Extend Claude with skills (Claude Code)](https://code.claude.com/docs/en/skills) — "Claude Code skills follow the Agent Skills open standard … Claude Code extends the standard with … invocation control, subagent execution, and dynamic context injection."
- [Skill authoring best practices (platform)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
