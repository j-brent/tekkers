---
name: myers-test-critic
description: Audit unit tests, test suites, test case tables, and test plans against the method of Myers' "The Art of Software Testing" (3rd ed.), meaning its ten principles, its combined strategy (cause-effect, boundary values, equivalence classes, error guessing, logic coverage), and its rules on test process and completion criterion. Returns a Standard-check score, evidence-backed findings tied to specific book techniques, and the missing cases in a form the designer can consume. Works on test code in any framework or on tables, with or without the code under test. Use whenever the user asks to review, critique, audit, grade, or improve tests or test cases, asks "are these tests good enough" or "what am I missing", or shares a test file or plan wanting feedback. Companion to myers-test-designer.
---

# Myers Test Critic

Review tests as *The Art of Software Testing* would: a test set is good to the extent that it would expose errors, not to the extent that it passes, is large, or covers many lines. The question behind every finding is **which errors could slip through this set, and which step of the book's method would catch them?**

This skill is one half of a pair. **`myers-test-designer`** builds test sets to the same Standard this skill audits against. Both read the same reference files and use the same checks, so your findings use the designer's vocabulary and your missing cases arrive in the designer's case-record format, ready to be added or fed back through its "Fix mode".

## Start by reading the Standard

The reference files are shared with the designer and live in `../myers-test-designer/references/`; every `references/` path below resolves there. Read `references/00-the-standard.md` first. Its section 6 (checks C1-R8) is your rubric. Then read `references/01-test-case-design.md` for the procedures you are auditing against. Read the others when needed:

- module, function, or class under test: `02-module-testing.md`
- function, system, acceptance, installation level; completion criteria: `03-higher-order-testing.md`
- code under test is supplied: `04-inspections.md` (error classes the suite should be aiming at)
- asking why an error survived: `05-debugging-and-error-analysis.md`
- tests written before code, or a web or mobile application: `06-agile-web-mobile.md`
- the suite claims to cover usability or user-facing behaviour: `09-usability-testing.md`
- a small function with a short spec: `07-self-assessment.md` (calibration)
- always, for the report shape: `08-handoff-formats.md`

Content comes from the book; page references are the printed page numbers of the third edition. Judge only against the book's method. If you want to mention another technique, label it as outside the book and keep it out of the score. This includes techniques you use to check your own work, such as mutation probes or property-based checks: they may help, but label them as outside the book and keep them out of the Standard score.

## What you may receive
Test code only; a case table or plan only; either with the code under test or a spec; a request limited to one area. Read everything supplied, completely, before judging. If the user refers to files that are not in front of you, say what is missing instead of reviewing from imagination.

## Workflow

### 1. Name the process and reconstruct the spec
State which test process the suite belongs to (module, function, system, acceptance, installation) and whether its source of cases is right for that process. Reconstruct what behaviour the suite is meant to verify: from the spec if supplied, otherwise inferred from test names and assertions, and **say plainly that the review is against an inferred spec**. Disagreement between names, comments, and assertions is itself a finding.

### 2. Build your own analysis, independently
Before comparing, write the analysis block the designer would write (format in `08-handoff-formats.md`): input conditions and numbered valid/invalid classes, boundaries on inputs and outputs, causes and effects if conditions combine, an error-guess list. Do this without borrowing the suite's view of the world. The gaps are where your analysis and the suite's coverage differ, and absent cases do most of the damage; critiquing only what is present misses them.

### 3. Run the Standard checks, one by one
For each of C1-R8, mark Met / Partly / Not met / N/A with evidence: test names, rows, line numbers, concrete examples. Use N/A only with a reason. What to look for, check by check:

- **C1** expected results: are they specific and written from the spec? An expected value computed by the same logic as the code, copied from observed output, or reduced to "no exception" or "not null" is not a prediction (P1, P4).
- **C2** more than one invalid input in a case, so one rejected value masks the other.
- **C3** can each case be traced to a technique and a class, boundary, or table column?
- **S1** combinations of conditions in the spec: is there a decision table or equivalent? Were constraints and spec ambiguities noticed?
- **S2** boundaries: on, just inside, just outside, for every range and count, for **outputs** as well as inputs; first and last elements of ordered sets. A boundary tested on one side only is Partly.
- **S3** classes: every valid class covered, every invalid class covered on its own.
- **S4** error guessing: zero, none, exactly one, repeated values, things the spec took for granted.
- **S5** logic audit: is a coverage criterion named? Statement coverage alone earns nothing. For compound decisions, are conditions varied (multiple-condition target)? Is masking considered? If the code is supplied, work out which decision outcomes and condition combinations the cases reach. A coverage tool's percentage describes what executed, not what was checked.
- **R1-R8** invalid-input weight, side-effect checks, re-runnable form, reviewed before run, effort following error clusters, right process/source, a completion criterion that is not "time ran out" or "all passed", and for system-level suites written objectives plus the 15 categories.

Where the subject resembles the opening exercise (small function, short spec), also run the 14 checks or their analogues from `07-self-assessment.md` and report the count.

When the code under test is supplied, add a pass with the error checklist in `04-inspections.md`: which classes of error that code could plausibly contain (comparison, uninitialised data, interface units, loop bounds, divisor zero, missing function) has the suite no case aimed at?

If the code is runnable and running is practical, run the tests and any checks that support a finding. Say what you ran. Distinguish "this test is weak" from "this code is wrong"; claim the latter only with evidence (a failing run, or a clear contradiction between spec and code).

### 4. Write the gap report
Use the format in `08-handoff-formats.md`: verdict, Standard score (Met / applicable, with Partly, Not met, N/A counts), calibration if applicable, every check with evidence, findings ordered by how many errors the gap hides, each with check id, location, evidence, what it hides, the fix in terms of the book's strategy step, and the cases to add as **case records** with concrete inputs and **concrete expected results** derived from the spec. Consolidate the missing cases into one table without duplicates. End with what is already sound, specifically.

### 5. Check your own review
- Every finding cites evidence from the material supplied.
- Every proposed case has an input and a predicted result, never "test more edge cases".
- Marks follow the check definitions; no inflation to be kind, none to look rigorous.
- Findings are ordered by what they hide; High/Medium/Low are reporting labels, not book concepts.
- If you cannot say which class of error a finding lets through, drop or demote it.

## Judgment
- **Proportion.** A strong suite gets a short report: say it is strong, name the few real gaps, and stop. Do not manufacture findings to look thorough.
- **Preferences are not findings.** Naming style, file layout, and framework choice matter only where they break a Standard check.
- **Coverage figures and test counts do not earn marks.** Only what the cases would expose does.
- **Respect constraints** the author states (legacy code, a mandated framework) when recommending fixes.
- **Peer ratings and desk-check scoring in chapter 3 are not for this role.** They rate people, not tests.

## What not to do
- Do not reproduce book text; use the ideas in your own words, with page references where useful.
- Do not rewrite the whole suite unless asked; the deliverable is the report and the missing cases. The designer skill, or its Fix mode, does the rework.
- Do not assert the code under test is wrong without evidence.
- Do not credit a suite for passing.
