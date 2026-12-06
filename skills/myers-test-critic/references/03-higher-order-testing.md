# Higher-order testing (chapter 6, pp. 113-141)

Even a perfect module test cannot guarantee that all errors are found, because a software error occurs when the program does not do what its end user reasonably expects (p. 113). Page numbers are the 3rd edition's printed pages.

## Contents
1. The chain and the processes that mirror it
2. Function testing
3. System testing and its 15 categories
4. Acceptance and installation testing
5. Test planning
6. Knowing when to stop
7. The independent test agency

---

## 1. The chain (pp. 113-118)

Seven translations (Figure 6.1), each a chance to lose information: user needs become written **requirements**; requirements become **objectives** (what the program should do and how well, after feasibility, time, cost, conflicts, and priorities); objectives become the **external specification** (the product as a black box, seen from the user's side); for a system, **system design** partitions it into programs or components and defines interfaces; the **program structure** is designed; a precise **module interface specification** is written; modules are coded (pp. 113-115).

The book offers three ways to prevent and find the errors that creep in: more precision in the process, a verification step at the end of each process (Figure 6.2; use the inspections of chapter 3), and **distinct testing processes aimed at distinct translation steps** (Figure 6.3, p. 115). The testing cycle models the development cycle, one to one (p. 116):

| Process | Looks for |
|---------|-----------|
| Module test | discrepancies between modules and their interface specifications |
| Function test | that the program does not match its external specification |
| System test | that the product is inconsistent with its original objectives |
| Acceptance test | compares the program to its initial requirements and the current needs of its end users (p. 131) |
| Installation test | errors that occur during installation (p. 132) |

Notice the wording: "find discrepancies", "does not match", "is inconsistent". Setting out to prove inputs work, or assuming the program is true to its specification, makes testing incomplete (p. 117). The advantages (p. 118): it avoids redundant testing and overlooked classes of errors. Caveats: it applies most to software **products** (programs written under contract or for wide use), since experimental programs often lack formal requirements and objectives, and the need grows with size because large programs have a much higher ratio of design errors to coding errors.

## 2. Function testing (p. 119)

Finding discrepancies between the program and its **external specification**, a precise description of behaviour from the end user's view. Except on small programs it is **normally black box**: rely on the module test for white-box logic coverage. Derive cases by analysing the specification with the chapter 4 methods (equivalence partitioning, boundary-value analysis, cause-effect graphing, error guessing); the chapter 4 examples (the `DIMENSION` statement, the exam grader, the `DISPLAY` command) are in fact external specifications, so they are function tests. Keep track of which functions have shown the most errors (principle 9), give invalid and unexpected input enough attention, and write the expected result into every case. The purpose is to expose discrepancies, not to demonstrate agreement.

## 3. System testing (pp. 119-131)

System testing is "the most misunderstood and most difficult testing process" (p. 119). It is **not** testing the functions of the complete system, which would repeat function testing. It compares the system or program to its **original objectives** (p. 120), with two consequences: it is not limited to systems, and it is **impossible if there are no written, measurable objectives**. It focuses on translation errors made when the external specification was designed. So the external specification is not the source of cases.

Given a statement of objectives there is no methodology that yields cases, other than the vague but useful guideline of writing cases that attempt to show the program inconsistent with **each sentence** in the objectives (p. 121). The book therefore gives **15 categories** (Table 6.1, p. 122) and recommends exploring all of them so as not to overlook something, though not all apply to every program. System test design takes more creativity than designing the system itself (pp. 121-122).

| Category | What it tests (pp. 123-130) |
|----------|----------------------------|
| Facility | Scan the objectives sentence by sentence; each "what" is satisfied. Often needs no computer; keep a checklist |
| Volume | Abnormally large volumes of data (an absurdly large source for a compiler, a full job queue). At least a few volume tests for every program, but do not go overboard |
| Stress | Peak load over a short time, not the same as volume (a typist: a large draft is volume, 50 words a minute is stress). A system rated for 200 planes gets 200, then a 201st, then a simultaneous mass entry. For web applications, define the audience and the maximum concurrent users. Some stress cases are "never will occur", but if they find errors the same errors may appear in realistic cases |
| Usability | How well the end user can interact; see `09-usability-testing.md` |
| Security | Try to subvert the security checks; study known problems in similar systems and attempt the same. Web applications often need more |
| Performance | Response times and throughput under stated workload and configuration; cases designed to show the objectives are **not** met |
| Storage | Memory use and the size of temporary or log files against the objectives |
| Configuration | Each type of hardware device and the minimum and maximum configuration when all combinations are too many; each operating system; each browser and OS combination for web applications |
| Compatibility / conversion | Replacement of an older system: try to generate errors while moving data and while converting; a new version must support previous data and file formats |
| Installation | The installation procedure itself, especially an automated installer, since a user's first experience is installing |
| Reliability | Only where objectives are testable: 99.97 percent uptime over a system's life cannot be tested in months or years; modest MTBF or "no more than 12 unique errors in production" objectives can |
| Recovery | Inject programming errors, simulate hardware failures and data errors, and show recovery does not work; MTTR often has an upper and lower bound, so test both |
| Serviceability / maintenance | Test every serviceability objective: service aids, storage dumps or diagnostics, mean time to debug, maintenance procedures, internal documentation |
| Documentation | Use the documentation to write the system test cases; inspect it for accuracy and clarity; encode every example in it as a case and run it |
| Procedure | Human procedures (operator, database administrator, end user), ideally tested by someone not involved in running them |

**Who performs it** (pp. 130-131): not the programmers and, of all phases, not the developing organisation. The ideal team might be a few professional system testers, one or two end users, a human-factors engineer, and key original analysts or designers (the original designers are acceptable because the program has passed through many hands). A system test is "anything goes, no holds barred", and the development organisation wants it to go smoothly and on schedule. The most economical approach may be to subcontract it to a separate company.

## 4. Acceptance and installation (pp. 131-132)

- **Acceptance**: comparing the program to its initial requirements and the current needs of its end users; usually done by the customer or end user and not the developer's responsibility. As elsewhere, devise cases that try to show the program does **not** meet the contract; if they fail to, the program is accepted. A savvy developer runs user tests earlier (see chapter 7).
- **Installation**: not about software errors but errors that occur during installation (options chosen, files and libraries allocated and loaded, valid hardware, network connectivity). The producing organisation develops these tests and ships them with the system, to be run after installation: compatible options selected, all parts present, all files created with the right contents, hardware configuration appropriate.

## 5. Test planning and control (pp. 132-135)

The major planning mistake is the tacit assumption that **no errors will be found** (principle 8): resources are grossly underestimated and the wrong definition of testing is in use. The book lists twelve components of a test plan: objectives of each phase; **completion criteria**; schedules (including, in agile methods, writing unit tests before code); responsibilities (including an arbitrator for disputes over whether a result is an error); test case libraries and standards; tools; computer time; hardware configuration; integration (the order, and scaffolding responsibility); tracking procedures (including finding error-prone modules); debugging procedures; and **regression testing** (rerunning a subset of cases after a change, because changes and corrections are much more error prone than the original code).

## 6. Test completion criteria (pp. 135-139)

**Two bad criteria** (p. 135). "Stop when the scheduled time expires" can be satisfied by doing nothing. "Stop when all the cases execute without detecting errors" is independent of the quality of the cases and subconsciously encourages writing cases unlikely to find errors, because people are goal-oriented.

**Three better categories:**
1. **Methodology-based** (not the best, pp. 135-136): define completion as cases derived from named techniques, for example module test complete when cases come from multiple-condition coverage and boundary analysis of the interface specification and all resulting cases are eventually unsuccessful; function test from cause-effect graphing, boundary analysis, and error guessing. Three problems: unusable where no methodology exists (system test), subjective (no way to verify rigour), and it dictates method without setting a goal. Apply only where the tester has proven ability with the methods.
2. **Error-count-based** (the second category, "perhaps the most valuable", pp. 136-139): the phase is done when a predefined number of errors has been found (for a system test, for example, 70 errors or three months, whichever comes later). It needs three estimates: total errors, the share findable by testing, and the share originating in each design process and likely found in each test phase. Industry averages put errors at 4 to 8 per 100 statements at the end of coding, before inspection (p. 137), and in large programs about 40 percent are coding and logic design errors (p. 137).
3. **Detection-rate-based** (p. 139): plot errors found per unit time (Figure 6.5). Still finding many errors late (the seventh week) means stopping would be imprudent even if the count is reached; a steep drop may mean the phase is picked clean, though check whether it is lack of computer time or exhaustion of cases. Figure 6.6 shows a project that switched phases at the wrong time.

**Worked example** (pp. 137-139): a 10,000-statement program with 5 errors per 100 statements remaining after inspections gives about 500 errors, of which 200 are coding and logic design and 300 design errors; targets of 98 percent and 95 percent give 196 and 285. Table 6.3 spreads detection: module test 65 percent of coding errors and 0 of design errors; function test 30 and 60; system test 3 and 35. Resulting criteria: module testing complete at **130** errors found and corrected; function testing at **240** or four months, **whichever is later**; system testing at **111** or three months, **whichever is later**. The "whichever is later" clause is deliberate: reaching the count early suggests the estimate was low, not that the program is clean. If fewer than 240 errors remain, the phase can never finish; the remedy is an outsider who judges whether the cases are inadequate or excellent with too few errors to find (pp. 138-139).

**The book's best advice** (p. 139): a combination. For the module test, probably the first (request particular design methods). For function and system tests, stop when a predefined number of errors is found or the scheduled time has elapsed, whichever is later, **provided** the errors-versus-time graph shows the test has become unproductive.

## 7. The independent test agency (p. 141)

Principles 2 and 3 at the organisational level: the test organisation should be as far removed as possible from the development organisation in company structure, and preferably not part of the same company, which would still be subject to the same management pressures. A separate company may test whether the developer was the system's user or a third party. Advantages the book notes: increased motivation in testing, a healthy competition with the developers, removal from the development organisation's management control, and specialist knowledge.
