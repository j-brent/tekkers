# Interface Frozen — No Public API Changes

Use this constraint set when the public API surface is locked. Typical
scenarios: published SDK with external consumers, pre-release API freeze,
contractual interface obligations, or shared libraries consumed by multiple
teams with independent release cycles.

## Constraints

- No changes to public API signatures whatsoever. No new parameters, no
  removed parameters, no type changes, no renamed methods.
- No changes to the observable behavior of existing public API methods
  beyond what the ticket explicitly requires. If the ticket requires a
  behavior change, document the exact before/after behavior contract.
- New internal methods and classes are acceptable. Private/internal
  refactoring is unconstrained as long as the public surface is unchanged.
- If a solution genuinely cannot be implemented without an API change,
  do not silently drop the solution. Present it with a clear "CONSTRAINT
  VIOLATION" flag and explain exactly which API element would need to
  change and why, so the user can make an informed decision about whether
  to relax the constraint.
- Semantic changes (same signature, different behavior) are treated as
  breaking changes and are subject to the same restrictions as signature
  changes, unless the ticket explicitly authorizes the behavior change.
