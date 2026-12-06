# Application Aspect — Reference

> Used in both modes.
> In MODE A: designs the application and service architecture.
> In MODE B: analyzes existing services for design quality and anti-patterns.

---

## Service Design Principles

These principles apply to every service, always:

| Principle | Description |
|-----------|-------------|
| **Independently Buildable** | Each service compiles, tests, and deploys without building its dependencies |
| **Domain Language** | All names follow the Business Glossary — no technical aliases in the domain |
| **Decouple UIs** | UI is a separate, deployable package (UI Package service) — never baked into a service |
| **Deconstructed Versioning** | Version by semantic change (breaking contract change), not by sprint or date |
| **Radical Immutability** | Deployed artifacts never change; configuration is entirely externalized |
| **Idempotent Operations** | All mutating operations are safely repeatable without side effects |
| **Cacheability** | Design for caching from the start; know what is cacheable and what is not |
| **Design for Resilience** | Circuit breakers, retries, timeouts, and dead letter queues are first-class |
| **Interactive Documentation** | Every service exposes a machine-readable spec (OpenAPI / AsyncAPI); Swagger UI is mandatory |
| **Interfaces over Inheritance** | Prefer composition and interface contracts over class hierarchies |
| **Specifications** | Contracts are formally specified and version-controlled alongside code |

---

## Anatomy of a Service

Every well-designed service has these internal layers:

```
┌─────────────────────────────────────────┐
│              UI Package                 │  ← External-facing; independently deployed
├─────────────────────────────────────────┤
│             Orchestrations              │  ← Coordinates other services; no business logic
├─────────────────────────────────────────┤
│               Engines                   │  ← Business logic processing; no I/O
├─────────────────────────────────────────┤
│             Data Accessors              │  ← Persistence; no business logic
├─────────────────────────────────────────┤
│               Eventing                  │  ← Async messaging; publishes and subscribes
└─────────────────────────────────────────┘
```

### UI Package
- All user interface code is a separate deployable package
- The UI Package calls the service API; it does not contain business logic
- "There is no 'The UI'" — design for multiple UI targets (web, mobile, voice, watch, API-only)
- If you have multiple UIs, they should share a UI Package that abstracts the service interaction

### Orchestrations
- Coordinate calls to multiple other services to fulfill a business operation
- Do NOT contain business logic themselves — they delegate
- Keep them thin: sequence, parallelize, join, and handle error paths
- An orchestration that grows business logic is becoming a God Object

### Engines
- Contain all business logic for the domain
- Have NO dependency on I/O (databases, external services, file system)
- Are therefore pure and highly testable
- A good engine can run in a unit test with no infrastructure
- If you find I/O in an engine, extract it to a Data Accessor or call through a port/interface

### Data Accessors
- All persistence code lives here
- Responsible for translation between domain objects and persistence format
- Should be swappable — the engine should not know or care what database backs the accessor
- Do NOT contain business logic

### Eventing
- Async messaging: the service publishes domain events and subscribes to others
- Events are first-class citizens, not afterthoughts
- Design the event schema carefully — it is part of the service's public contract

---

## Event Message Structure

A well-formed domain event carries:

```json
{
  "eventId": "uuid",
  "eventType": "order.created",
  "eventVersion": "1.0",
  "timestamp": "ISO-8601",
  "source": "order-service",
  "correlationId": "uuid",
  "causationId": "uuid",
  "payload": { ... }
}
```

**Key design decisions for events:**
- `eventType` follows `domain.verb` convention (e.g., `order.created`, `payment.failed`)
- `correlationId` threads together all events in one business transaction
- `causationId` identifies the event that caused this one (for event chains)
- Payload is the minimum data needed by consumers — don't over-share

---

## Standard Package Structure

```
service-api/         ← Interface contracts only (no implementation)
service-impl/        ← Implementation (no public API classes)
service-client/      ← Client library for consumers to call this service
utils/               ← Shared utilities (no domain knowledge)
domain/              ← Shared domain model (entities, value objects)
```

**Rules:**
- `service-api` has no dependency on `service-impl` — only the other way
- External consumers depend only on `service-api` and `service-client`
- `service-impl` is never imported directly by consumers
- All dependencies outside the project are explicitly declared in `service-api`

---

## Service Decomposition — Finding the Right Boundaries

When determining service boundaries, apply these tests in order:

**1. Business Capability Test**
Does each service correspond to exactly one business capability (from the Business Capabilities Model)?
- Yes → good boundary candidate
- Service spans multiple capabilities → split it
- Multiple services for one capability → consolidate or designate one as authoritative

**2. MECE Test**
Are your service names Mutually Exclusive and Collectively Exhaustive?
(See `mece-validation.md`)

**3. God Object Test**
Can you explain what this service does in one clear sentence?
- Yes → acceptable scope
- "It handles all the... and also..." → likely a God Object; split it

**4. Naming Test**
Does the service name truthfully describe everything it does — no more, no less?
- "Shopping service" that handles only hotels → false advertising; rename or expand
- "OrderService" that also does invoicing → split the invoicing capability out

**5. Independent Build Test**
Can this service be built, tested, and deployed without touching any other service's code?
- Yes → good boundary
- No → there is hidden coupling that needs to be made explicit or eliminated

---

## Application Aspect Analysis (MODE B)

When analyzing an existing application:

**Common anti-patterns to look for:**

| Anti-Pattern | Signs | Remedy |
|-------------|-------|--------|
| God Object | Service does too many things; long class/file names with "Manager", "Handler", "Processor" | Decompose by business capability |
| Anemic Domain Model | Services are just CRUD wrappers; no business logic anywhere | Move logic into engines |
| UI-coupled services | UI code in service implementation; services know about rendering | Extract to UI Package |
| Synchronous by default | Everything is request/response; no event publishing | Introduce event publishing for state changes |
| Hidden coupling | Services call each other's databases directly | Enforce API boundary; eliminate direct DB sharing |
| Missing specifications | No OpenAPI / AsyncAPI spec; API is tribal knowledge | Generate specs from code or write manually |
| Mutable deployments | Artifacts are modified in place; config is in code | Externalize config; enforce immutable deploys |
| Missing resilience | No circuit breakers, retries, or timeouts | Add resilience patterns at integration points |

**Key questions for existing services:**
1. Can I find where the business logic lives? Is it in engines or scattered everywhere?
2. How are failures handled? Are there dead letter queues? Retry strategies?
3. How is the service versioned? What happens when the contract changes?
4. Is the service independently deployable? Or does deploying it require coordinating with other teams?
5. Is there interactive documentation? Can a new developer understand this service without talking to its author?

---

## Performance Improvement Checklist

When performance is a concern:

- [ ] What operations can be executed in parallel and joined later?
- [ ] Where can asynchronous invocation (events / pub-sub) replace synchronous calls?
- [ ] What data can be cached at the service level? At the client level? At the edge?
- [ ] What is the caching eviction and invalidation strategy?
- [ ] Are long-running operations clearly separated from quick operations (offer both sync and async variants)?
- [ ] Are operations designed at appropriate granularity to avoid network chattiness?
- [ ] Has edge caching been considered for public-facing APIs?
- [ ] Are binary data payloads encoded efficiently (protobuf, MessagePack)?
