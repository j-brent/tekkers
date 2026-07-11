# docs — reference material for writing skills

Background reading for authoring the skills in this repo. Summaries of the two primary sources plus a distilled cheat sheet. Captured **July 2026**; skill conventions move, so treat dates as freshness markers and check the linked originals when in doubt.

| File | What's in it |
|------|--------------|
| [agent-skills-standard.md](agent-skills-standard.md) | The open **Agent Skills** standard from [agentskills.io](https://agentskills.io) — format spec (frontmatter fields, limits) and the standard's best-practices guidance. |
| [claude-skills.md](claude-skills.md) | Anthropic's official docs — [skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) and [Claude Code specifics](https://code.claude.com/docs/en/skills) (where skills live, how they're invoked). |
| [standard-vs-claude.md](standard-vs-claude.md) | How the open standard and Claude's implementation relate — the portable core vs. Claude-only extensions, side by side. |
| [authoring-cheatsheet.md](authoring-cheatsheet.md) | One-page distillation: the rules that matter, the pre-ship checklist, and other useful guidance found in July 2026. |

## The short version

- A skill is a folder with a `SKILL.md` (YAML frontmatter + Markdown body). Everything else is optional.
- Only `name` and `description` load at startup. The body loads when the skill activates; other files load only when the body tells the agent to read them. This is **progressive disclosure** — spend the startup budget wisely.
- The `description` is the whole ballgame for discovery: third person, says *what it does* and *when to use it*, packed with the words a user would actually say.
- Keep `SKILL.md` under ~500 lines / 5,000 tokens. Push detail into `references/`, scripts into `scripts/`, templates into `assets/`.
- Add only what the model doesn't already know. Cut anything a capable agent gets right on its own.
