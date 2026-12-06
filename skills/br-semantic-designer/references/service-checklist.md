# Service Design Checklist — Reference

> Used in both modes, particularly at the end of a design cycle.
> Run this checklist against any service before finalizing its design.
> Based directly on the governance framework in Chapter 11 of Hewitt's book.

---

## How to Use This Checklist

Work through each section for each service being designed or reviewed. A "No" or "Don't Know" answer
is not a blocker — it is a design task. Document unanswered items in the RAID Log.

---

## Service Identity

- [ ] Does the service have a name that accurately describes its single responsibility?
- [ ] Can the service's responsibility be stated in one sentence?
- [ ] Is the service bounded by a single business capability?
- [ ] Does the service name appear in the Business Glossary (or should it be added)?
- [ ] Is there a designated owner (team) for this service?

---

## API Design

1. Are all API operations named after business actions (verbs from the domain), not technical operations?
2. Is the API contract defined in a machine-readable specification (OpenAPI / AsyncAPI)?
3. Is interactive documentation available (Swagger UI or equivalent)?
4. Is the API versioned? What is the breaking-change strategy?
5. Are all operations capable of being executed independently without relying on previous invocations?
6. Is HATEOAS achievable, or at least the principle of self-describing responses?
7. Does the service offer minimal, common, and full dataset retrieval options?
8. How is data filtering and pagination supported?
9. Does the service use only standard logging facilities and approved log rotation strategy?

---

## Business Processes

1. What named business processes (order-to-cash, account management, etc.) use this service?
2. What business rules could be extracted to an external rules engine or configuration?
3. Are there business rule thresholds that should be configurable by a business user (not requiring a code deployment)?
4. What specific customer-oriented KPIs are tracked for this service?
5. What is the expected throughput? Peak load? Growth projection?

---

## Data

1. How does this service access data? What does it access? Where is it stored?
2. Are transactions required? How are they handled? Has compensation (saga pattern) been considered as an alternative?
3. Does this service fully encapsulate its data? (No other service accesses its database directly)
4. If data encapsulation is not yet achieved: what is the migration plan?
5. How does the service validate incoming data? How does it respond to invalid data?
6. How does the service account for data quality (missing, malformed, or inconsistent data)?
7. Are all user-facing strings externalized for internationalization?
8. Has the UI been designed and tested for accessibility (ADA / WCAG compliance)?

---

## Errors

1. Does the service use standard HTTP/gRPC status codes with user-friendly descriptions?
2. What runtime exceptions are likely? When consumers receive them, what remediation or next steps are offered?
3. Are exceptions logged in a way that surfaces them in monitoring tooling (Splunk, DataDog, etc.)?
4. Is there a dead letter queue for failed async messages? What is the retry strategy?
5. Is the error response format consistent with the rest of the system?

---

## Performance

1. What is the measured latency of service response in testing? (p50, p95, p99)
2. What SLAs are defined? What mechanisms prevent SLA violations?
3. What steps in an orchestration can be parallelized and joined later?
4. Does the design encourage asynchronous invocation through events or pub/sub where appropriate?
5. Does the design offer both synchronous and asynchronous variants for long-running operations?
6. Are operations designed at appropriate granularity to avoid network chattiness?
7. How does the design distinguish between quick operations and long-running operations?
8. What is the caching strategy? What is the eviction / invalidation policy?
9. Does the service exchange binary data? How is it encoded?
10. Has edge caching been considered for public-facing endpoints?

---

## Security

1. Does the service require authentication? Authorization? Single sign-on?
2. Are these implemented using the organization's standard tooling?
3. What regulatory constraints apply (PCI, GDPR, SOX, SOC 2, HIPAA)? How are they addressed?
4. Are logs free from PCI or PII data? Are masking and scrubbing in place?
5. What additional security requirements apply? How are they fulfilled?
6. How does the service accommodate auditing?
7. Has a security scanner (SAST) scanned the code base?
8. If public-facing: have penetration tests been run?
9. Are secrets managed via a secrets manager (not environment variables or code)?

---

## Quality Assurance

1. Is unit test coverage at or above the defined threshold?
2. Are all unit tests independently executable (no shared state between tests)?
3. Were test cases created for every user-facing function?
4. Were test cases created for all exception conditions and "unhappy paths"?
5. Are unit tests in version control alongside the service code?
6. Are there functional / integration tests?
7. How was the service load-tested? What are the results?
8. Are tests run in the CI pipeline before any deployment?

---

## Availability and Support

1. What is the target availability SLA (99%, 99.9%, 99.99%)?
2. What is the RTO (Recovery Time Objective) and RPO (Recovery Point Objective)?
3. How does the service degrade gracefully when dependencies are unavailable?
4. Is there a circuit breaker? What are the thresholds?
5. Is there a retry strategy? Is it bounded (exponential backoff with max retries)?
6. Who is on-call for this service? What is the escalation path?
7. Is there a runbook for common failure scenarios?

---

## Deployment

1. Is the service independently deployable without coordinating with other services?
2. Is the deployment artifact immutable?
3. Is all configuration externalized (no config baked into the artifact)?
4. Is the service deployed via the CI/CD pipeline?
5. What is the deployment strategy (blue/green, canary, rolling)?
6. Is there a rollback strategy? How long does rollback take?
7. Are feature toggles used? If so, which and why?
8. Are database migrations automated and part of the deployment pipeline?
9. Is the deployment tested in a staging environment before production?

---

## Documentation

1. Is the API contract published and up to date?
2. Is there an architecture decision log for major decisions?
3. Is there a README that tells a new developer how to build, run, and test the service locally?
4. Is there runbook documentation for production operations?
5. Is the service listed in the systems inventory?
6. Are all non-obvious design decisions explained in code comments or ADRs?

---

## Summary Assessment

After running the checklist, produce a summary:

```
## Service Design Checklist Summary: [Service Name]

### Pass (no action required)
- [items that are fully addressed]

### In Progress (design task underway)
- [items with a known plan]

### Gap (design decision required)
- [items with no current answer — add to RAID Log]

### Deferred (acknowledged, explicitly out of scope for now)
- [items deliberately deferred, with rationale]
```
