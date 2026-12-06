# Infrastructure Aspect — Reference

> Used in both modes.
> In MODE A: designs infrastructure alongside application and data, from the start.
> In MODE B: analyzes infrastructure practices for gaps.

Infrastructure is not afterthought. It is built first, alongside the first line of code.
"Design the deployment pipeline first because the programmer will build and deploy their code
a thousand times in the course of the project as they create it." — Hewitt

---

## Core Infrastructure Principles

| Principle | Description |
|-----------|-------------|
| **Infrastructure as Code** | All infrastructure is versioned, tested, and deployed via the same pipeline as application code |
| **Metrics First** | Define and instrument metrics before (or alongside) features — not at the end |
| **Pipelines First** | CI/CD pipelines exist before the first feature; build them when the code is "Hello World" |
| **Compliance as Code** | Security scanning, license checks, and policy enforcement run in the pipeline automatically |
| **Immutable Deployments** | Artifacts are never modified in place; replace, don't update |
| **Configuration Externalized** | No configuration baked into artifacts; all environment-specific config is injected at runtime |
| **Chaos Engineering** | Production is deliberately broken to find weaknesses before users do |
| **Peer-to-Peer Where Possible** | Avoid master/slave architectures; prefer systems without single points of authority |

---

## CI/CD Pipeline Design

The pipeline is built first. It is code. It is version-controlled. It is tested.

**Pipeline stages:**

```
Code Commit
  → Unit Tests (fast, isolated, no infrastructure)
  → Integration Tests (against test doubles or containers)
  → Static Analysis (linting, code style, complexity)
  → Security Scan (SAST, dependency vulnerabilities, OWASP)
  → Build & Package (produce immutable artifact)
  → Publish to Registry (artifact registry or container registry)
  → Deploy to Staging (automated)
  → Smoke Tests (verify deployment succeeded)
  → Acceptance Tests (automated, against staging)
  → Deploy to Production (gated: manual approval or automated with canary)
  → Post-deploy Monitoring (verify production health metrics)
```

**Key design decisions:**
- Every stage must be automated — "we test manually" is a pipeline gap
- The pipeline must run in under 15 minutes to be useful
- Failed stages block deployment; no exceptions
- Pipeline config is in the repository (not in a separate system's UI)

**Database migrations in the pipeline:**
- Use FlywayDB, Liquibase, or equivalent
- Migrations are code; they live in version control alongside the service
- A migration pipeline runs before application deployment
- Migrations must be backwards-compatible with the previous version of the application (for zero-downtime deploys)

---

## Metrics First

Metrics are defined at the start of the project, not after launch.

**Metric categories:**

| Category | Examples |
|----------|---------|
| Business KPIs | Orders per hour, conversion rate, customer satisfaction score |
| Operational SLAs | p50/p95/p99 latency, availability %, error rate |
| Resource utilization | CPU, memory, disk, network |
| Queue health | Queue depth, consumer lag, dead letter queue size |
| Dependency health | External service response time, error rate |

**Rules:**
- Every success criterion from the Concept Canvas maps to at least one metric
- Metrics have thresholds: green / yellow / red
- Alerts are configured at yellow — don't wait for red
- Dashboards are created during development, not after launch

**Instrumentation approach:**
- Structured logging (JSON, not plain text — parseable by Splunk / ELK / CloudWatch)
- Distributed tracing (correlationId propagated through all service calls)
- Metrics exported to central monitoring system (Prometheus, DataDog, AppDynamics)
- Health endpoints on every service (`/health`, `/ready`, `/metrics`)

---

## The Production Multiverse and Feature Toggles

Production is not a single environment — it is a multiverse of simultaneously running configurations.

**Feature Toggle types:**

| Type | Purpose | Lifetime |
|------|---------|---------|
| Release toggle | Enable/disable a feature in production | Short — remove after full rollout |
| Experiment toggle | A/B test two implementations | Medium — removed when winner decided |
| Ops toggle | Kill-switch for expensive or risky features | Long-lived — operational control |
| Permission toggle | Enable for specific users/tenants | Permanent — part of entitlement model |

**Canary Deployments:**
- Deploy the new version to a small percentage of traffic (1–5%)
- Monitor metrics for a defined period
- If metrics are healthy, gradually increase percentage
- If metrics degrade, roll back automatically

**Multi-Armed Bandits:**
- For experiments: don't just split traffic 50/50
- Use a multi-armed bandit algorithm to automatically route more traffic to the winning variant
- The system learns which variant performs better and exploits that knowledge
- Maximizes value during the experiment period

---

## Chaos Engineering

Deliberately breaking production is a design practice, not a sign of recklessness.

**Principle:** If you don't know how your system fails, you will find out at the worst possible moment.

**Chaos Engineering practices:**

| Practice | Description |
|---------|-------------|
| Service failure injection | Kill a service instance; verify the system degrades gracefully |
| Network latency injection | Add artificial latency to service calls; verify timeouts fire correctly |
| Resource exhaustion | Fill disk, exhaust memory; verify graceful degradation |
| Dependency failure | Block access to a downstream service; verify circuit breakers engage |
| Region failure | Simulate cloud region unavailability; verify failover |

**Pre-requisites for chaos engineering:**
1. Monitoring and alerting must be in place (you need to observe the effects)
2. The system must be designed for resilience (circuit breakers, retries, graceful degradation)
3. Start in non-production environments; work up to production only when confident

**Chaos engineering tools:** Netflix Chaos Monkey, Gremlin, AWS Fault Injection Simulator

---

## Compliance Map

At the start of the project, map all compliance requirements to infrastructure controls:

| Requirement | Control | Implementation |
|------------|---------|---------------|
| GDPR | Data residency | Deploy only in EU regions |
| PCI-DSS | Network segmentation | Cardholder data environment isolation |
| SOC 2 | Audit logging | All data access logged and retained |
| HIPAA | Encryption at rest | All databases encrypted with managed keys |
| OWASP | Code scanning | SAST tool in CI pipeline |

---

## Infrastructure Analysis (MODE B)

**Questions for existing infrastructure:**

1. Is infrastructure defined as code? Or are there manual steps?
2. Does a CI/CD pipeline exist? What stages are automated vs. manual?
3. Are metrics defined and instrumented before launch, or after issues were discovered?
4. Is there a feature toggle system? How are experiments run?
5. Are deployments immutable? Or are artifacts modified in place?
6. Is configuration externalized? Or is it baked into artifacts?
7. Is chaos engineering practiced? Or is resilience assumed without testing?
8. Are compliance requirements mapped to specific controls?

**Common infrastructure anti-patterns:**

| Anti-Pattern | Description | Remedy |
|-------------|-------------|--------|
| Snowflake servers | Production servers configured manually; undocumented | Rebuild via IaC; document everything |
| Pipeline built last | CI/CD added after the feature is done | Rebuild the pipeline from scratch; it's now technical debt |
| Metrics added after incident | "We'll add monitoring when something breaks" | Add metrics as part of feature development |
| Config in code | `if (env == "prod")` in application code | Externalize all config; use environment variables or config service |
| No canary / feature toggles | Big-bang deploys only | Introduce canary deploys; add feature toggle library |
| No chaos testing | Resilience assumed, not tested | Begin with synthetic failures in staging |
