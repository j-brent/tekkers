# The Agent Skills standard (agentskills.io)

Summary of the open **Agent Skills** format as documented at [agentskills.io](https://agentskills.io). Captured July 2026.

## What it is

Agent Skills is a lightweight, open format for extending an AI agent with specialized knowledge and workflows. The format was created by Anthropic, released as an open standard, and adopted across a wide range of agent products (Claude Code, Cursor, Gemini CLI, Copilot, OpenCode, Goose, Codex, and many more). Build a skill once; run it in any skills-compatible client.

A skill is a **folder** containing at least a `SKILL.md` file. It can also bundle scripts, reference docs, templates, and other resources.

```
skill-name/
├── SKILL.md          # Required: metadata + instructions
├── scripts/          # Optional: executable code
├── references/       # Optional: documentation loaded on demand
├── assets/           # Optional: templates, resources
└── ...
```

## Progressive disclosure

Agents load skills in three stages, pulling in detail only as a task needs it:

1. **Discovery** (~100 tokens) — at startup, only each skill's `name` + `description` load, just enough to know when it's relevant.
2. **Activation** (< 5,000 tokens recommended) — when a task matches the description, the full `SKILL.md` body loads.
3. **Execution** (as needed) — files in `scripts/`, `references/`, `assets/` load only when the instructions call for them.

Keep `SKILL.md` **under 500 lines**. Move detailed material into separate files and tell the agent *when* to read each one.

## `SKILL.md` frontmatter — the spec

YAML frontmatter, then a Markdown body.

| Field | Required | Constraints |
|-------|----------|-------------|
| `name` | **Yes** | Max 64 chars. Lowercase letters, numbers, hyphens only. No leading/trailing hyphen, no consecutive hyphens (`--`). Must match the parent directory name. |
| `description` | **Yes** | 1–1024 chars, non-empty. What the skill does **and** when to use it. Include the keywords a user would say. |
| `license` | No | License name, or a reference to a bundled license file. |
| `compatibility` | No | Max 500 chars. Environment requirements (target product, system packages, network, runtime). Most skills omit it. |
| `metadata` | No | Arbitrary string→string map for client-specific extras. Use reasonably unique keys to avoid collisions. |
| `allowed-tools` | No | Space-separated list of pre-approved tools (e.g. `Bash(git:*) Bash(jq:*) Read`). **Experimental**; support varies by client. |

Minimal:

```yaml
---
name: skill-name
description: A description of what this skill does and when to use it.
---
```

### `description` — good vs. poor

```yaml
# Good — what + when + keywords
description: Extracts text and tables from PDF files, fills PDF forms, and merges
  multiple PDFs. Use when working with PDF documents or when the user mentions PDFs,
  forms, or document extraction.

# Poor
description: Helps with PDFs.
```

## Body content

No format restrictions — write whatever helps the agent. Recommended: step-by-step instructions, input/output examples, common edge cases. The whole body loads on activation, so split long content into referenced files.

## The optional directories

- **`scripts/`** — executable code the agent runs. Self-contained or with documented deps; helpful error messages; graceful edge-case handling. Python / Bash / JS are common (client-dependent).
- **`references/`** — docs the agent reads on demand (`REFERENCE.md`, domain files like `finance.md`). Keep each file focused; smaller files = less context burned.
- **`assets/`** — static resources: templates, images, data files, schemas.

## File references

Use **relative paths from the skill root**, and keep references **one level deep** — avoid nested reference chains (file A → file B → file C), because agents may only partially read files reached through nesting.

## Best-practices guidance (from the standard)

- **Start from real expertise.** Don't ask an LLM to invent a skill from general knowledge — it yields vague procedures ("handle errors appropriately"). Extract from a real task you completed with an agent, or synthesize from your own runbooks, schemas, code-review comments, and fix history.
- **Refine with real execution.** Run the skill on real tasks, feed *all* results (not just failures) back in. Read execution traces, not just final outputs — wasted steps usually mean vague instructions, inapplicable instructions the agent followed anyway, or too many options with no default.
- **Spend context wisely.** Add what the agent lacks; omit what it knows. For each line ask: "Would the agent get this wrong without it?" If no, cut it.
- **Design coherent units.** Scope a skill like a function — one coherent job that composes with others. Too narrow forces many skills to co-load; too broad is hard to trigger precisely.
- **Aim for moderate detail.** Concise stepwise guidance with a working example beats exhaustive documentation.
- **Match specificity to fragility.** Give freedom where many approaches work (explain *why*); be prescriptive where operations are fragile or order matters ("run exactly this").
- **Provide defaults, not menus.** Pick one tool, mention alternatives briefly.
- **Favor procedures over declarations.** Teach *how to approach* a class of problems, not the answer to one instance.

### High-value patterns

- **Gotchas section** — environment-specific facts that defy assumptions (soft-deletes, id renamed across services, a `/health` endpoint that lies). Keep these in `SKILL.md` so the agent sees them *before* hitting the situation. When you correct an agent mistake, add it here.
- **Templates** for required output formats — agents pattern-match structure better than prose.
- **Checklists** for multi-step workflows with dependencies or validation gates.
- **Validation loops** — do work → run validator → fix → repeat until it passes.
- **Plan-validate-execute** for batch/destructive ops — write a structured plan, validate against a source of truth, then execute.
- **Bundle reusable scripts** — if the agent reinvents the same logic every run, write it once in `scripts/`.

## Validation tooling

The standard ships a reference validator:

```bash
skills-ref validate ./my-skill
```

It checks frontmatter validity and naming conventions. Repo: `github.com/agentskills/agentskills`.

## Sources

- [Agent Skills overview](https://agentskills.io)
- [Specification](https://agentskills.io/specification)
- [Best practices for skill creators](https://agentskills.io/skill-creation/best-practices)
