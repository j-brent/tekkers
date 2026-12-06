# Chapter 12: Effective Practices

**Book**: Communication Patterns (Jacqui Read, O'Reilly, 2023)
**Part**: Part III — Communicating Knowledge
**PDF pages**: 169–194
**Analysis depth**: detailed

## What This Chapter Is About

Chapter 12 covers three concrete practices for making knowledge management effective in software architecture: Architecture Decision Records (ADRs), Architecture Characteristics, and Documentation as Code. These are the implementation-level patterns that give the principles from Chapters 10 and 11 their teeth. The ADR section is the most detailed and includes an exact template and a fully worked example.

## Key Concepts

### ADRs (Architecture Decision Records)

An **architecture decision record** is a record of an architectural decision and the reasoning behind it. It is used both to document completed decisions and to drive the decision-making process itself. ADRs communicate decisions to all stakeholders — not just architects.

Originally envisioned by Michael Nygard in 2011; the modern template extends his original to include the decision-making process.
> Source: CP p. 169

**When to write an ADR:**
- The decision impacts how developers write software
- The decision is hard or expensive to change
- The decision keeps being revisited ("whack-a-mole" decisions)
- New team members regularly ask questions about it
- You are adopting a decision from another team (reference the original ADR)
- The decision has long-lasting impact or affects multiple systems
- The decision is complex or hard to understand
- You are proposing a change via RFC
> Source: CP p. 170

---

### ADR Structure (exact template from book)

```markdown
# Identifier and Title (a statement of the decision made)

## Status
Draft/Decided/Superseded by ADR-XXX

## Context
Why you need to make the decision. Assumptions, constraints, and decision drivers.

## Evaluation Criteria
What is important to you in making this decision?
Which of your architectural characteristics apply to making this decision?
Should any constraints or decision drivers become a criterion?

## Options
Outlines of the options considered against the evaluation criteria (usually using
a score or rating), and trade-offs outside of the evaluation criteria.

## Decision
The choice that was made and why.

## Implications
The positive and negative consequences of the decision made.

## Consultation
If taking input from others, they should document it here. Details of those invited
to give input can be recorded, whether they provide input or not. Although
consultation takes place before a decision is made, it is documented at the end
because it can become long and obscure the decision itself.
```

> Source: CP p. 171 (Example 12-1)

---

**Section-by-section guidance:**

**Title and filename**: Start with a sequential identifier, then state the decision made (e.g., *001 Use event-driven architecture*). The title is the decision, not the question.

**Status**: Simple workflow — Draft → Decided → Superseded. Keep it simple (avoid Pending/Accepted/Rejected/Withdrawn complexity). The original ADR is immutable except for its status field; superseding creates a new ADR that references the old one.
> Source: CP p. 171–172

**Context**: Where many other templates lump options and criteria into this section, this template separates them explicitly. Context answers: *Why does this decision need to be made? What environment is it being made in?* Include assumptions, constraints, and decision drivers.
> Source: CP p. 173

**Evaluation Criteria**: Often omitted in practice, but critical. Readers need to understand how options were compared. Architecture characteristics are the natural starting point. Other criteria include: enterprise/business considerations, applicable laws/regulations (GDPR, etc.), security requirements, functional requirements.
> Source: CP p. 173

**Options**: Score each option against each criterion (star ratings or Harvey balls work well). Also state trade-offs *outside* the evaluation criteria — pros and cons that don't fit the scoring but could influence a future revisit. Recommend no more than three options (paradox of choice).
> Source: CP p. 173

**Decision**: A simple statement of the choice made and why. Doesn't need to be long — all the detail is in the other sections.
> Source: CP p. 174

**Implications**: Both positive *and* negative consequences. There are no silver bullets; every decision has downsides. The negatives show the reader what to watch for and prove the decision-maker took trade-offs into account.
> Source: CP p. 174

**Consultation**: Optional but encouraged. Records advice received (not just opinions). Used *during* the process; placed last because it can become long. Keeps decision-makers accountable for seeking informed input.
> Source: CP p. 174

**ADR Content principle**: "Show your work." Include the reasoning behind calculations, scoring rationale, and links to external sources. The reader should be able to repeat the analysis with updated inputs.
> Source: CP p. 174–175

**ADR Storage**: Store ADRs against the *product*, not the project (see Products over Projects). Access must be permitted *and* easy for all stakeholders. Consider a central company-wide ADR location so everyone can learn from others' decisions. Link ADRs from code and other documentation.
> Source: CP p. 179

**ADR Culture**: Two parts — education (show people ADRs that answer their questions) and making it easy (use whatever tools your team already uses). Include ADR review in onboarding. Add decision discussions to weekly review meetings.
> Source: CP p. 180

---

### Architecture Characteristics

**Architecture characteristics** (also called *system quality attributes* or *quality characteristics*) are the priorities for a system or product. They are the compass for all architectural decisions and communicate priorities to all stakeholders.

They correspond to nonfunctional requirements but operate at a higher level — they are the distillation of what matters most.

Examples from the book:
- Accessibility, Availability, Configurability, Continuity, Extensibility, Portability, Privacy, Scalability (explicit list)
- Implicit (always important, don't need to be in top seven): Feasibility, Maintainability, Security, Simplicity
> Source: CP p. 183–185

**Recording characteristics effectively:**
- Give each an **ID** (e.g., AC01) for reference in ADRs and diagrams
- Record which **area(s) of the system** they apply to
- Record the **source** (requirement ID, EventStorming output, etc.)
- Select no more than **seven** explicit characteristics (Mark Richards and Neal Ford recommendation)
- State all characteristics that were **considered**, not just selected
- Include **dates** (created, last updated, next review)
- Identify **top three priorities** with stakeholder input
> Source: CP p. 186

Architecture characteristics should be revisited as the product moves through lifecycle phases: initial product, growth, optimization. Use an ADR to record the characteristic selection decision itself.
> Source: CP p. 185–187

---

### All Documentation as Code

**Documentation as code** means: write documentation in the same environment used to write code, use a markup language (Markdown, AsciiDoc), store in version control, and automate build/publish.

Benefits for technical documentation:
- **Documentation culture**: when it's part of the workflow, it gets done
- **Improved accuracy**: same QC processes as code (pull requests, reviews, automated tests)
- **More efficient workflows**: integrated pipeline, not a separate manual process
- **Easier maintenance**: simpler formats (Markdown), no tool-switching
- **Increased flexibility**: auto-convert to HTML, PDF, DocBook via pipeline
- **Better discoverability**: documentation lives near the code it describes
- **Better collaboration**: version control enables multi-author merging with approval
> Source: CP p. 187–188

**Documentation-as-code process** (Figure 12-7): Authoring → Conversion → Publishing. Authoring is in the IDE with version control review. Conversion produces HTML/DocBook/etc. Publishing deploys, either automatically or manually via pipeline.

Five principles:
1. Source files (Markdown) stored in version control (Git)
2. Reviewed by a trusted set of reviewers
3. Verified automatically (broken links, syntax) and by reviewers
4. Artifacts built automatically (HTML output)
5. Published with minimal human intervention
> Source: CP p. 189

**Automatically generated documentation**: For code that changes frequently (APIs, method names), auto-generation is the best approach. Recommended tools: Mermaid or PlantUML for text-based diagrams that version-control cleanly.
> Source: CP p. 190

## Patterns and Antipatterns

| Pattern | What it prescribes | Antipattern | What goes wrong |
|---|---|---|---|
| ADR with Evaluation Criteria | Score options against explicit criteria; state trade-offs | Decision without context | Future teams can't understand why a choice was made or whether it still applies |
| ADR Status: Draft → Decided | Simple, immutable-except-status workflow | Complex status workflows | Over-engineering the process; teams abandon ADRs |
| Architecture Characteristics | Select ≤7 explicit priorities; give each an ID; record sources | Informal priorities | Decisions are made on unstated criteria; stakeholders disagree about what matters |
| Documentation as Code | Write in Markdown/AsciiDoc; store in Git; automate build/publish | Word documents in shared drives | Docs diverge from code; no review process; hard to find; one-person maintenance |
| Show Your Work (ADR) | Include scoring rationale and calculation inputs | Bare conclusions | Readers can't validate or update the analysis; trust erodes |

## Most Useful For

- Writing and structuring any architectural decision document
- Building a decision log for a product or team
- Prioritizing what to document using architecture characteristics as criteria
- Setting up a documentation pipeline for technical writing projects
- Onboarding team members to decision history quickly

## Go Deeper

To read the full treatment, open the PDF at pages 169–194. The complete worked ADR example (ADR-044: Use an Event-Driven Distributed Architecture) appears at pages 176–178.

## Cross-References

- See also: [ch10-knowledge-management.md](ch10-knowledge-management.md) — Products over Projects and Perspective-Driven Documentation are the structural context for ADR storage
- See also: [ch11-knowledge-and-people.md](ch11-knowledge-and-people.md) — feedback and sharing-the-load principles apply directly to the ADR Consultation section
- See also: [INDEX.md](INDEX.md) — Part III overview
