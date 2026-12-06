# Platform-Specific Notes

This skill is designed to be platform-agnostic. The core workflow in SKILL.md
works on any Agent Skills-compatible platform. This document describes how to
take advantage of platform-specific features when available.

## Claude Code with Agent Teams

When running in Claude Code with agent teams enabled
(`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` or equivalent current flag), the
orchestrator can delegate analysis phases to specialized subagents instead
of performing them inline.

### Delegation mapping

| Workflow phase              | Subagent role          | Delegation prompt summary                              |
|-----------------------------|------------------------|--------------------------------------------------------|
| Phase 3: Codebase recon     | codebase-analyst       | Analyze structure, dependencies, and blast radius for the described ticket. Report entry points, upstream/downstream deps, and architectural patterns. |
| Phase 5: Risk assessment    | risk-assessor          | Evaluate the provided solutions against complexity, regression risk, test impact, interface churn, deployment risk, and constraint fit. |
| Phase 3: API surface        | interface-analyst      | Catalog public interfaces in the affected area, classify stability, and assess each solution's interface impact. |

### How to delegate

When agent teams are available, dispatch subagent tasks using the platform's
delegation mechanism. Provide each subagent with:

1. The original ticket / problem statement
2. The active constraint set
3. The specific analysis request (use the procedures in
   `references/analysis-phases.md` as the subagent's instructions)
4. Any codebase context already gathered

Synthesize subagent results into the unified output formats described in
`references/analysis-phases.md`. The orchestrator is responsible for
coherence — subagents may produce overlapping or inconsistent findings that
need reconciliation.

### Graceful fallback

If delegation fails or is unavailable, perform all analysis inline. The
procedures in `references/analysis-phases.md` are written to work both as
subagent instructions and as direct procedures for the orchestrator.

## GitHub Copilot

### Skill discovery

Place the skill in one of:
- `.github/skills/solution-planner/` (repo-level, shared via git)
- User-level skills directory (configured via `chat.agentSkillsLocations`)

### Fleet mode (/fleet)

If Copilot's fleet mode is available, it can be used similarly to Claude
Code's agent teams for parallel analysis. Map the same delegation roles
described above. Fleet agents receive their instructions through the task
description — include the relevant section from `references/analysis-phases.md`
in each fleet task.

### Limitations

- Copilot's implicit skill activation depends heavily on the `description`
  field. Ensure the description keywords match how users phrase requests in
  Copilot's chat.
- File reading capabilities may differ. If the agent cannot read constraint
  files directly, instruct the user to paste constraint content into the
  conversation.

## Google Gemini (in IDE)

### Skill discovery

Gemini's skill/instruction support varies by integration. If using an IDE
integration that supports Agent Skills format, place the skill in the
documented skill directory. If not, the SKILL.md content can be adapted
into Gemini's custom instruction format.

### Limitations

- Gemini may not support the full progressive disclosure model. If reference
  files cannot be loaded on demand, consolidate critical content from
  `references/analysis-phases.md` into the main SKILL.md.
- Agent delegation (subagent dispatch) may not be available. The inline
  procedural fallback is the primary execution path.

## General portability notes

### What's portable

- The entire constraint system (file format, tiers, precedence rules)
- The workflow phases and their sequencing
- Output formats (reconnaissance summary, comparison matrix, diff format)
- Constraint templates in `assets/`

### What varies by platform

- Skill discovery paths (where to place the skill directory)
- Agent delegation mechanisms (agent teams, fleet, or none)
- File system access patterns (some platforms restrict file reading)
- User-level skill installation paths (for global constraints)

### Minimum viable platform

On a platform with no agent delegation and limited file access, the skill
still works: the orchestrator performs all analysis inline, and constraints
are provided by the user in conversation rather than loaded from files. The
workflow quality is the same; only the automation around constraint loading
and parallel analysis is reduced.
