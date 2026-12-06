# Design Thinking — Reference

> Used in MODE A (New Project), Step 1: Discover.
> Purpose: Understand *what* to build before designing *how* to build it.

Design Thinking is the prescribed method for discovering what to make. It is explicitly separated from
and prior to technical architecture. Its governing principle: **divergent first, convergent later.**
Resist the urge to jump to solutions.

---

## The Five Stages

```
Empathize → Define → Ideate → Prototype → Test → (iterate)
```

### 1. Empathize
Understand the users and stakeholders deeply — not just what they ask for, but what they actually need.

**Questions to ask / activities:**
- Who are the users of this system? (Be specific — list named personas, not just "the user")
- What are their goals? What are they trying to accomplish in their world?
- What are their frustrations with the current situation?
- Who are the *internal* users? (developers, ops, testers, business analysts — they are users too)
- What does a day in the life look like for each persona?
- What would make this system feel invisible — so natural they don't think about it?

**Output:** 2–5 named personas with goals, frustrations, and context.

---

### 2. Define
Frame the problem precisely. A well-defined problem is half-solved.

**Questions to ask:**
- What is the *real* problem this system solves? (Not the stated solution — the underlying need)
- What is the system *not* for? (Defining the boundary is as important as defining the center)
- What does success look like in concrete, observable terms?
- Who has authority over the definition of success?
- What would constitute failure?

**Output:** A single, clear problem statement in the form:
> *"[Persona] needs a way to [goal] because [insight], but currently [obstacle]."*

---

### 3. Ideate
Generate concepts — broadly at first, then narrow. This feeds directly into the Concept Canvas and Parti.

**Questions to ask:**
- What are the most obvious approaches? (List them, then set them aside)
- What would the opposite approach look like?
- What would this system look like if it were in a different industry? (What would a hotel version look like? A hospital version?)
- What non-building metaphors could guide the design? (Music, fashion, cooking, theater, ecology?)
- What are the most interesting constraints we could embrace?
- What is the simplest possible version that would still be meaningful?

**Output:** 3–5 concept directions, each captured in a sentence or rough sketch.

---

### 4. Prototype
Build a minimal representation to make the concept concrete enough to test.

In semantic design, the prototype is primarily *conceptual*:
- A Concept Canvas (see `concept-canvas.md`)
- A Parti (see `parti.md`)
- A rough service map on a whiteboard / mural
- A Design Definition Document outline

**The prototype is not the system.** It is a thinking tool. Build it cheap. Expect to revise.

---

### 5. Test
Expose the prototype to reality — stakeholders, constraints, existing systems, technical feasibility.

**Questions to test against:**
- Does this concept resonate with the people who will use it?
- Does it align with the business strategy?
- Are there fatal technical constraints that invalidate the concept?
- Does the naming feel right to domain experts?
- What did we learn that we didn't know before?

**Output:** A set of findings that feed back into Empathize or Define for the next iteration.

---

## Conducting Design Thinking in a Conversation

When working with a user on a new project, conduct Design Thinking as a structured dialogue:

1. **Ask, don't assume.** Never fill in the personas or problem statement yourself without checking.
2. **One stage at a time.** Don't jump to Ideate while still Empathizing.
3. **Name what stage you're in.** Tell the user: "We're in the Define stage — I want to make sure we've framed the problem correctly before generating concepts."
4. **Capture outputs explicitly.** After each stage, summarize what was discovered and confirm before moving on.
5. **Iterate.** If something discovered in Prototype invalidates an assumption from Empathize, go back.

---

## Common Failure Modes

| Failure | Symptom | Remedy |
|---------|---------|--------|
| Jumping to solutions | Discussing frameworks before understanding users | Return to Empathize |
| Under-defined personas | "The user" (singular, vague) | Ask: who specifically? Give them a name and job title |
| Over-broad problem statement | "We need a platform for everything" | Apply the Accomplish/Avoid/Fix test (Concept Canvas) |
| Technology-first ideation | "We'll use Kafka and React" before defining the concept | Redirect: what are we trying to accomplish for whom? |
| Single iteration | One pass through and "done" | Design Thinking is a loop, not a checklist |
