# Analysis Phases Reference

This document contains detailed procedures for the analysis perspectives
used in Phases 3 and 5 of the solution planner workflow. The main SKILL.md
describes *what* each phase produces; this document describes *how* to
perform the analysis.

## Codebase structure and dependency analysis

### Procedure

1. **Identify entry points.** From the ticket, determine which files,
   functions, or classes are the direct target of the change.

2. **Trace upstream dependencies.** What calls or uses the affected code?
   These are the places most likely to break or need updating.
   - Follow function call sites, class inheritance, interface implementations.
   - Check configuration files, dependency injection, and build system
     references.
   - Note any dynamic dispatch, plugin systems, or reflection-based usage
     that static analysis might miss.

3. **Trace downstream dependencies.** What does the affected code depend on?
   These constrain what the solution can assume.
   - Libraries, frameworks, platform APIs.
   - Shared utilities, base classes, data models.
   - External services, databases, file system conventions.

4. **Map the blast radius.** Combine upstream and downstream into a change
   impact boundary:
   - **Core**: Files that must change for any solution.
   - **Adjacent**: Files that might need changes depending on approach.
   - **Peripheral**: Files that should not need changes but should be
     checked for regressions.

5. **Note architectural patterns.** Document relevant patterns in the
   affected area:
   - Design patterns in use (observer, factory, strategy, etc.)
   - Layering conventions (does the code respect layer boundaries?)
   - Naming conventions, error handling patterns, logging conventions.
   - Any deviations from project norms in the affected area.

### Output format

```
Entry points:
  - src/processing/handler.cpp::processRequest() [L42-L98]
  - src/processing/validator.cpp::validate() [L15-L30]

Upstream (depends ON this code):
  - src/api/endpoint.cpp — calls handler.processRequest()
  - src/cli/main.cpp — calls handler.processRequest()
  - tests/test_handler.cpp — 4 test cases

Downstream (this code depends ON):
  - src/models/request.h — Request data model
  - src/db/connection.h — database connection interface
  - lib/json/parser.h — third-party JSON parsing

Blast radius:
  Core: handler.cpp, validator.cpp
  Adjacent: endpoint.cpp (if interface changes), request.h (if model changes)
  Peripheral: main.cpp, test_handler.cpp

Patterns observed:
  - Handler uses Strategy pattern for processing modes
  - Validator follows chain-of-responsibility
  - Error handling uses exception hierarchy rooted in ProcessingError
```

## Interface and API surface analysis

### Procedure

1. **Catalog the public surface.** For the affected area, identify all
   public-facing interfaces:
   - Public class methods and their signatures
   - API endpoints (REST, gRPC, GraphQL, etc.)
   - Configuration file schemas
   - CLI arguments and flags
   - Event/message formats
   - Shared header files or module exports

2. **Classify stability.** For each interface element, determine:
   - Is it consumed by external code (other repos, third-party integrations)?
   - Is it consumed only within this repo?
   - Is it documented/contractual, or incidental?
   - Is it already deprecated or marked for change?

3. **Assess each solution's interface impact.** For each proposed solution:
   - Which interface elements change?
   - Is the change additive (new parameters, new methods), breaking
     (removed/renamed/retyped), or semantic (same signature, different
     behavior)?
   - Can the change be made backward-compatible (overloads, default
     parameters, versioning)?

### Output format

```
Public surface in affected area:
  - handler.h::processRequest(const Request&) → Response
    Consumed by: api layer, CLI, 2 internal modules
    Stability: contractual, documented in API spec
    
  - handler.h::ProcessingMode enum {FAST, THOROUGH, CUSTOM}
    Consumed by: configuration parser, CLI flags
    Stability: contractual

Solution A impact: No interface changes.
Solution B impact: Adds optional parameter to processRequest().
  Backward compatible via default value.
Solution C impact: Replaces ProcessingMode enum with polymorphic strategy.
  Breaking change for configuration parser and CLI.
```

## Risk and complexity assessment

### Procedure

Evaluate each solution across these dimensions. Be concrete — use numbers,
file counts, and specific examples rather than subjective ratings where
possible.

#### Complexity

- Count of files that must change (core blast radius).
- Count of files that might change (adjacent blast radius).
- Depth of changes: surface-level (signatures, config) vs. deep (core
  logic, algorithms, data structures).
- Cognitive load: can a reviewer understand the change in one sitting, or
  does it require understanding multiple interacting changes?

#### Regression risk

- Does the solution change existing behavior, or only add new behavior?
- Are there implicit assumptions in surrounding code that could break?
- Is the affected code path exercised in production? How critical is it?
- Are there known fragile areas nearby?

#### Test surface impact

- How many existing tests directly exercise the affected code?
- How many of those tests would break under this solution?
- How many new tests would this solution require?
- How many test *files* or *modules* need changes? (Cross-module test
  changes are disproportionately expensive.)
- Would this solution require new test infrastructure (mocks, fixtures,
  test data)?

#### Interface churn

Use the output from Interface/API surface analysis. Summarize:
- Number of public interface changes
- Breaking vs. additive vs. semantic changes
- Backward compatibility story

#### Deployment considerations

- Can this change be deployed incrementally, or is it all-or-nothing?
- Does it require a feature flag?
- Is there a data migration or schema change?
- How difficult is rollback if something goes wrong?
- Does it require coordinated deployment with other services?

#### Constraint fit

- For each active constraint, assess: fully satisfied, partially satisfied
  (with explanation), or violated (with explanation).
- If a solution violates a constraint, flag it prominently. Do not hide
  constraint violations in the middle of a table.

### Output format

Use the comparison matrix format specified in the main SKILL.md Phase 5
section. Add narrative explanation for any cell that isn't self-explanatory.
