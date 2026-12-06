# Conservative — Minimize Changes

Use this constraint set when stability is the priority. Appropriate for
mature codebases, pre-release periods, or when the team lacks bandwidth
for broad review.

## Constraints

- Keep all interface changes to a bare minimum. Prefer no public API changes.
  If a signature must change, maintain backward compatibility through
  overloads or default parameters.
- As far as possible, only implement the desired behavior change without
  altering any other existing behavior. Avoid opportunistic refactoring.
- Prefer the smallest diff that correctly solves the problem. Fewer changed
  files and fewer changed lines are better, all else being equal.
- Do not introduce new external dependencies.
- If a solution requires touching code outside the immediate problem area,
  flag this prominently in the risk assessment.
- Prefer solutions that can be reviewed in a single pass without requiring
  the reviewer to understand changes across multiple subsystems.
