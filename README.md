# tekkers

A **personal** collection of [agent skills](https://docs.claude.com/en/docs/claude-code/skills) — reusable capabilities the agent can load on demand. Built for my own use; anyone's welcome to them, but they're not designed for wide use and come as-is.

The skills here aim to follow the conventions and best practices catalogued at [agentskills.io](https://agentskills.io). Summaries of those conventions and a distilled authoring cheat sheet live in [`docs/`](docs/).

## Using these skills

> **TODO:** Document how to install and load these skills — where a skill folder must live for Claude Code to discover it (`~/.claude/skills/`, a project's `.claude/skills/`, etc.) and whether to copy or symlink this repo.

## Layout

```
tekkers/
├── README.md
├── docs/                      # reference material for writing skills
├── site/                      # GitHub Pages demo site
├── .claude-plugin/
│   └── marketplace.json       # lists the plugins below
├── skills/                    # standalone skills, one folder per skill
│   ├── _template/             # copy this to start a new skill
│   └── hardening-scripts/     # folder name == frontmatter name
│       ├── SKILL.md
│       └── reference.md
└── plugins/                   # bundles of related skills
    └── <plugin>/
        ├── .claude-plugin/plugin.json
        └── skills/<skill>/SKILL.md
```

Each skill is a folder containing a `SKILL.md`. The folder name is the skill's id and must match the `name` in its frontmatter. Supporting files (reference docs, scripts, data) live in the same folder and are referenced with relative paths. Skills inside a plugin reference their siblings as `../<skill>/`.

## Plugins

Plugin skills are namespaced by the plugin name, for example `/tufte:tufte-evaluate`.

- **`dev-team`** — 19 role skills (`architect`, `auditor`, `backend-developer`, `code-reviewer`, `database-developer`, `dependency-manager`, `devops-engineer`, `frontend-developer`, `infrastructure-developer`, `mobile-developer`, `project-manager`, `qa-tester`, `release-manager`, `security-analyst`, `strategic-advisor`, `tech-lead`, `technical-writer`, `test-engineer`, `ux-designer`) plus `continuous-learning`, `review-knowledge` and `knowledge-base`. Learnings are written to the installed project's `.claude/learnings/`, not to the plugin.
- **`tufte`** — `tufte-build`, `tufte-chartjunk`, `tufte-evaluate`, `tufte-explain`, `tufte-rewrite`, backed by `tufte-knowledge`.
- **`writing`** — `analyze-audience`, `ask-about`, `explain-principle`, `proofread`, `request-skill`, `rewrite`, `summarize-knowledge`, `write`, `writing-assistant`, backed by `writing-knowledge`.

## Standalone skills

**Testing** — `myers-test-critic`, `myers-test-designer`

**Scripting** — `hardening-scripts`

**Visualization and design** — `graph-viz`, `br-semantic-designer`, `book-summary-infographic`

**Analysis and planning** — `br-solution-conductor`

**C++ dependencies** — `cve-research`, `dep-and-branch-map`

**Utilities** — `br-image-processing`, `br-windows-screenshot`, `br-prime`

**Writing for humans** — `onw-write-for-humans`, `onw-interrogate-draft`, `onw-pick-the-shape`

## Demo site

GitHub Pages serves [`site/`](site/) at <https://j-brent.github.io/tekkers/>. It includes the [ONW rewrite examples](https://j-brent.github.io/tekkers/onw-examples/), which show the `onw-` skills at work on real agent messages. The workflow in `.github/workflows/pages.yml` copies `skills/onw-*/` next to that page so its rule links open the current skill files.

## Anatomy of a skill

Every skill has a `SKILL.md` that opens with YAML frontmatter:

```yaml
---
name: hardening-scripts
description: …
metadata:
  author: br
  version: "1.0"
---
```

- **`name`** — kebab-case id, identical to the folder name. **The prevailing convention in this repo is gerund form** (verb + -ing): `hardening-scripts`, `analyzing-spreadsheets` — the name reads as the capability the skill provides. This follows Anthropic's recommended house style; the open standard only requires lowercase letters, numbers, and hyphens.
- **`description`** — the only text the agent sees when deciding whether to load the skill. Make it specific and use the words a user would actually say. Include a `Use when…` clause and, where helpful, `Trigger phrases include …`.
- **body** — the instructions, reference material, or process the agent follows once the skill is loaded.

## Adding a skill

1. Copy `skills/_template/` to `skills/<your-skill-name>/`.
2. Set `name` in the frontmatter to match the folder.
3. Write a sharp `description` — this is what gets the skill picked up.
4. Fill in the body.

## A note on conventions

The structure and best practices for skills are still evolving — frontmatter fields, discovery rules, and recommended formats change over time. Treat the format shown here as a snapshot, not a fixed standard. Check [agentskills.io](https://agentskills.io) and the [official skills docs](https://docs.claude.com/en/docs/claude-code/skills) periodically — [`docs/`](docs/) captures both as of July 2026 — and when conventions shift, update `_template/` first so every new skill inherits the current form.
