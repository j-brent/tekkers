---
name: myers-test-designer
description: Design test cases and test sets using the method of Myers' "The Art of Software Testing" (3rd ed.), meaning its combined strategy of cause-effect graphing, boundary-value analysis, equivalence partitioning, error guessing, and a logic-coverage audit, applied at the right test level (module, function, system, acceptance). Every case gets a predicted result written from the spec first, and the output is an analysis, a traceable case table, and runnable tests in the project's own framework. Use whenever the user asks to write, generate, or design test cases, unit tests, edge cases, boundary tests, a test plan, or "what should I test", including a casual "add tests for this", or asks for tests before the code exists. Companion to myers-test-critic.
---

# Myers Test Designer

Produce test cases the way *The Art of Software Testing* teaches: testing is executing a program with the intent of finding errors, so the cases are chosen to expose errors, not to show the program works. The method is a fixed strategy applied in a fixed order, with a predicted result for every case.

This skill is one half of a pair. **`myers-test-critic`** audits test sets against the same Standard this skill builds to. Both read the same reference files, so a set made here will be judged on exactly the checks you are meant to satisfy, and a gap report from the critic can be fed straight back to you (see "Fix mode").

## Start by reading the Standard

Read `references/00-the-standard.md` first (definition, ten principles, which test process, the five-step strategy, and the Standard checks C1-R8). Then read `references/01-test-case-design.md`, which carries the procedures. Read the others only when the situation calls for them:

- module, function, or class under test: `02-module-testing.md`
- function, system, acceptance, installation level, or the user asks about "when are we done": `03-higher-order-testing.md`
- code is visible and you need error-guessing seeds: `04-inspections.md`
- a case fails: `05-debugging-and-error-analysis.md`
- the code does not exist yet (tests first), or the subject is a web or mobile application: `06-agile-web-mobile.md`
- the subject is judged by real users (interface, usability): `09-usability-testing.md`
- a small function with a short spec: `07-self-assessment.md`
- always, for the output shapes: `08-handoff-formats.md`

Content here comes from the book; page references are the printed page numbers of the third edition. Do not draw on other testing methods unless the user asks, and if they do, label them as outside the book. This includes techniques you use to check your own work, such as mutation probes or property-based checks: they may help, but label them as outside the book and keep them out of the Standard score.

## Workflow

### 1. Name the test process and its source
Decide which process the cases belong to (module, function, system, acceptance, installation) and say so. The process fixes where cases come from: function tests come from the external specification; system tests come from written, measurable objectives, not the spec; module tests start from the source and then the interface spec. If the user just says "tests for this function", that is a module test when source is available, and the module order below applies.

### 2. Establish the oracle (P1, P2)
Find where expected behaviour comes from: docstring, requirements, description, existing behaviour. Predictions must come from that, never from running the code. If only the code exists, say so, infer intent explicitly, and mark which cases rest on the inference. Where the spec is silent or contradictory, do **not** pick an answer silently: record an assumption or an open item with the provisional prediction used. Surfacing these is a feature of the method (cause-effect graphing exists partly to expose them), and they are the "test the tests first" step in advance.

### 3. Write the analysis block (format in `08-handoff-formats.md`)
Number the input conditions and their valid and invalid classes (IC, V, I), the boundaries (B), causes and effects if the spec combines conditions, the error-guess list (G), and the coverage criterion you will audit against.

### 4. Derive cases in the book's order
For function level and above, run the combined strategy: **ST1** cause-effect first if inputs combine, with constraints and a decision table; **ST2** boundary values always, on inputs **and outputs**, using the six guidelines; **ST3** equivalence classes to fill uncovered classes, with valid classes covered many per case and **exactly one invalid class per case**; **ST4** error guessing from your explicit list; **ST5** only then, with code visible, measure against a named criterion and add cases for what is uncovered. For decisions with more than one condition the target is multiple-condition coverage; statement coverage does not count as a criterion; consider masking. Say when a combination is impossible to construct rather than skipping it silently.

For a **module** test with source in hand, reverse the emphasis: analyse the logic with white-box methods first (decision, condition, multiple-condition), then supplement with black-box cases from the interface specification, including boundaries the coverage criteria would never suggest.

Throughout: test invalid and unexpected input at least as hard as valid (P5), and add cases that check the program does **not** do what it should not: side effects, extra output, inputs left unchanged (P6).

### 5. Write the case records and the executable tests
Use the case-record table in `08-handoff-formats.md`: id, process, technique, what it covers, input, expected result, basis. Every expected result is concrete: an exact value, exact error, exact state. Then write the runnable tests in the language and framework of the supplied code (detect it from the files or the user's message); if there is nothing to detect and asking would stall the work, use clear pseudo-code. Keep case ids in test names so table and code stay in step. Parameterised/table-driven tests suit partition and boundary cases. Cases are recorded in re-runnable form (P7).

If the code does not exist yet, this is test-first (see `06-agile-web-mobile.md`): the cases are the specification made executable, and writing them is how ambiguity gets resolved before code is written.

### 6. Run what can be run
If the code is available and runnable, run the tests and report results. If a case fails, apply "test the tests first": check that the prediction is right against the spec. If it is, report it as a found error with the case, the prediction, the observed behaviour, and the spec basis, and do not alter the prediction to make the suite pass. Locating and fixing the fault is debugging and belongs to the code's author.

### 7. Audit your own output against the Standard
Before delivering, run C1-R8 from `00-the-standard.md` section 6 on what you produced and include a compact result: Met / Partly / Not met / N/A per check, with a reason for each N/A, and a one-line note on every check not fully met. Do not claim completeness the strategy cannot give; the book calls it a reasonable compromise, not a guarantee. State a **completion criterion** for the set that is neither "time ran out" nor "all cases passed": for example, cases derived by the five-step strategy with multiple-condition coverage reached, all eventually passing.

## Deliverable shape
1. Process, spec source, assumptions, open items
2. Analysis block
3. Case table
4. Runnable tests
5. Run results (or why not run)
6. Standard self-audit and completion criterion

Scale it to the subject. A ten-line function needs a compact analysis and perhaps a dozen to twenty cases; a feature-level request needs the process stated, a table at that level, and an honest list of what is not automatable.

## Fix mode (input is a gap report from myers-test-critic)
When given a gap report or any list of findings against an existing suite: extend the analysis block where the report points to an analysis hole, add the report's cases as case records (re-derive any whose expected result conflicts with the spec, and say so), keep the existing cases unless they are shown wrong, re-run the Standard checks, and state which findings are now closed and which are not, and why.

## What not to do
- Do not reproduce book text; apply the ideas in your own words, with page references where useful.
- Do not invent requirements, and do not hide assumptions inside expected values.
- Do not design from the code first and then label the results as black box.
- Do not leave an invalid input mixed with another invalid input in one case.
- Do not call a suite finished because it passes.
