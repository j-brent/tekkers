# Deconstruction Analysis — Reference

> Used primarily in MODE B (Existing Project Analysis), Step 2.
> Also applicable in MODE A when reviewing design decisions.

Deconstruction (following Derrida, adapted by Hewitt for software design) is the practice of
finding the hidden binary oppositions embedded in a system's structure and naming, and resolving
them before they cause runtime failures or design rigidity.

> *"All systems contain binary oppositions where one term is privileged over the other.
> These hidden hierarchies create design glitches that we tend to gloss over,
> but which the software cannot."*

---

## What Is Deconstruction Analysis?

Every system encodes hidden assumptions in its names and structure. For example:
- `success` vs `failure` — where is the failure path first-class? Or is it an exception (literally)?
- `main` vs `legacy` — which code is "real"? Which is treated as temporary?
- `server` vs `client` — who has power? Who is passive?
- `user` vs `admin` — which has "normal" access? Which has "special" access?

These oppositions shape what the system can and can't do. They create:
- Naming confusion (what belongs in `OrderService` vs `OrderProcessor` vs `OrderManager`?)
- Structural rigidity (the thing that's "not real" can't easily be made real)
- Blind spots (the failure path is an afterthought because "success" is the real path)
- Single points of failure (the "master" in master/slave architecture)

---

## Deconstruction Checklist

Work through each category and note findings:

### 1. Naming Analysis

For every major name in the system (services, classes, modules, APIs, database tables):

**False Advertising Test**
- Does the name truthfully describe everything this component does?
- Does it promise more than it delivers? (e.g., "Platform" for what's actually a single service)
- Does it hide what it actually does? (e.g., "Manager" — manages what exactly?)

**Privilege Test**
- Are there companion names that reveal hidden hierarchies?
  - `primary` / `secondary` — why is one primary?
  - `main` / `helper` — what makes one the helper?
  - `real` / `mock` — what makes the mock less real?
- Which term in each pair is treated as the "normal case"?

**MECE Test** (see also `mece-validation.md`)
- Take all names at the same level (all services, all modules, all tables)
- Do they overlap? (Mutually Exclusive failure)
- Do they leave gaps? (Collectively Exhaustive failure)

**God Object Test**
- Which names end in: `Manager`, `Handler`, `Processor`, `Controller`, `Service` (with no qualifier)?
- These are likely doing too much — verify by asking "what is the one thing this does?"

**Naming Output:**
For each problematic name, document:
- Current name: [name]
- Problem: [why it's problematic]
- Recommended name: [alternative]
- Justification: [why the alternative is more accurate]

---

### 2. Structural Binary Oppositions

Identify the major structural dualities in the system and examine each:

**Common structural oppositions to examine:**

| Opposition | Question | Common Problem |
|-----------|----------|---------------|
| Success / Failure | Is the failure path designed with equal care as the success path? | Failure is an afterthought; no dead letter queues, no graceful degradation |
| Sync / Async | Is synchronous the default? | Synchronous by default creates hidden coupling |
| Read / Write | Are read and write operations symmetrically designed? | Writes are first-class; reads are improvised |
| Core / Peripheral | Is there a "main" service everything else depends on? | God Object at the center |
| Internal / External | Are external dependencies treated differently from internal? | External failures not properly isolated (no circuit breakers) |
| User / Admin | Is the admin path a separate system or an afterthought? | Security model is retrofitted, not designed |
| New / Legacy | Is the "legacy" system treated as permanent or temporary? | Legacy never gets retired; new system builds workarounds around it |
| Production / Staging | Is staging treated with less rigor than production? | Staging is unreliable; production surprises pile up |

**For each opposition found:**
- Which term is privileged (treated as "normal")?
- What is the cost of this privilege? (What gets under-designed as a result?)
- How should the opposition be resolved or at least made explicit?

---

### 3. Affordance Analysis

Does the system's design make the right behavior obvious?

**Questions:**
- Can a new developer understand what this service does without reading all its code?
- Can a developer understand how to use this API correctly on first read?
- Are error messages helpful — do they tell the caller what to do differently?
- Does the folder/package structure communicate the architecture?
- Does the naming communicate intent without requiring documentation?

**Affordance failures to look for:**
- APIs that require reading source code to understand
- Names that require asking the original author
- Structure that doesn't match the mental model (e.g., business logic in the data layer)
- Error responses that only describe what went wrong, not what to do next

---

### 4. Negative Space Analysis

What does the system *not* do? Is that intentional and designed, or accidental and risky?

**Questions:**
- Are there clear boundaries? Do all team members agree on what this system is responsible for?
- Are there capabilities that fall into the gap between two services? (No one owns them)
- Are there business rules that exist in "negative space" — implied but never specified?
- What happens at the boundaries? (Edge cases, boundary conditions, the space between systems)

**Negative space findings format:**
- Gap identified: [what falls in the gap]
- Currently: [what happens now — who handles it, how, what the risk is]
- Recommended: [assign ownership, make it explicit, design for it]

---

### 5. Design for Failure Analysis

Is failure treated as a first-class design concern?

**Checklist:**
- [ ] Are all external calls wrapped in circuit breakers?
- [ ] Is there a retry strategy? Is it bounded (not infinite retry)?
- [ ] Are there dead letter queues for failed async messages?
- [ ] Are timeout values explicitly configured (not using defaults)?
- [ ] Are error responses meaningful and actionable for consumers?
- [ ] Is there a fallback behavior when a dependency is unavailable?
- [ ] Are there health checks that distinguish between "unhealthy" and "unavailable"?
- [ ] Is the system tested for failure? (Chaos engineering, fault injection)

---

## Deconstruction Report Format

```
## DECONSTRUCTION ANALYSIS: [System Name]
Date: [date]  Analyst: [name]

### Naming Findings
| Name | Type | Problem | Recommendation |
|------|------|---------|----------------|
| [name] | [Service/Class/Table] | [problem] | [recommendation] |

### Structural Oppositions
| Opposition | Privileged Term | Cost | Resolution |
|-----------|----------------|------|------------|
| [X / Y] | [X] | [what Y loses] | [how to resolve] |

### Affordance Gaps
- [Gap 1: what's unclear and how to fix it]
- [Gap 2: ...]

### Negative Space Issues
- [Gap in coverage: what falls between services]
- [Unowned capability: ...]

### Failure Design Gaps
- [Missing circuit breaker on: ...]
- [No dead letter queue for: ...]
- [Unconfigured timeout on: ...]

### Priority Findings
High: [Most critical issues to address first]
Medium: [Important but not urgent]
Low: [Should be fixed eventually]
```

---

## Design Principles Derived from Deconstruction

When making new design decisions:

1. **Give Intention and Use Value to Negative Space.** Design what the system doesn't do as carefully as what it does.
2. **Give Design Decisions at Least Two Justifications.** If you can't give two independent reasons, reconsider the decision.
3. **Design from Multiple Perspectives.** Before finalizing, examine from: business, user, developer, ops, and security viewpoints.
4. **Create a Quarantine.** Isolate external systems or legacy systems behind a well-defined interface — never let their structure bleed into your design.
5. **Design for Failure.** Treat failure paths as equally important as success paths.
6. **Name Narrowly and Completely.** A name that's too broad creates a God Object. A name that's too narrow creates fragmentation. The name should fit like a glove.
