# Skill authoring cheat sheet

One page. Distilled from [agent-skills-standard.md](agent-skills-standard.md), [claude-skills.md](claude-skills.md), and community guidance current July 2026. When two sources disagree, the [official Anthropic docs](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) win for anything Claude-specific.

## The rules that actually gate quality

1. **The description is the product.** It's the only text seen at selection time. Third person, ≤1024 chars, says *what it does* + *when to use it* + the exact words a user would type. Vague description = skill never fires.
2. **Keep `SKILL.md` lean.** Under 500 lines / ~5,000 tokens. It's a table of contents, not the manual.
3. **Add only what the model lacks.** If a capable agent gets it right without the line, delete the line.
4. **Progressive disclosure is the whole design.** Detail → `references/`, code → `scripts/`, templates → `assets/`. And **say when to load each** ("read `references/api-errors.md` if the API returns non-200"), not a bare "see references/".
5. **Match specificity to fragility.** Freedom + *why* for open tasks; exact commands for fragile ones.
6. **One default, not a menu.** Pick the tool; mention alternates in a clause.
7. **Ground it in real expertise.** Extract from a task you actually did (or your runbooks/schemas/fix history), then refine against real execution traces.

## Hard constraints

- **`name`**: lowercase `a-z`/`0-9`/`-`, ≤64 chars, no leading/trailing or consecutive hyphens, **matches the folder name**. Claude adds: no XML tags, no reserved words (`anthropic`, `claude`).
- **`description`**: 1–1024 chars, non-empty, no XML tags.
- **File refs**: relative paths, one level deep, **forward slashes even on Windows**.
- **This repo's convention**: kebab-case **gerund form** (verb + -ing) folder = skill id = frontmatter `name`.

## Do

- Put a **Gotchas** section in `SKILL.md` for environment facts that defy assumptions — the agent must see them before hitting the situation.
- Give **templates** for required output formats and **checklists** for multi-step workflows.
- Build **validation loops** (do → validate → fix → repeat) and **plan-validate-execute** for batch/destructive work.
- In scripts: handle errors instead of punting; justify every constant; state whether the agent should *run* or *read* the file.
- Write **≥3 evaluations first**, then just enough instruction to pass them. Test across the models you'll actually use.

## Don't

- Don't explain what the model already knows (what a PDF is, how HTTP works).
- Don't bake in **time-sensitive info** — use a collapsed "Old patterns" section.
- Don't offer 4 equivalent options with no default.
- Don't nest references (A→B→C); don't use Windows backslash paths.
- Don't ship **README.md / CHANGELOG.md inside a skill folder**, redundant logic the agent already handles, or general library code — community guidance flags all three as context bloat.
- Don't assume packages are installed; the Claude **API has no network access**.

## Pre-ship checklist

- [ ] Description: third person, what + when, real trigger words, ≤1024 chars
- [ ] `SKILL.md` body < 500 lines; detail split out; references one level deep
- [ ] Only non-obvious content remains; consistent terminology; concrete examples
- [ ] Gotchas / workflow / validation patterns applied where they fit
- [ ] Scripts: explicit error handling, documented constants, forward-slash paths, deps listed
- [ ] No time-sensitive statements
- [ ] ≥3 evaluations run; tested on real tasks and across target models
- [ ] `name` == folder name; passes `skills-ref validate ./skill` if available

## Other guidance surveyed (July 2026)

Third-party write-ups converge on the same core (trigger-optimized descriptions, <500-line `SKILL.md`, just-in-time file loading, no doc files inside skills). Useful ones:

- [agentskills.io best practices](https://agentskills.io/skill-creation/best-practices) and [specification](https://agentskills.io/specification) — canonical.
- [Anthropic skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) — canonical.
- [mgechev/skills-best-practices](https://github.com/mgechev/skills-best-practices) — writing + LLM-validating skills, lean context.
- [Phil Schmid — 8 Tips for Writing Agent Skills](https://www.philschmid.de/agent-skills-tips).
- [The SKILL.md Pattern (Bibek Poudel)](https://bibek-poudel.medium.com/the-skill-md-pattern-how-to-write-ai-agent-skills-that-actually-work-72a3169dd7ee).
- [Agent Skills Guide 2026 (Termdock)](https://www.termdock.com/en/blog/agent-skills-guide) — includes sharing/security.
