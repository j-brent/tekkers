# Test-case design (chapter 4, pp. 41-85)

Complete testing is impossible, so every test set is a subset. The chapter is about picking the subset with the highest chance of exposing the most errors. Random input is the worst available answer. Page numbers are the 3rd edition's printed pages.

## Contents
1. White-box coverage criteria
2. Equivalence partitioning
3. Boundary-value analysis
4. Cause-effect graphing
5. Error guessing
6. Putting the techniques together

---

## 1. White-box coverage criteria (pp. 43-49)

The chapter argues about one running example (Figure 4.1, p. 43): a small method `foo(A, B, X)` with two decisions. The first fires when `A>1` **and** `B==0` (then X is divided by A); the second fires when `A==2` **or** `X>1` (then X is incremented). That is two decisions, four conditions, four paths, and eight combinations of condition outcomes.

Five criteria, each repairing a hole in the one before.

| Criterion | Requirement | Hole it leaves |
|-----------|-------------|----------------|
| **Statement** (p. 43-44) | Every statement executes at least once | One case (A=2, B=0, X=3, path ace) executes everything yet misses an `and` that should be an `or`, a second test that should read `X>0`, and the path where X is untouched. The book calls it so weak it is generally useless. |
| **Decision / branch** (pp. 44-45) | Every decision comes out true and false at least once, and every entry point is invoked (so it includes statement coverage) | Two cases suffice (paths ace and abd, or acd and abe), but only about a 50 percent chance the unchanged-X path is explored, and a wrong second decision (`X<1` for `X>1`) goes unseen. Ignores the conditions inside a compound decision. |
| **Condition** (pp. 45-46) | Every condition inside every decision takes every outcome at least once, and every entry point is invoked | Does not always imply decision coverage: two cases (A=1,B=0,X=3 and A=2,B=1,X=1) cover all condition outcomes but only two of four decision outcomes. |
| **Decision/condition** (p. 46) | Both of the above | Masking (below) can still hide conditions. |
| **Multiple-condition** (pp. 47-49) | Every possible combination of condition outcomes in each decision, and every entry point | The most complete of the five; satisfies the other four. For Figure 4.1: eight combinations, coverable with four cases, which still miss one path (acd). A decision such as `x==y && length(z)==0 && FLAG` needs eight cases though it has only two paths. "Possible" is the book's word: some combinations cannot be built. |

**Masking** (pp. 46-47): a compiler splits a compound decision into separate machine-level branches (Figure 4.2), and a false `and` operand or a true `or` operand means later conditions need not be evaluated. So errors in logical expressions are not necessarily revealed by condition or decision/condition coverage. Only enumerating combinations exposes them.

**Minimum criterion** (p. 49): with one condition per decision, invoke every outcome of every decision and every entry point; with several conditions per decision, cover every possible combination of condition outcomes in each decision and every entry point.

## 2. Equivalence partitioning (pp. 49-55)

A well-chosen case does two things (p. 50): it reduces by more than one the number of other cases needed to reach a predefined goal of "reasonable" testing, and it covers a large set of other possible cases. The second idea gives the partition of the input domain into classes where one representative value is, as far as you can reasonably assume, equivalent to any other. The first idea then gives a minimal set of cases covering the classes.

**Step 1: identify classes** (pp. 51-52). Take each input condition (usually a phrase in the spec) and split it into **valid** and **invalid** classes. The invalid half is the one people skip (principle 5). If you have reason to think the program treats members of a class differently, split the class.

| If the spec says | You have |
|------------------|----------|
| a range ("1 to 999 items") | one valid class, two invalid (below, above) |
| a count ("one through six owners") | one valid, two invalid (none, more than six) |
| a set handled case by case ("BUS, TRUCK, TAXICAB, PASSENGER, MOTORCYCLE") | one valid class per member, one invalid class |
| a must-be ("first character must be a letter") | one valid, one invalid |

**Step 2: cover them** (p. 52). Number every class. Until all valid classes are covered, write a new case covering **as many uncovered valid classes as possible**. Until all invalid classes are covered, write a case covering **one, and only one, uncovered invalid class**. Erroneous-input checks mask each other: for "book type (HARDCOVER, SOFTCOVER, LOOSE) and amount (1-999)", the case `XYZ 0` has two errors, but the program will probably report the book type and never examine the amount.

**Worked example** (pp. 52-55): a cut-down Fortran `DIMENSION` statement. Table 4.1 (p. 54) numbers the classes up to 43. One valid case, `DIMENSION A(2)`, covers classes 1, 4, 7, 10, 12, 15, 24, 28, 29 and 43; the invalid classes then take one case each, and the classes are covered by **17 test cases** in all (p. 55).

**Blind spot** (p. 55): equivalence partitioning still overlooks certain high-yield cases. Boundary-value analysis and cause-effect graphing cover many of those gaps.

## 3. Boundary-value analysis (pp. 55-61)

Boundary conditions are the situations directly on, above, and beneath the edges of input **and output** equivalence classes (p. 55). Two differences from partitioning: choose elements so that **each edge** of a class is tested, rather than any representative; and derive cases from the **result space** as well as the input space. It is more a state of mind than a cookbook. Six guidelines (p. 56):

1. **Input ranges**: both ends and just beyond both ends. A domain of -1.0 to 1.0 gives -1.0, 1.0, -1.001, 1.001.
2. **Input counts**: minimum, maximum, one below, one above. A file of 1 to 255 records gives 0, 1, 255, 256.
3. **Output ranges**: apply guideline 1 to results. A FICA deduction ranging $0.00 to $1,165.25: force both, then see whether a negative deduction or one above the maximum can be forced.
4. **Output counts**: a display of at most four abstracts: force zero, one, four, and try for five.
5. **Ordered sets** (sequential file, linear list, table): the first and last elements.
6. **Everything else**: use ingenuity to find other boundaries.

Output boundaries are a different set of circumstances from input boundaries (the book's example is a sine routine), and it is not always possible to produce a result outside the range, but the attempt is worth making.

**The triangle** (p. 57): partitioning yields two classes and two cases such as 3-4-5 and 1-2-4. Boundary analysis adds 1-2-3, exactly on the edge. If the code says `A+B>=C` where the spec says `A+B>C`, the program reports a valid scalene triangle and the error is found.

**The MTEST exam grader** (pp. 57-61): the book's longer example reads the spec for input conditions and then output reports, and reaches **42** boundary cases, among them: empty input file, missing title, 1-character and 80-character titles, number-of-questions of 0, 1, 50, 51 and 999 (something changes at each multiple of 50), one answer record too many and too few, 0, 1, 200 and 201 students, all students tied, a grade of 0, and the numbers of students or questions that just fit, and just overflow, one report page. It closes: boundary conditions may be very subtle, and finding them takes thought.

## 4. Cause-effect graphing (pp. 61-80)

Partitioning and boundary analysis do not explore **combinations** of inputs (MTEST might fail when questions times students exceeds some limit), and trying all combinations is astronomical. Cause-effect graphing picks a high-yield set systematically, and as a side effect shows incompleteness and ambiguity in the spec (p. 61).

**Procedure** (p. 62):
1. Divide the spec into workable pieces (one item placed in a shopping cart, one menu tree, one navigation sequence).
2. Identify **causes** (a distinct input condition or an equivalence class of inputs) and **effects** (an output condition or a system transformation, a lingering effect on state); number each.
3. Translate the semantics into a Boolean graph linking causes to effects (identity, not, or, and; Figure 4.5, p. 63).
4. Annotate with **constraints** for combinations that cannot occur because of syntactic or environmental limits.
5. Trace the graph into a limited-entry **decision table**; each column is a test case.
6. Convert the columns into test cases.

**Worked example** (pp. 63-80): the `DISPLAY` memory command yields 37 cause-effect cases (one, case 22, is impossible given actual storage size, p. 78). The conversion from graph to table is the hardest part, but it is algorithmic and tools exist (p. 80). The technique has the expected result built in (each column lists effects present and absent) and prompts the search for unwanted side effects (p. 80).

**What it finds in the spec** (pp. 78-79): building the graph showed the spec's claim that every output line has four words cannot be true when the start address is less than 16 bytes from the end of memory.

**Limits** (p. 79): it does not on its own verify every value displayed or explore boundaries well. Folding boundaries into the graph (two causes instead of `hexloc2>=hexloc1`) makes the graph and the case count balloon, so do a **separate boundary analysis** and then blend: the 23 boundary conditions for `DISPLAY` were absorbed into the 37 cases by choosing operand values, with no extra case (p. 80).

## 5. Error guessing (pp. 80-82)

No procedure; it is intuitive and ad hoc (p. 81). Enumerate error-prone situations and write cases from the list. A 0 in the input is error-prone (and outputs forced to 0). "None" and "one" are error-prone where the count varies (empty list, a one-entry list). So are assumptions the programmer may have made about what the spec omitted, by accident or because the writer thought it obvious.

The book's examples:
- **Sorting** (p. 81): empty list, one entry, all entries equal, already sorted.
- **Binary search** (p. 81): one entry, table size a power of 2, size one less or one greater than a power of 2.
- **MTEST** (p. 82): blank as an answer; a type-2 record among type-3 records; a record without a 2 or 3 in the last column that is not the title; two students with the same name or number; an even and an odd number of students (the median differs); a negative number of questions.
- **DISPLAY** (p. 82): partial second operand (`100-`, `100.`), an extra operand, leading zeros.

## 6. The strategy (pp. 82-83)

None is sufficient alone. Run them in the order in `00-the-standard.md` section 5 (ST1 to ST5): cause-effect if combinations exist; boundaries always, for inputs and outputs; equivalence classes for input and output to fill gaps; error guessing; then examine the logic against a stated criterion (decision, condition, decision/condition, or multiple-condition) and add cases unless the combination is impossible. The book's own verdict: it does not guarantee that all errors are found, it is a reasonable compromise, and it is a considerable amount of hard work. When to deviate: the module-testing emphasis is reversed (`02-module-testing.md`), and a system test takes its cases from the objectives (`03-higher-order-testing.md`).
