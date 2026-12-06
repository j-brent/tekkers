# Design Definition Document (DDD) — Reference

> The master artifact capturing the complete design across all four aspects.
> Produced in MODE A after the Concept Canvas and Parti are validated.
> Referenced in MODE B as the target artifact to assess what's missing.

The DDD is what a "big design upfront" document would look like if done well —
except it is a living document, not a frozen snapshot.

> *"Think of these written documents as systems — structure them as you do the architecture itself."*

---

## DDD Principles

- **MECE:** Each section covers exactly one topic. Nothing is repeated. See `mece-validation.md`.
- **Cohesive:** Each section is about exactly one thing.
- **Loosely coupled:** Readers can jump to one section without reading all others.
- **Foreign key principle:** Define once; reference elsewhere. Don't copy definitions.
- **Living document:** Updated as the design evolves. Not a snapshot that becomes stale.
- **Audience-aware:** Written for multiple audiences — executives get the front matter, developers get the detail.

---

## DDD Structure

### Front Matter

```
## [System Name] — Design Definition Document
Version: [x.y]
Date: [date]
Authors: [names]
Status: [Draft / In Review / Approved]

### Document Purpose
[One paragraph: what this document is, who it's for, and what decisions it captures]

### Executive Summary
[3–5 sentences: what the system does, why it matters, and the key design decisions made]

### Glossary Reference
[Link or reference to the Business Glossary — do not duplicate definitions here]

### Revision History
| Version | Date | Author | Summary of Changes |
```

---

### Section 1: Business Aspect

**1.1 Business Context**
- What business problem does this system solve?
- What is the measurable business outcome it enables?
- How does it align with the business strategy?

**1.2 Stakeholders**
- Who are the key stakeholders? What do they care about?
- Who has authority over major design decisions?
- Who are the consumers of this system?

**1.3 Business Capabilities Supported**
- Which capabilities from the Business Capabilities Model does this system implement?
- Are any capabilities partially supported? (Document the gaps)

**1.4 Business Processes**
- Which named business processes does this system participate in?
- For each: what triggers it? What does the system do? What does it hand off?

**1.5 Success Metrics**
- What are the business KPIs this system must contribute to?
- What are the SLAs?
- How is success measured? By whom?

**1.6 Governance**
- Who owns this system?
- What approval processes are required for major changes?
- What compliance requirements apply?

---

### Section 2: Application Aspect

**2.1 Concept**
- Reference to the Concept Canvas (Accomplish / Avoid / Fix)
- The Parti (unifying concept)

**2.2 Design Principles**
- Named principles that govern all design decisions for this system
- Each principle has a name, a statement, and a rationale

**2.3 Service Map**
- Overview of all services in this system
- For each service: name, responsibility (one sentence), owner, technology stack
- Diagram showing service relationships (avoid UML formality — clarity over completeness)

**2.4 Service Specifications**
For each service:
- Responsibility: [one sentence]
- API contracts: [link to OpenAPI / AsyncAPI spec]
- Dependencies: [services this depends on]
- Consumers: [services that depend on this]
- Non-functional requirements: [latency, throughput, availability targets]
- Resilience design: [circuit breakers, retries, timeouts, dead letter queues]
- Versioning strategy: [how breaking changes are handled]

**2.5 Orchestrations**
- Which orchestrations span multiple services?
- For each: what triggers it? What is the sequence? What are the failure paths?

**2.6 Eventing**
- What events does this system publish?
- What events does it consume?
- Event schema reference for each event type

**2.7 API Guidelines**
- Naming conventions
- Versioning conventions
- Error response format
- Authentication / authorization approach

**2.8 UI Architecture**
- UI Package design
- Platform targets (web, mobile, voice, API-only)
- UI versioning strategy

---

### Section 3: Data Aspect

**3.1 Data Model Overview**
- Core entities and their relationships (domain model — not schema level)
- Entity definitions reference the Business Glossary (not duplicated here)
- Diagram: entity relationship at domain level

**3.2 Persistence Strategy**
- For each entity / data type: which persistence technology and why
- Polyglot persistence justification table

**3.3 Service Data Ownership**
- Which service owns which data?
- How is cross-service data access handled? (API only — no shared DBs)

**3.4 Data Flows**
- How does data enter the system?
- How does data flow between services?
- Where does data leave the system?

**3.5 Event Sourcing / Audit**
- Is event sourcing used? For which entities?
- What is the audit trail strategy?
- How long is data retained?

**3.6 Migrations**
- How are schema changes managed?
- What migration tooling is used?
- What is the backwards-compatibility strategy for zero-downtime deploys?

**3.7 Compliance**
- Where is PII stored? How is it protected?
- Where is PCI data handled?
- How is GDPR / data residency handled?
- How is data masked in logs?

---

### Section 4: Infrastructure Aspect

**4.1 Deployment Architecture**
- Where does this system run? (Cloud provider, regions, availability zones)
- Deployment model: containers, VMs, serverless, or hybrid?
- High-availability design

**4.2 CI/CD Pipeline**
- Pipeline stages and what runs in each
- Artifact registry and versioning
- Deployment strategy (blue/green, canary, rolling)
- Feature toggle system

**4.3 Infrastructure as Code**
- What IaC tooling is used? (Terraform, Pulumi, CloudFormation)
- Where does IaC live? (Same repository or separate?)
- What environments exist and how are they managed?

**4.4 Observability**
- Metrics: what is instrumented, what tooling, what dashboards
- Logging: structured logging format, retention, tooling
- Distributed tracing: tooling and correlation strategy
- Alerting: thresholds, escalation paths, on-call rotation

**4.5 Security**
- Authentication approach
- Authorization model
- Secrets management (no secrets in code or environment variables — use a secrets manager)
- Network segmentation
- Security scanning in pipeline

**4.6 Chaos Engineering**
- What failure scenarios are tested?
- What tooling is used?
- What is the runbook for each failure mode?

**4.7 Compliance Controls**
- Map from compliance requirements to infrastructure controls
- Evidence collection for audits

---

### Section 5: RAID Log

Running log of:
- **Risks:** What could go wrong, likelihood, impact, mitigation
- **Assumptions:** What we're assuming to be true that hasn't been validated
- **Issues:** Current problems blocking or affecting the design
- **Dependencies:** External dependencies that affect timeline or design

---

### Appendix: Decision Log

Every significant architectural decision recorded as:
```
Decision: [title]
Date: [date]
Decision makers: [names]
Context: [why this decision needed to be made]
Options considered: [what alternatives were evaluated]
Decision: [what was decided]
Rationale: [why this option over the alternatives]
Consequences: [what this decision implies or forecloses]
Status: [Active / Superseded by [decision title]]
```

---

## DDD Quality Checklist

Before distributing:
- [ ] Does each section have a clear, single focus?
- [ ] Is any information duplicated? (Violates MECE)
- [ ] Is any information missing from the four aspects? (Violates MECE)
- [ ] Does the Glossary resolve all ambiguous terms?
- [ ] Does the Service Map have exactly one service per business capability?
- [ ] Does each service have a one-sentence responsibility statement?
- [ ] Are all integration points (events, API contracts) documented?
- [ ] Is the RAID Log current?
- [ ] Does the Decision Log capture all major decisions and their rationale?
- [ ] Can an executive read only the front matter and Executive Summary and understand the system?
- [ ] Can a new developer read Section 2 and understand how to build within this system?
