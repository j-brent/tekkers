# Constraint System Reference

## What constraints are

Constraints are textual rules that scope the solution space. They tell the
planner what kinds of solutions are acceptable, preferred, or forbidden. They
are guidance for solution generation, not machine-validated assertions.

Examples:
- "Maintain backward compatibility on all public APIs"
- "Keep interface changes to a bare minimum"
- "Feel free to restructure the interface, progressively moving toward our
  target architecture documented in ARCHITECTURE.md"
- "No new external dependencies"
- "Solution must be deployable without downtime"

## Constraint tiers and precedence

Constraints merge across four tiers. All constraints apply unless they
conflict, in which case the more specific tier wins.

```
Precedence (highest to lowest):
  1. Per-ticket ad-hoc    — specified in this conversation
  2. User-specific        — user-constraints/ (gitignored)
  3. Repo-level shared    — constraints/ (committed)
  4. Global defaults      — user-level skill directory constraints/
```

**Conflict resolution:** When two constraints from different tiers contradict,
the higher-precedence tier wins. Always inform the user when a conflict is
detected and which constraint takes precedence:

```
Constraint conflict detected:
  [repo] "Maintain backward compatibility on all public APIs"
  [ad-hoc] "Breaking the Widget interface is acceptable for this ticket"
  → Ad-hoc constraint takes precedence for this ticket.
```

## Storage locations

### Repo-level shared constraints

```
<skill-directory>/constraints/
```

Committed to version control. Shared with the entire team. These define the
team's agreed-upon rules for how solutions should be shaped in this codebase.

File format: One or more markdown files. Each file represents a coherent set
of constraints. The filename should be descriptive.

Example: `constraints/api-stability.md`
```markdown
# API Stability Constraints

- All public API methods must maintain their existing signatures.
- New optional parameters are acceptable; removing or reordering existing
  parameters is not.
- Deprecation is preferred over removal. Mark deprecated methods with
  appropriate annotations and document the migration path.
```

### User-specific constraints

```
<skill-directory>/user-constraints/
```

**Must be gitignored.** These are personal preferences that should not be
imposed on teammates. Add to `.gitignore`:

```
user-constraints/
```

Same file format as repo-level constraints. These typically capture personal
working style preferences:

Example: `user-constraints/my-preferences.md`
```markdown
# My Preferences

- Prefer minimal-change solutions when risk is comparable.
- When presenting diffs, include 5 lines of context above and below.
- Always highlight if a solution would require changes to the build system.
```

### Global defaults

Located in the user-level skill installation directory. Path varies by
platform:
- Claude Code: `~/.claude/skills/solution-planner/constraints/`
- Copilot: `~/.copilot/skills/solution-planner/constraints/` (or configured
  via `chat.agentSkillsLocations`)
- Other platforms: consult platform documentation for user-level skill paths

Global defaults apply across all repositories unless overridden.

### Per-ticket ad-hoc

Not stored. Specified by the user during the conversation. These live only
for the duration of the interaction.

## Constraint templates

Pre-built constraint sets are available in `assets/constraint-templates/`.
To activate a template for a repo, copy it into `constraints/`:

```bash
cp assets/constraint-templates/conservative.md constraints/
```

The copied file becomes an independent repo-level constraint file. Editing
it does not affect the original template.

Available templates:
- `conservative.md` — minimize changes, preserve existing behavior
- `progressive-refactor.md` — improve design while solving the ticket
- `interface-frozen.md` — no public API changes whatsoever

## Interactive constraint definition

When the user asks for help defining constraints, or when no constraints are
found, adapt your approach based on context:

### Approach 1: Propose from repo analysis
When you've already completed codebase reconnaissance and can observe patterns:

> "Based on the codebase, I notice:
> - There's a well-defined public API layer in `src/api/`
> - The test coverage is concentrated on integration tests
> - There are several TODO comments referencing a planned refactor
>
> Would constraints like these make sense?
> 1. Protect the public API surface in `src/api/`
> 2. Ensure solutions are testable via integration tests
> 3. Align with the planned refactor direction where possible"

### Approach 2: Targeted questions
When you need to understand the user's priorities:

- "How important is backward compatibility for this area of the code?"
- "Is this codebase in maintenance mode, or actively evolving?"
- "Are there architectural patterns the team is trying to move toward or
  away from?"
- "Are there deployment constraints — feature flags, migration windows,
  rollback requirements?"

### Approach 3: Category menu
When the user wants to browse common constraint types:

```
Common constraint categories:
  1. Interface stability — control changes to public APIs and contracts
  2. Scope control — limit the breadth of changes
  3. Architecture alignment — steer toward or away from patterns
  4. Deployment — requirements for how changes ship
  5. Testing — requirements for test coverage or strategy
  6. Dependencies — rules about external libraries

Which categories are relevant for this repo?
```

Choose the approach that fits the conversation. When the user is new to the
skill, Approach 3 gives the most structure. When you know the codebase,
Approach 1 is more efficient. When the user has strong opinions but hasn't
articulated them as constraints, Approach 2 draws them out.
