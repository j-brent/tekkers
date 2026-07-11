# tekkers

A collection of [agent skills](https://docs.claude.com/en/docs/claude-code/skills) — reusable capabilities the agent can load on demand.

## Layout

```
tekkers/
├── README.md
└── skills/
    ├── _template/            # copy this to start a new skill
    │   └── SKILL.md
    └── harden-script/        # one folder per skill (name = folder = kebab-case verb)
        ├── SKILL.md
        └── reference.md
```

Each skill is a folder under `skills/`. The folder name is the skill's id and must match the `name` in its `SKILL.md` frontmatter. Any supporting files (reference docs, scripts, data) live in the same folder and are referenced with relative paths.

## Anatomy of a skill

Every skill has a `SKILL.md` that opens with YAML frontmatter:

```yaml
---
name: harden-script
description: One sentence on what it does, then a "Use when…" clause, then optional trigger phrases.
metadata:
  author: br
  version: "1.0"
---
```

- **`name`** — kebab-case id, identical to the folder name. Prefer a verb phrase (`harden-script`, not `script-hardening`) — skills are actions.
- **`description`** — the only text the agent sees when deciding whether to load the skill. Make it specific and use the words a user would actually say. Include a `Use when…` clause and, where helpful, `Trigger phrases include …`.
- **body** — the instructions, reference material, or process the agent follows once the skill is loaded.

## Adding a skill

1. Copy `skills/_template/` to `skills/<your-skill-name>/`.
2. Set `name` in the frontmatter to match the folder.
3. Write a sharp `description` — this is what gets the skill picked up.
4. Fill in the body.

## Skills

| Skill | What it does |
|-------|--------------|
| [harden-script](skills/harden-script/SKILL.md) | Write shell and Python scripts that don't fail — prevent common breakage, fail loudly when unavoidable, structure for composability. |
