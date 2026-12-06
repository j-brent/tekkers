# Inspections, walkthroughs and reviews (chapter 3, pp. 19-40)

Page numbers are the 3rd edition's printed pages.

Reading code is a testing technique with its own procedure. Human reading and machine execution find different kinds of error, so dropping either lowers the detection rate. Inspections and walkthroughs typically find 30 to 70 percent of the logic-design and coding errors eventually found (p. 21); they are not effective at high-level design errors such as requirements analysis mistakes (p. 21).

## Why read (pp. 19-22)
- Errors found earlier cost less and are corrected more reliably.
- Once machine testing starts, urgency rises and fixes made under pressure add errors faster than fixes made calmly in review.
- Payoff is highest on **modified** code: changing a program is more error-prone, statement for statement, than writing it new.

## The code inspection (pp. 22-24)
- **Roles**: moderator (competent programmer, not the author; schedules, leads, records every error, ensures they are fixed); programmer (narrates; fixes afterwards, never during); designer (if different from the programmer); test specialist (brings the chapter 4 habits).
- **Two activities**: the programmer narrates the logic statement by statement while others ask questions (many errors are found by the programmer while explaining); then the program is walked against a checklist of historically common errors.
- **Mechanics** (p. 23-24): materials out several days ahead; 90 to 120 minutes (p. 24); about 150 statements an hour (p. 24); no outside interruptions; results stay among participants (use for evaluating people and the process dies); an egoless author; the group finds errors, it does not solve them.
- **Side benefits**: feedback on style, learning from others' mistakes, and knowing which sections are error-prone, which is where P9 says to aim machine testing.

## The error checklist (pp. 25-36; summary tables 3.1 and 3.2, pp. 35-36)
Seven categories (data reference p. 25, data declaration, computation p. 28, comparison p. 29, control flow p. 31, interfaces p. 32, input/output and other checks p. 33), compiled from real defects, about errors rather than style; largely language-independent; extend it with your language's and team's history.

- **Data reference**: the most frequent error is a variable referenced before it has a value; array subscripts in bounds and integer; dangling references; aliasing under different attributes; record layout mismatches; off-by-one in indexing and strings; unmet inheritance requirements.
- **Data declaration and computation**: every variable declared and defaults understood; arrays and strings initialised correctly; confusingly similar names; mixed-mode arithmetic and silent integer truncation (1/2 gives 0); overflow or underflow in intermediate results; division by a possibly-zero divisor; binary representation (ten times 0.1 is rarely exactly 1.0); values escaping their meaningful range.
- **Comparison**: comparisons between inconsistent variables; mixed-mode comparisons; wrong comparison relationships; `2<i<10` is not "i between 2 and 10" and must be written `(2<i) && (i<10)` (p. 30); Boolean expressions that are wrong or mixed with comparisons; base-2 fractions compared for equality; how the compiler evaluates Boolean expressions.
- **Control flow**: will every loop terminate; can a loop be skipped entirely and is that intended; off-by-one iteration counts; non-exhaustive decisions ("not 1 and not 2, therefore 3").
- **Interfaces**: parameter counts, order, types, sizes, and **units** (degrees for radians); input-only arguments quietly modified; globals declared consistently everywhere.
- **Input/output**: file attributes and open statements; format specs agreeing with I/O statements; every file opened before use and closed after; end-of-file and I/O errors handled.
- **Other checks**: spelling and grammar in printed text; variables referenced once or never; every compiler warning read; input validated at all (robustness); and the check that finds the costliest errors: **is a function simply missing?**

**[derived]** Using the checklist for case design: each category names an error class a test can aim at (comparison errors point to boundary cases, interface units to interface cases, uninitialised data to first-use cases). When code is visible, use the categories to seed error-guessing cases (ST4).

## Walkthroughs, desk checking, peer ratings (pp. 34-39)
- **Walkthrough** (pp. 34-37): an uninterrupted one-to-two-hour meeting of three to five people (the programmer, a moderator-like person, a secretary who records errors, and a tester bringing a few paper cases); the group executes the program by hand, tracking variable state on paper or a board. Cases must be few and simple (humans are slow). The cases are a pretext: more errors surface from questioning the programmer's assumptions than from the cases.
- **Desk checking** (pp. 37-38): a one-person inspection or walkthrough. For most people relatively unproductive: undisciplined, and contrary to principle 2 (testing your own program). Swapping with a colleague helps a little but loses the synergy of a team, though it beats doing nothing.
- **Peer ratings** (pp. 38-39): about 6 to 20 programmers (6 minimum to preserve anonymity) of similar background, each contributing two of their own programs (a best and a poorer one) and reviewing four, scoring on a 1-to-10 scale. The purpose is programmer self-assessment, not finding errors, so it is not a technique for the pair to use.
