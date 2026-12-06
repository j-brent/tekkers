# The Standard

Shared by `myers-test-designer` and `myers-test-critic`. Both skills work to this one standard: the designer produces test cases that satisfy it, the critic audits test cases against it. The checks in section 6 are the designer's self-check and the critic's rubric. They are the same list.

**Source and fidelity.** Everything here is taken from Myers, *The Art of Software Testing*, 3rd edition (Myers, Sandler and Badgett; Wiley, 2011). Page numbers (p., pp.) are the **printed** page numbers of that edition, each checked against the text of a copy of the book supplied by the user. An earlier draft used page numbers from a reading map of the 2nd edition; those were wrong for this edition and have been replaced. The wording is paraphrase. Two kinds of material are labelled so they cannot be mistaken for the book: **[pair convention]** (a format or habit the two skills agree on so they can hand work to each other) and **[derived]** (a direct application of a book idea to a situation the book does not spell out). Anything unlabelled is the book's.

## Contents
1. What testing is
2. Why selection matters
3. The ten principles
4. Which test process, built from which source
5. The combined strategy
6. The Standard checks
7. Where to read next

---

## 1. What testing is (ch. 2, from p. 6; ch. 1, p. 2)

Testing is executing a program with the intent of finding errors. Three consequences carry through everything else:

- A **good** test case has a high probability of exposing an error nobody has found yet.
- A **successful** test case is one that actually does so. A run that finds nothing is not a success; it has spent effort and bought no reliability.
- Testing is **not** demonstrating that errors are absent, that the program does its job, or that it deserves confidence. Those goals are upside down for three reasons: aiming to show it works makes people choose data that lets it work; proving absence is unachievable, so the goal invites giving up; and a program that does everything it should can still do things it should not, which only an error hunt finds.

## 2. Why selection matters (pp. 8-12)

Exhaustive black-box testing needs every valid input and every invalid one (and every sequence of transactions for anything with memory). Exhaustive path testing is just as impossible: a loop of up to twenty iterations around a small nest of decisions already has on the order of 10^14 paths (pp. 10-11). Even full path coverage leaves three holes: the program may be the wrong program (right paths, wrong job), paths that were never written cannot be tested, and some errors depend on data values rather than on paths. So the real question is economic: **which finite set of cases finds the most errors for the effort?** Chapter 4 answers it.

## 3. The ten principles (Table 2.1, p. 13; discussion pp. 13-18)

| ID | Principle | What it demands of a test suite |
|----|-----------|----------------------------------|
| P1 | Write the expected result first | Every case has a precise predicted outcome written before running; otherwise a plausible wrong answer reads as right |
| P2 | Don't test your own code | Derive cases from the specification, not from the implementation you just wrote; get a second reader |
| P3 | A team should not be the only tester of what it built | Independent review of tests; organisational distance |
| P4 | Read every result carefully | Compare results to the predictions in full, not just check "something came back" |
| P5 | Test invalid and unexpected input as hard as valid input | Unexpected-condition cases have the higher hit rate |
| P6 | Check for things the program should not do | Side effects, extra output, corrupted inputs |
| P7 | Never throw test cases away | Cases are recorded so they can be re-run; this is regression testing |
| P8 | Don't plan on the assumption that nothing will be found | Effort and schedule allow for finding, fixing and re-testing |
| P9 | Errors cluster | Where errors have been found, more remain; aim further testing there |
| P10 | Testing is creative work | A good set takes as much invention as the design did; budget for it |

## 4. Which test process, built from which source (ch. 6, pp. 113-118, 119-132)

Each test process targets one translation step between a user's need and the code, so each has its own source for deriving cases. The sequence is not a timeline; system testing is defined by what it targets, not when it runs.

| Process | Looks for discrepancies between | Derive cases from |
|---------|--------------------------------|-------------------|
| Module (unit) test | module and its interface specification | source code (white box) first, then the interface spec (black box) |
| Function test | program and its external specification | the external specification, black box, by the chapter 4 techniques |
| System test | product and its original objectives | the written, measurable objectives, **not** the external specification; 15 categories |
| Acceptance test | product and the user's requirements | requirements; run by the customer or end user |
| Installation test | delivered system and its installed configuration | the installation procedure and site configuration; usually written by the producer |

Always say which process a set of cases belongs to. Using one process's source for another (for example deriving system tests from the external spec) leaves exactly the errors that process exists to find.

## 5. The combined strategy (ch. 4, pp. 82-83)

For designing a test set from a specification (function-level and above), in this order:

- **ST1.** If the specification contains combinations of input conditions, start with **cause-effect graphing**.
- **ST2.** In every case, apply **boundary-value analysis**, to inputs and to outputs. Many boundary cases fold into the cause-effect cases (the book's `DISPLAY` example blends 23 boundary conditions into the 37 cause-effect cases with no extra cases, p. 80).
- **ST3.** Identify **valid and invalid equivalence classes, for input and for output**, and add cases for any class not yet covered.
- **ST4.** Add **error-guessing** cases from a list of situations that have gone wrong before.
- **ST5.** **Then look at the code**: measure the set against a coverage criterion (the book names decision, condition, decision/condition, or multiple-condition, the last being most complete; statement coverage is not among them) and add cases until it is met, unless a combination is truly impossible to construct.

Black-box design comes first and drives the set; white-box coverage comes last and acts as an audit. Reversing the order anchors tests to the code that was written instead of the behaviour that was promised. The strategy guarantees nothing; the book calls it a reasonable compromise and a considerable amount of work.

**Module testing flips the emphasis** (p. 86): analyse the module's logic with white-box methods first, then supplement with black-box cases from the interface specification. Both the source and the spec must be in hand. See `02-module-testing.md`.

## 6. The Standard checks

Use each check as **Met / Partly / Not met / N/A**, with evidence. N/A needs a reason. The count of Met out of applicable checks is the headline score, with Partly counted separately; do not invent finer scales.

**Case-level (apply to each case):**
- **C1** Expected result is written, specific, and derived from the specification rather than from running the code. (P1, P4)
- **C2** Exactly one invalid class per case, so one detected error cannot mask another. (EP rule, p. 52)
- **C3** Traceable: the case says which technique and which numbered class, boundary, or decision-table column it covers. **[pair convention]** built on the book's instruction to number classes.

**Set-level (the strategy):**
- **S1** Cause-effect analysis applied wherever the spec combines input conditions: causes and effects numbered, constraints stated, decision table built, ambiguities in the spec recorded. (ST1)
- **S2** Boundary-value analysis applied to inputs and to outputs, following the six guidelines: ranges, counts, output ranges, output counts, ordered sets, and boundaries nobody named. (ST2)
- **S3** Equivalence classes identified for each input condition, valid and invalid, numbered; valid classes covered many per case. (ST3)
- **S4** Error-guessing cases present, drawn from an explicit list (zero, none, exactly one, assumptions the spec left out, previously troublesome areas). (ST4)
- **S5** Logic audited against a **named** coverage criterion. Statement coverage alone does not count; for any decision with more than one condition the target is multiple-condition coverage; masking from short-circuit evaluation is considered. (ST5)

**Principle-level:**
- **R1** Invalid and unexpected inputs are tested at least as hard as valid ones. (P5)
- **R2** Things the program should not do are checked: side effects, extra output, inputs left unchanged. (P6)
- **R3** Cases are kept in a re-runnable form, not described once and discarded. (P7)
- **R4** Cases were reviewed before being run, because the expected result may be what is wrong. (pp. 109-110)
- **R5** Effort follows the clusters: modules or functions with more errors so far get more cases. (P9) N/A for a first look at new code, but say so.
- **R6** The suite states **which test process** it belongs to and derives cases from the right source for it. (section 4)
- **R7** A completion criterion is stated, and it is neither "time ran out" nor "all cases passed". (pp. 135-138)
- **R8** For system-level suites: written objectives exist, and each of the 15 categories is either covered or explicitly ruled out. (pp. 119-130)

Calibration, where the subject resembles the opening exercise (a small function with a one-paragraph spec): compare against the 14 checks in `07-self-assessment.md`.

## 7. Where to read next

| File | Chapter | Read when |
|------|---------|-----------|
| `01-test-case-design.md` | 4 | always, when designing or auditing cases |
| `02-module-testing.md` | 5 | the subject is a module, function, or class |
| `03-higher-order-testing.md` | 6 | function/system/acceptance/installation level, or completion criteria |
| `04-inspections.md` | 3 | code or test cases are being read rather than run; also seeds error-guessing |
| `05-debugging-and-error-analysis.md` | 8 | a case has failed, or the critic asks "why wasn't this caught earlier" |
| `06-agile-web-mobile.md` | 9-11 | tests come before code (agile, Extreme Programming), or the subject is a web or mobile application |
| `09-usability-testing.md` | 7 | the subject is judged by real users: usability, interface, acceptance by end users |
| `07-self-assessment.md` | 1 | calibration; the 14 checks |
| `08-handoff-formats.md` | none | **[pair convention]** exchanging cases and findings between the two skills |
