# Module (unit) testing (chapter 5, pp. 85-111)

For programs above roughly 500 statements or 50-plus classes (p. 85), the question stops being how to design a case and becomes how to structure the testing. The goal of a module test is not to show the module meets its spec; it is to show the module contradicts it, if it does (p. 85). Page numbers are the 3rd edition's printed pages.

## Why start small (p. 85)
- It manages the combined elements of testing: attention goes to one small unit at a time.
- Debugging is easier: an error found is known to be in a particular module.
- It introduces parallelism: many modules can be tested at once.

A module test compares the module against its functional or interface specification. The chapter treats three things: how cases are designed, the order of testing and integration, and advice on performing the tests.

## Designing module tests (pp. 86-96)

**You need two things**: the module's specification and its source code (p. 86). **The order flips here**: module testing is largely white-box, because white-box testing becomes less feasible as units grow and because later processes target different errors (such as failing the users' requirements). The procedure is: analyse the module's logic with one or more white-box methods (the coverage criteria in `01-test-case-design.md`), **then supplement with black-box methods applied to the module's specification**.

**Worked example** (pp. 86-97): a `BONUS` module adds $2,000 to the salary of every employee in the department(s) with the largest sales, except that an eligible employee already earning $150,000 or more, or a manager, gets $1,000 instead. Inputs are an employee table and a department table; the module returns error code 0 (success), 1 (either table is empty) or 2 (no employees in an eligible department). The book builds the white-box cases first (multiple-condition coverage), then lists **24 boundary conditions** from the interface specification; it discards three as impractical and finds that 11 of the remaining 21 are not already covered. It adds **three** more cases (Figure 5.6, p. 97) rather than merging them into the existing ones, because merging could silently upset the multiple-condition coverage already achieved (p. 96). One condition came from error guessing: a maximum-sales department with no employees followed by another with employees, to see whether the module wrongly stops at the error code. The expected result of one added case states that the table sizes and the department table are **unchanged**, which is a check for side effects.

## Incremental versus non-incremental (pp. 96-100)

The manner in which modules are combined affects the form of the test cases, the tools, the order of coding and testing, the cost of generating cases, and the cost of debugging (p. 97).

- **Non-incremental (big bang)**: test every module alone, each with a purpose-built **driver** (feeds cases, shows results) and **stubs** (stand in for what it calls), then combine them.
- **Incremental**: test the first modules alone, then combine each new module with the already-tested set before testing it.

The book's reasons to prefer incremental (pp. 99-100), using a six-module example: it needs less scaffolding (non-incremental needs five drivers and five stubs, bottom-up five drivers and no stubs, top-down five stubs and no drivers, p. 99); interface errors surface as soon as modules meet; debugging is easier because a new error is probably in the module just added; and testing is more thorough because the real module in place of a stub may trigger a condition its own module test missed. The cost is machine time.

## Top-down versus bottom-up (pp. 101-109)

- **Top-down**: start at the top module with stubs below; the next module is any whose caller has been tested.
- **Bottom-up**: start with terminal modules (calling nothing), each with a driver; the next module is any whose callees have all been tested.

Table 5.3 (p. 109):

| | Advantages | Disadvantages |
|---|-----------|---------------|
| Top-down | good if major flaws are near the top; once I/O is in, cases are easier to represent; an early skeletal program supports demonstrations and morale | stubs must be written and are often more complicated than they look; before I/O exists, representing cases in stubs is hard; test conditions may be impossible or very hard to create; observing output is harder; it suggests design and testing can overlap; it defers completion of testing some modules |
| Bottom-up | good if major flaws are near the bottom; test conditions are easier to create; results are easier to observe | drivers must be written; the program does not exist as an entity until the last module is added |

There is no evidence that major flaws occur more often at the top or the bottom, so the first advantage on each side cancels. The decision should weigh the table against the program at hand; lacking one, the serious fourth top-down disadvantage plus tools that remove the need for drivers but not stubs give **bottom-up the edge** (p. 108). Top-down and bottom-up are not the only incremental strategies.

## Performing the test (pp. 109-111)
- **Test the tests**: when actual and expected results differ, either the module is wrong or the expected result is. Review or inspect the cases **before** running them (pp. 109-110).
- **Use tools** where they help: some eliminate drivers; flow-analysis tools list paths, unreachable code, and variables used before assignment (p. 110).
- **Define the expected result** as a necessary part of each case, and **look for side effects** by checking after the run the inputs that were meant to stay unchanged (p. 110).
- **Swap modules**: the programmer of the calling module is a good tester of the called one; debugging stays with the original programmer (p. 110).
- **Keep the cases** in a form that can be reused (p. 110, principle 7).
- **Chase the clusters**: modules with an abnormally high error count probably hold more; give them further module testing and possibly another walkthrough or inspection (p. 110, principle 9).
- The purpose is to demonstrate errors, not that the module functions (p. 110). Summary (p. 111): module testing is largely white-box and a thorough design will include incremental strategies, top-down as well as bottom-up.
