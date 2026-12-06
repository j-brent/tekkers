# Progressive Refactor — Improve While Solving

Use this constraint set for brownfield projects that are actively improving
their codebase. The team has recognized suboptimal past decisions and wants
to move toward better patterns incrementally, using each ticket as an
opportunity.

## Constraints

- Feel free to update interfaces as much as necessary to implement this
  change, progressively moving toward the project's desired best practices.
- When touching code that uses known anti-patterns or outdated conventions,
  improve it as part of the change — but only within the blast radius of the
  ticket. Do not go on refactoring expeditions beyond what the ticket touches.
- Prefer solutions that leave the affected area in a better state than they
  found it, even if a narrower fix would also solve the problem.
- New code must follow current project conventions, not legacy patterns —
  even if surrounding code uses the legacy style.
- Document any architectural alignment decisions in the solution rationale
  so reviewers understand the intent behind broader changes.
- Balance improvement ambition with review burden. If a refactoring change
  makes the diff significantly harder to review, consider splitting it into
  a preparatory refactor ticket and the actual fix.
