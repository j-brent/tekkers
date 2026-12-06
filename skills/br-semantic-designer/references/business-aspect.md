# Business Aspect — Reference

> Used in both modes.
> In MODE A: produces business architecture artifacts before technical design begins.
> In MODE B: analyzes the existing system's alignment with business strategy.

The business aspect is the first and most important aspect. Every architecture that fails to begin here
will eventually be redesigned — at great cost — when business reality reasserts itself.

---

## Business Architecture Framework

The framework produces six interconnected artifacts in sequence. Each builds on the previous.

### 1. Business Glossary

The shared vocabulary of the domain. This is the semantic field made explicit.

**Rules:**
- Every term used by the business (and eventually by the software) must be defined here
- Definitions are written in plain language, agreed upon by both business and technology
- Where two teams use the same word to mean different things: **document both definitions** and resolve or namespace
- Where the business uses vague terms ("customer", "product"): make explicit which definition applies where
- This is a living document — update it whenever a new term is introduced

**Output format:**
```
## Business Glossary: [Domain Name]

| Term | Definition | Context / Caveats | Owner |
|------|-----------|------------------|-------|
| Customer | A person or legal entity with an active account | Does NOT include prospects or trials | Sales |
| Order | A confirmed commitment to purchase one or more Products | Distinguished from Quote (not yet confirmed) | Commerce |
```

**Questions to ask:**
- What are the 10–20 most important nouns in this business domain?
- Which terms are used inconsistently across teams?
- Which terms have subtypes that need to be distinguished? (e.g., "User" vs "Admin" vs "Guest")
- What do developers currently call things that business people call something different?

---

### 2. Organizational Map

Who does what. Not the org chart — the *accountability map*.

**Captures:**
- Which teams are responsible for which business capabilities
- Which teams are stakeholders in this system
- Lines of communication and decision-making authority
- External partners or third parties in the ecosystem

**Questions to ask:**
- Who has P&L responsibility for this system?
- Which teams will contribute to building it? Which will consume it?
- Who has veto power over major design decisions?
- Which external parties (vendors, partners, regulators) have influence?

---

### 3. Business Capabilities Model

A hierarchical map of *what the business does*, independent of *how* it currently does it.

This is the most important artifact for aligning service boundaries with business reality.

**Key principle:** A capability is expressed as a verb phrase ("Manage Orders", "Process Payments", "Onboard Customers"). It describes *what* the business does, not *who* does it or *what system* currently does it.

**Why this matters:**
- Capabilities don't change when processes or systems change
- Service boundaries that align with capabilities are stable and coherent
- Misaligned boundaries (services that cut across capabilities) are fragile

**Structure:**
```
Level 0: Business Domain (e.g., "Commerce")
  Level 1: Major Capability Area (e.g., "Order Management")
    Level 2: Specific Capability (e.g., "Create Order", "Modify Order", "Cancel Order")
      Level 3: Sub-capability (e.g., "Validate Inventory", "Apply Promotions", "Calculate Tax")
```

**Output format:**
```
## Business Capabilities Model: [Domain]

### [Capability Area 1]
- [Capability 1.1]
  - [Sub-capability]
  - [Sub-capability]
- [Capability 1.2]

### [Capability Area 2]
...
```

**Questions to ask:**
- What are the highest-level things this business does?
- For each: what are the major sub-activities?
- Which capabilities are core differentiators vs. commodity (and therefore candidates for off-the-shelf solutions)?
- Which capabilities currently live in multiple systems? (These are integration targets)

---

### 4. Process Map

How the business executes its capabilities — the sequence of activities, decisions, and handoffs.

**Focus on:**
- Key business processes that this system will support or automate
- Decision points (where human judgment is currently required — and where it could be automated)
- Handoffs between teams or systems (these become integration points)
- Pain points and inefficiencies (inputs to the Concept Canvas Fix section)
- What triggers the process and what ends it

**For process reengineering:** Map the current state ("as-is"), then design the future state ("to-be") that the system enables. The delta between them is what the system must accomplish.

---

### 5. Systems Inventory

What already exists in the landscape.

**Captures for each existing system:**
- Name and purpose
- Owner / team responsible
- Technologies used (API type, database, language)
- Integration interfaces (what does it expose? what does it consume?)
- Known problems, limitations, or planned retirement
- Level of reliability / technical debt

**Questions to ask:**
- What systems does the new system depend on?
- What systems will depend on the new system?
- What systems does this eventually replace?
- Are there data quality or consistency problems in upstream systems that will affect this one?

---

### 6. Metrics Definition

How success is measured. Define this *before* building.

**Types of metrics:**
- **Business KPIs:** Revenue, conversion, customer satisfaction, error rates, processing time
- **Operational SLAs:** Availability, response time, throughput
- **Leading indicators:** Metrics that predict future business outcomes
- **Health metrics:** System metrics that signal problems before they become failures

**Rules:**
- Every success criterion from the Concept Canvas must map to at least one metric
- Metrics must be measurable with the instrumentation you plan to build
- Define metric owners — who is responsible for each metric?
- Define thresholds: what is good, what is acceptable, what triggers an alert?

---

## Business Aspect Analysis (MODE B)

When analyzing an existing system:

**Questions to investigate:**
1. Does a Business Glossary exist? If so, is it current and used? If not, what inconsistencies exist in naming?
2. Do service boundaries align with business capabilities? Or do single business capabilities span multiple services (fragmentation) or single services span multiple capabilities (God Objects)?
3. Are success metrics defined and instrumented? Are they aligned with actual business outcomes?
4. Is there a systems inventory? Are integration dependencies explicit and documented?
5. Do the teams responsible for this system map cleanly to its business capabilities (Conway's Law alignment)?

**Common findings in existing systems:**
- Business Glossary is implicit (everyone thinks they know what "order" means, but they don't agree)
- Service boundaries follow technical layers (not business capabilities): `OrderService`, `OrderRepository`, `OrderProcessor`, `OrderValidator` are all fragments of the same capability
- Metrics measure activity (requests per second) not outcomes (orders completed per hour)
- No documented systems inventory — integration dependencies are tribal knowledge
