# The self-assessment test (chapter 1, pp. 1-4)

Page numbers are the 3rd edition's printed pages.

The book opens by asking you to write test cases for a short program, then scoring them. Its point (p. 4): testing even a trivial program is not easy, which is the case for the rest of the book; the task can be daunting, but adequate testing is achievable, and the book teaches how. The chapter's own definition of testing (p. 2): a process designed to make sure code does what it was designed to do and, conversely, that it does not do anything unintended.

## The specification (p. 2)
A program reads three integers as the side lengths of a triangle and reports whether it is scalene, isosceles, or equilateral. Nothing is said about zero, negatives, decimals, too few values, or triples like 1, 2, 3 that satisfy "no two sides equal" but describe no triangle.

## The fourteen checks (p. 3, paraphrased)
Questions 1 to 13 represent errors that actually occurred in different versions of this program (p. 4); the fourteenth is about the tester.

1. A valid scalene triangle (not a degenerate triple such as 1-2-3 or 2-5-10).
2. A valid equilateral triangle.
3. A valid isosceles triangle (not 2-2-4, which is not a triangle).
4. At least three isosceles cases covering all three positions of the equal pair (3-3-4, 3-4-3, 4-3-3).
5. A side of zero.
6. A negative side.
7. Three positive integers where two sum to exactly the third (1-2-3); a program that calls it scalene has a bug.
8. All three orderings of that degenerate case.
9. Three positive integers where two sum to less than the third (1-2-4, 12-15-30).
10. All three orderings of that case.
11. All three sides zero.
12. At least one non-integer case (2.5, 3.5, 5.5).
13. At least one wrong-count case (two values instead of three).
14. For every case, the expected output written down beside the input.

**Calibration** (p. 4): highly qualified professional programmers average only about 7.8 out of 14. A full score does not guarantee finding all possible errors; it means the set should expose at least the errors that have occurred in this program. **[derived]** The remark that the first cases come by instinct and the rest need deliberate method is the pair's reading, not the book's.

## How the pair uses it
- **Designer**: after drafting cases for any subject with a similar shape (a small function with a short spec), ask the same questions in the same spirit: every position of a symmetric condition, every degenerate boundary in every ordering, zero and negative and non-integer and wrong-count inputs, and an expected result beside every case (check 14 is C1 in the Standard).
- **Critic**: when reviewing a suite for a small function, run the 14 checks (or their analogues for the subject) as a calibration and report the count, alongside the Standard checks. State which checks have no analogue for the subject.
- The checks are specific to the triangle program. For other subjects use the **pattern**: all orderings, both sides of every edge, the degenerate and the empty, the wrong type, the wrong count.
