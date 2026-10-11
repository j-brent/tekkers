# Usability (user) testing (chapter 7, pp. 143-155)

The chapter opens by calling usability testing "an important category of system test cases" that looks for human-factor problems (p. 143). It is also the home of the "usability" category in the chapter 6 system-test list (`03-higher-order-testing.md`). Page numbers are the 3rd edition's printed pages; the wording is paraphrase.

## What it is (pp. 143-146)
- Analysis of human factors is "a highly subjective matter" (pp. 143-144), so the chapter gives a question list to derive test considerations from.
- Usability or user-based testing is **basically a black-box technique** (p. 145): it looks for places where the program does not behave according to its specification from the user's side, with no concern for internal structure. (Chapter 11 describes it as mostly white-box for mobile devices, p. 219; the two chapters disagree, and this file follows chapter 7.)
- It is more than seeking opinions. Focus groups for opinions come **after** errors are found and fixed and are marketing; usability testing occurs earlier and is more involved (p. 146).

## The twelve questions (pp. 144-145), paraphrased
1. Is each interface tailored to the intelligence, education, and environmental pressure of the end user?
2. Are outputs meaningful, not insulting, and free of computer gibberish?
3. Are error messages straightforward? (The book's examples of bad ones: a raw abend code; "An unknown error has occurred".)
4. Does the whole set of interfaces show conceptual integrity: consistent syntax, conventions, semantics, format, style, abbreviations?
5. Where accuracy is vital (online banking), is there enough redundancy in the input (account number, name, PIN)?
6. Are there too many options, or options unlikely to be used?
7. Is every input acknowledged at once (a click changes the control; a long operation shows a message)? Testing this is sometimes called component testing.
8. Is the program easy to use? Is input case-sensitivity made clear? Is it clear how to return to the main menu, and move up or down a level?
9. Is the design conducive to user accuracy? Count the errors users make, and whether each was an inconvenience or caused a failure.
10. Are user actions easily repeated in later sessions, so the user learns to be more efficient?
11. Did the user feel confident, and satisfied with the result?
12. Did the software live up to its design promise: does it perform according to its specification from the user's perspective?

## The process (pp. 146-147)
- Begin with a **plan** (and consult the principles in Table 2.1).
- Establish **practical, real-world, repeatable exercises** for each user, presenting all aspects of the software, perhaps in varied or random order. The book's example scenarios for a customer-tracking application: locate and modify a record, create a record, delete a record, generate and print a list, export and import contacts, add a photograph, save a custom report, customise the menus.
- **Observers** document the experience as each task is performed; afterwards an **interview or written questionnaire** captures the user's perception of usage versus specification.
- Write **detailed instructions** so each user starts with the same information presented the same way, or the test is coloured.

## Test user selection (p. 147)
Multiple tests from the same users, to test recall between sessions, as well as tests from multiple users. Software for a specific industry or user type should be tested by **expert users** familiar with that class of application; software for a general market (mobile software, general web pages) may be tested by users picked at random ("hallway testing"). The summary (p. 154) adds the reason to include random, unfamiliar users: expert users may avoid areas that might cause problems because they know how the software is supposed to work.

## How many users (pp. 148-150)
The book gives Nielsen's formula for the share of usability problems found: **E = 100 × (1 − (1 − L)^n)**, where n is the number of testers and L the share of problems one tester finds. With **L = 31 percent**, Figure 7.1 shows about **83 percent** found by **5** testers; the curve approaches but never reaches 100 percent. The chapter then gives caveats (pp. 149-150): the work dates from the early 1990s; some researchers question "three to five is enough"; Nielsen himself says the number depends on budget and system type (critical systems need closer scrutiny) and on how complex the system is; different users find different kinds of errors. Test, evaluate, change, and test again with a new group.

## Gathering data (pp. 150-152)
Videotape with a **think-aloud** protocol (and follow up afterwards); the drawback is an unnatural environment. **Remote testing** in the user's own setting, with software capturing keystrokes and task times (or users writing down start and end times). **Eye tracking**, sophisticated and of debated value, mainly where fast, accurate response matters.

## Questionnaire design (pp. 152-153)
Plan it to return the information the test needs. Prefer answers that can be counted: yes/no, true/false, or agree/disagree on a scale (the book's example is 1 to 5). Pair a negatively worded question with a positively worded one to check the user understood. Group questions by software area or task. Statistical software helps with large user pools; a spreadsheet is enough for a few users.

## When is enough, enough (pp. 153-154)
Test in stages as each segment is finished, and design **component tests** of interactive pieces early. The number of users should follow system complexity and early results: if three to five representative users struggle to navigate to the task screens, the interface needs more design work. Conversely, if no tester finds any problem, the pool is probably too small. The book ties this to **principle 6** (checking what the program should not do is half the battle): if testing seems to run too smoothly, it is time for more tests. There is no formula for how many tests per user or iterations.

## How the pair uses it
- **Designer**: for a user interface or user-facing flow, add cases from the twelve questions (for example, each invalid input produces a message the user can act on, and each input is acknowledged) with the expected result written first. State plainly which parts need real users and cannot be automated.
- **Critic**: if a suite claims to cover usability, look for task scenarios with written instructions and recorded observations, not only functional assertions. **[derived]** Do not penalise a unit-test suite for lacking usability tests; R8 applies to system-level suites.
