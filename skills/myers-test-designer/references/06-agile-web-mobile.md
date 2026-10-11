# Agile, internet, and mobile testing (chapters 9, 10, 11, pp. 175-225)

The 3rd edition applies the same principles to three settings: tests written before code (agile and Extreme Programming), internet applications, and mobile applications. Nothing in the method changes; what changes is when the tests are written and what the extra sources of failure are. Page numbers are the 3rd edition's printed pages. Chapter 7 (usability) is in `09-usability-testing.md`.

## Contents
1. Agile testing and Extreme testing (ch. 9)
2. Internet applications (ch. 10)
3. Mobile applications (ch. 11)
4. What the pair takes from these chapters

---

## 1. Agile testing and Extreme testing (ch. 9, pp. 175-191)

**Agile testing** (p. 178) is collaborative: customers help define acceptance tests through use cases and program attributes; developers work with testers to build harnesses that test automatically. Testing is not a phase but is integrated with development. Developers write the **unit tests first**; these are **failure tests**, designed to make the software fail a requirement, which tests the test before any code passes it. Automated testing is preferred, since cycles are short and manual testing is slow and can itself introduce bugs (pp. 178-179). Testers are there to give feedback, not to point fingers (p. 179).

**Extreme Programming's twelve practices** (Table 9.2, pp. 182-183): planning from user stories; small incremental releases; system metaphors; simple designs (the simplest that passes the unit tests); **continuous testing** (unit tests before the code module; a unit is not done until its test passes; the program is not done until all unit tests pass and acceptance tests are complete); refactoring (rerun all unit tests after any); pair programming; collective code ownership; continuous integration; a forty-hour week; an on-site customer; coding standards.

**XP testing** (p. 183): continuous testing is central, and unit testing is the bulk. Unit tests are devised to make the software fail; only if the tests detect errors can you begin correcting the code, and passing tests give the developer and the customer confidence.

**Extreme Testing, unit tests** (pp. 185-186): two rules: every module has a unit test **before** coding begins, and every module passes its unit test before release. The tests are kept in a repository so they can be rerun.

**Extreme Testing, acceptance tests** (pp. 186-187): derived from the customer's user stories; one story can need several tests; the **customer** runs or specifies them; they may or may not be automated. A program can pass every unit test and still fail acceptance (p. 187), which is the same point as the chain of translations in chapter 6.

**Worked example** (pp. 187-191): a `check4Prime` method tested with JUnit (Table 9.4, p. 190).

**What the book does not say.** It does not describe how to choose the unit tests beyond "make the software fail". For choosing them, use chapter 4 (`01-test-case-design.md`).

## 2. Internet applications (ch. 10, pp. 193-211)

The goal is unchanged (p. 193): uncover errors before deployment. The techniques of the early chapters apply (p. 194).

**Architecture** (pp. 195-196, 201): three tiers treated as black boxes with defined interfaces: **presentation** (the web server; the look and feel), **business** (application server: transaction processing, authentication, data validation, logging), and **data** (database, sometimes an authentication server). The client side (browsers, devices) is not an official tier but matters.

**Challenges** (pp. 196-198): a large and varied user base (skills, browsers, systems, devices, connection speeds); the business environment (tax, shipping, financial transactions, third-party systems); locales (languages, time zones, currency); security (denial-of-service, stolen card data); and a **test environment that duplicates production**, which is costly and usually underbudgeted.

**Strategy** (pp. 200-201): you need a **specification** of expected functionality and performance, or you cannot design tests. Components built in-house get module tests and code reviews, and are integrated only after they meet the spec. Purchased components get system tests independent of your application, mostly black-box. Divide and conquer: test each tier on its own before system testing (p. 202).

**What to test, by tier** (Table 10.1 p. 198, Table 10.2 p. 202):

| Presentation | Business | Data |
|--------------|----------|------|
| fonts across browsers; links valid; graphics resolution and size; spelling and grammar; cursor position and default button on page load; consistent feedback; domain terms and style | sales tax and shipping calculation; documented response times and throughput; transactions complete; failed transactions roll back; data collected correctly | database operations meet performance goals; data stored correctly and accurately; recovery from current backups; failover; encryption of sensitive data; back-end data-entry routines |

**Presentation layer** (pp. 203-205): three areas: *content* (aesthetics, fonts, colours, spelling, accuracy of information, defaults), *website architecture* (broken links, missing pages and graphics; a unit test can check each page, and it belongs in regression; white-box ideas apply because pages have decision points and paths), and *user environment* (browser and operating-system combinations; client-side scripting; marketing may certify only certain browsers, which cuts testing but may not be a smart business decision).

**Business layer** (pp. 205-208): white-box for in-house components, black-box for third-party ones. A system test here mimics the steps of a real purchase (search, fill the cart, check out). Always test: *performance* against written response-time and throughput specs, using stress testing with a realistic user visit (not just loading the homepage), and confirm the infrastructure is not itself the bottleneck; *data validity* (length and format of phone numbers, identifiers, currencies, e-mail addresses, card numbers; see chapters 4 and 5 for how); and *transactions*, which must work 100 percent of the time, covering the whole transaction as the spec defines it, including external services such as card validation, banking, and address verification, which you must not assume work.

**Data layer** (pp. 208-211): *response time* of individual database operations (not whole transactions), *data integrity* (truncation, precision, time zones, character sets, up-to-date reference tables for tax, zip codes, time zones), and *fault tolerance and recoverability* (the objective of recoverability testing is to create a scenario in which you cannot recover the database; try to exceed the specified MTBF and MTTR; test failover and write-in-progress failures).

## 3. Mobile applications (ch. 11, pp. 213-225)

The book scopes this to **network-based applications on cellular or satellite links**; stand-alone games are out of scope (p. 214). Its underlying philosophy, restated (p. 214): tests should show where the application does **not** work for the use cases, for example when the carrier's network is slow or unavailable.

**Environment** (Table 11.1, p. 215): connectivity (provisioning, speed, latency, availability, reliability), device diversity (browsers, runtimes), device constraints (memory, processor, screen, operating systems, multitasking, cache), input devices (touch, stylus, buttons), and installation and maintenance (install, uninstall, patch, upgrade).

**Four challenge categories** (pp. 215-219): device diversity (choose a reasonable subset of devices to support and test; use emulators first but real devices eventually); carrier network infrastructure (RF protocols with IP as payload; transcoders and proxies that compress, encrypt, block or strip content, so UI can differ by carrier); scripting (real devices usually mean manual scripts; emulators can be scripted); usability (see `09-usability-testing.md`; the chapter describes it as mostly a white-box approach on this platform, which differs from the black-box description in chapter 7).

**Test categories** (Table 11.2, p. 221): install and uninstall; network loss, restoration, weak signal; incoming call or message (accept, reject, resume, initiate); low memory; key mappings; feedback to keypresses within design specs; exiting gracefully; charging; battery (low battery, drain rate, battery removed); device interaction (CPU and memory use). Test for loss of connectivity mid-transfer: does a purchase occur twice, is the session reinitialised cleanly, is data corrupted (p. 220). Test the back end (tiers 2 and 3) separately from the device, using function testing (p. 220).

**Real devices versus emulators** (Table 11.3, pp. 222-225): emulators are cheap, scriptable, and good for most functional and regression testing; real devices find device-specific bugs, responsiveness, carrier behaviour, and UI consistency, but are costly and manual. Do the bulk on emulators and finish on devices. Write manual scripts as **generic actions** (Table 11.4, p. 224: "initiate SMS message", never "press OK") so one script runs on many devices. Treat written scripts and results like source code (backup, change control) and delete scripts that fail to add value (p. 225).

## 4. What the pair takes from these chapters

- **[derived]** Tests-first (ch. 9) is the designer's mode when the code does not exist: the cases are the specification made executable, and writing them resolves ambiguity. The chapter 4 techniques still pick the cases; the unit tests should be *failure tests* with expected results written first (principle 1).
- Web and mobile subjects: the critic's process question (R6) is *which tier or layer* the cases target; check that business-layer cases do not rest on the presentation layer, and that third-party components got independent system tests.
- Look for the use-case and environment items the chapters name (loss of connectivity, interrupted transfers, data format and length, response times against a written spec) as seeds for error guessing (ST4). Treat them as seeds, not as a checklist the book requires.
