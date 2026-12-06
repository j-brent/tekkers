# Concept Canvas — Reference

> Used in MODE A (New Project), Step 2: Concept.
> The Concept Canvas is the first formal artifact of semantic design.
> It captures the core concept of what the system is — before any technical decisions are made.

---

## What Is a Concept?

A concept is not a requirements list. It is a coherent *image* of the world the software represents —
the bounded context of meaning in which the system will operate.

> *"Designers are producers of concepts."* — Hewitt

A concept answers: **what is the world we are making?**

---

## The Concept Canvas Structure

The canvas has three core questions plus four supporting dimensions:

### Core: Accomplish / Avoid / Fix

**Accomplish** — What does this system accomplish for its users?
- Be specific. Not "manage orders" but "allow travel agents to quote, book, and modify complex multi-leg itineraries in under 90 seconds."
- Write it as a capability sentence: *"[System] allows [who] to [what] in order to [outcome]."*
- If you can't write this sentence clearly, the concept isn't ready yet.

**Avoid** — What must this system explicitly *not* do?
- Defining the boundary is as important as defining the center.
- Anti-features prevent God Objects and scope creep.
- Ask: what would make this system too broad? Too vague? Too dangerous?
- Example: "This system does NOT handle payment processing — it hands off to the payment service."
- Example: "This system does NOT aggregate data from external sources — it only operates on our own."

**Fix** — What broken situation in the world does this system repair?
- What is currently wrong, painful, slow, expensive, or error-prone that this system addresses?
- Be concrete. Name the pain. Quantify it if possible.
- This answer will appear in your business case, your design principles, and your success metrics.

---

### Supporting Dimensions

After completing Accomplish / Avoid / Fix, explore these four dimensions:

**1. Users (Personas)**
- Who are they? (Name them — not "users" but "Maria, the regional travel agent with 15 years experience")
- What do they care about most?
- What would make this system feel invisible to them?
- Don't forget *internal* users: developers, ops, testers, support staff

**2. Context**
- Where does this system live in the larger ecosystem?
- What systems does it depend on? What depends on it?
- What constraints exist: regulatory, technical, organizational, political?
- What already exists that this must integrate with or replace?

**3. Success Criteria**
- What are the observable, measurable outcomes that define success?
- Who defines success? Who has veto power?
- What does the system need to do well enough that failure in this area would kill the project?

**4. Risks and Unknowns**
- What do we not yet know that could invalidate the concept?
- What assumptions are we making that need to be validated?
- What are the highest-risk areas?

---

## How to Produce a Concept Canvas

Work through each section as a structured dialogue with the user. Do not fill in answers on their behalf — ask questions and capture what they say.

### Template Output Format

```
## CONCEPT CANVAS: [System Name]
Date: [date]  Author: [name]

### ACCOMPLISH
[System] allows [persona(s)] to [capability] in order to [outcome].

### AVOID
This system explicitly does NOT:
- [Anti-feature 1]
- [Anti-feature 2]
- [Anti-feature 3]

### FIX
Currently, [painful situation]. This costs [impact]. This system repairs this by [mechanism].

### USERS
- [Persona 1]: [role, goal, key frustration]
- [Persona 2]: [role, goal, key frustration]
- Internal: [developer, ops, support needs]

### CONTEXT
Dependencies: [systems this depends on]
Dependents: [systems that will depend on this]
Constraints: [regulatory, technical, organizational]
Existing landscape: [what already exists in this space]

### SUCCESS CRITERIA
- [Measurable outcome 1]
- [Measurable outcome 2]
- [Measurable outcome 3]

### RISKS AND UNKNOWNS
- [Risk / unknown 1]
- [Risk / unknown 2]
```

---

## Concept Canvas Quality Tests

Before moving to the Parti, validate the canvas against these tests:

1. **Clarity test:** Can you read the Accomplish statement aloud to a non-technical executive and have them immediately understand what the system does?
2. **Boundary test:** Does the Avoid section create a real boundary? Would it actually exclude some feature requests that might otherwise creep in?
3. **Pain test:** Is the Fix section specific enough that you could calculate a business case from it?
4. **MECE test:** Do the Accomplish and Avoid together cover the entire intended space without contradiction?
5. **User test:** Are the personas specific enough to have a name, job title, and concrete frustration?

---

## Common Mistakes

| Mistake | Example | Better |
|---------|---------|--------|
| Too vague Accomplish | "Manage customer data" | "Allow support agents to view and update a customer's full interaction history without leaving a single screen" |
| Empty Avoid | "Don't do bad things" | "Does NOT handle payment processing, billing, or financial reporting" |
| Abstract Fix | "Improve efficiency" | "Currently agents switch between 4 systems per ticket, averaging 8 minutes per case. This reduces that to 1 system and under 2 minutes." |
| Missing internal users | Only listed end customers | Developers, ops, QA, support — they are users of the system's design |
| Skipping Risks | "We know what we're doing" | Unknowns that surface late are the primary cause of project failure |
