# Anthropic's official skills docs

Summary of Anthropic's two relevant docs, captured July 2026:

- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) (platform docs)
- [Extend Claude with skills](https://code.claude.com/docs/en/skills) (Claude Code)

Claude Code follows the open [Agent Skills](https://agentskills.io) standard (see [agent-skills-standard.md](agent-skills-standard.md)) and extends it with invocation control, subagent execution, and dynamic context injection.

---

## Part 1 — Authoring best practices

### Concise is key

The context window is a public good — a loaded `SKILL.md` competes with the system prompt, conversation history, and other skills. **Default assumption: the model is already very smart.** Only add what it doesn't already know. For each piece, ask: "Does the agent really need this? Can I assume it knows this? Does this paragraph justify its token cost?" Don't explain what a PDF is or how HTTP works.

### Degrees of freedom — match specificity to fragility

- **High freedom** (prose instructions): multiple valid approaches, context-dependent decisions. *Analogy: open field — give direction, trust the agent.*
- **Medium freedom** (pseudocode / parameterized scripts): a preferred pattern with acceptable variation.
- **Low freedom** (exact scripts, few params): fragile, consistency-critical, must run in sequence. *Analogy: narrow bridge with cliffs — exact guardrails.* ("Run exactly this script. Do not modify the command.")

Most skills mix all three — calibrate each part independently.

### Naming

`name` must be lowercase letters/numbers/hyphens, ≤64 chars, **no XML tags**, and **no reserved words** (`anthropic`, `claude`). Prefer **gerund form** (verb+ing): `processing-pdfs`, `analyzing-spreadsheets`. Noun phrases (`pdf-processing`) and action forms (`process-pdfs`) are acceptable. Avoid vague names (`helper`, `utils`, `tools`, `data`).

> Note: this repo adopts the docs' preferred **gerund form** (e.g. `hardening-scripts`) as its prevailing naming convention.

### Descriptions

`description`: non-empty, ≤1024 chars, no XML tags. **Always third person** — it's injected into the system prompt, and mixed point-of-view hurts discovery.

- Good: `Processes Excel files and generates reports`
- Avoid: `I can help you...` / `You can use this to...`

Include **both** what the skill does and specific triggers for when to use it. This one field decides selection among 100+ skills.

### Progressive disclosure patterns

Keep `SKILL.md` **under 500 lines**; split when approaching it. `SKILL.md` is a table of contents pointing to detail.

- **Pattern 1 — high-level guide + references:** quick start inline, "See `FORMS.md` / `REFERENCE.md` / `EXAMPLES.md`" for the rest.
- **Pattern 2 — domain organization:** `reference/finance.md`, `reference/sales.md`… so a sales question never loads finance context.
- **Pattern 3 — conditional details:** show basic content, link advanced ("For tracked changes: see `REDLINING.md`").

**Keep references one level deep** from `SKILL.md` (nested chains get partially read). For reference files >100 lines, add a **table of contents** at the top so a partial read still reveals the full scope.

### Content guidelines

- **No time-sensitive info** ("before August 2025, use..."). Put superseded guidance in a collapsed "Old patterns" section instead.
- **Consistent terminology** — pick one term (always "field", always "extract") and stick to it.

### Workflows & feedback loops

Break complex tasks into sequential steps; give a copy-able checklist for the agent to track. Implement **validator → fix → repeat** loops (the "validator" can be a script *or* a reference doc the agent checks against).

### Evaluation & iteration

- **Build evaluations first**, before extensive docs: run the agent on real tasks *without* the skill, document failures, write ~3 scenarios, baseline, then write minimal instructions to close the gap.
- **Claude A / Claude B loop:** use one instance to author/refine the skill, a fresh instance to test it on real tasks, then bring observations back. Watch how the test agent navigates: unexpected read order, missed references, ignored files (maybe unnecessary), or a file read every run (maybe promote it into `SKILL.md`).
- **Test with every model you'll use** (Haiku / Sonnet / Opus) — what Opus handles tersely, Haiku may need spelled out.

### Anti-patterns

- **No Windows paths** — always forward slashes (`scripts/helper.py`), even on Windows.
- **No menus** — give a default with an escape hatch, not "you can use A, or B, or C, or...".

### Skills with executable code

- **Solve, don't punt** — scripts should handle `FileNotFoundError`/`PermissionError` etc., not fail and leave it to the agent.
- **No voodoo constants** — justify every magic number in a comment (`REQUEST_TIMEOUT = 30 # slow connections`).
- **Prefer bundled scripts** for deterministic ops — more reliable, token-saving, consistent.
- **State execution intent** — "Run `analyze_form.py`" (execute) vs. "See `analyze_form.py` for the algorithm" (read).
- **Don't assume packages are installed** — list deps; `claude.ai` can install from npm/PyPI, but the **Claude API has no network access / no runtime install**.
- **MCP tools need fully-qualified names** — `ServerName:tool_name` (e.g. `GitHub:create_issue`).

### Pre-ship checklist (condensed from the docs)

- Description is specific, third person, says what + when, includes key terms.
- `SKILL.md` body < 500 lines; extra detail in separate files; references one level deep.
- No time-sensitive info; consistent terminology; concrete examples.
- Scripts solve rather than punt; explicit error handling; no voodoo constants; forward-slash paths; deps listed.
- ≥3 evaluations; tested with Haiku/Sonnet/Opus and on real usage.

---

## Part 2 — Claude Code specifics

### Where skills live

| Type | Location | Available in |
|------|----------|--------------|
| Personal | `~/.claude/skills/<skill-name>/SKILL.md` | All your projects |
| Project | `.claude/skills/<skill-name>/SKILL.md` | That project only |
| Plugin | `<plugin>/skills/<skill-name>/SKILL.md` | Wherever the plugin is enabled |

The command you type comes from **where the file lives** (the directory name), not the frontmatter `name` — `.claude/skills/deploy-staging/SKILL.md` → `/deploy-staging`. (`name` sets the display label. The one exception is a plugin-root `SKILL.md`, where `name` does set the command.)

- **Nested skills:** `.claude/skills/` directories below the working dir also load when the agent touches files there. On a name clash, both stay available; type the qualified `/apps/web:deploy` for the nested one.
- **Symlinks:** a skill entry can be a symlink to a directory elsewhere on disk — Claude Code follows it. (This is how you'd wire a repo like this one into `~/.claude/skills/`.)
- **Live reload:** adding/editing/removing a skill under a watched skills dir takes effect within the session. Creating a brand-new top-level skills directory needs a restart.

### Invoking

Claude loads a skill automatically when the task matches its description, or you invoke it directly with `/skill-name`. Custom commands have merged into skills: `.claude/commands/deploy.md` and `.claude/skills/deploy/SKILL.md` both create `/deploy`.

### Trust & tooling

- Project skills' `allowed-tools` take effect only after you accept the workspace trust dialog — review project skills before trusting a repo, since a skill can grant itself broad tool access.
- `${CLAUDE_SKILL_DIR}` and `${CLAUDE_PROJECT_DIR}` substitutions let a skill reference its own bundled scripts regardless of where it's installed.
- The official **`skill-creator` plugin** (`/plugin install skill-creator@claude-plugins-official`) automates the evaluate/iterate loop inside Claude Code.

## Sources

- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- [Extend Claude with skills (Claude Code)](https://code.claude.com/docs/en/skills)
- [Agent Skills overview (platform)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
