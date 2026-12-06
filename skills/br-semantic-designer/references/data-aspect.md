# Data Aspect — Reference

> Used in both modes.
> In MODE A: designs the data architecture alongside the application design.
> In MODE B: analyzes data modeling choices and persistence strategy.

The data aspect is inseparable from the application aspect. Every service owns its data.
No service accesses another service's database directly.

---

## Core Principle: Polyglot Persistence

> *"No single database fits all problems."*

Each data use case is evaluated independently. The semantic designer selects the right store
for each access pattern, not a single default database for everything.

This is not premature optimization — it is honest modeling. The access pattern is determined
by the domain, not by habit or familiarity.

---

## Persistence Scorecard

Evaluate each candidate persistence technology against these dimensions:

| Dimension | Questions |
|-----------|-----------|
| **Consistency** | Does the domain require strong consistency? Is eventual consistency acceptable? |
| **Availability** | What are the uptime requirements? Can the system tolerate short unavailability? |
| **Partition Tolerance** | Must the system continue operating during network splits? |
| **Query Flexibility** | What access patterns are needed? Ad-hoc queries? Lookups by key? Traversals? |
| **Schema Flexibility** | Does the data structure change frequently? Are there optional fields? |
| **Volume** | How much data? What growth rate? |
| **Cost** | License cost, operational cost, team expertise cost |
| **Community / Maturity** | Is this technology stable? Is there a community for support? |

---

## Data Store Selection Guide

| Access Pattern | Best Fit | Examples |
|---------------|----------|---------|
| Relational data, complex queries, transactions | Relational (SQL) | PostgreSQL, MySQL |
| Semi-structured documents, flexible schema | Document | MongoDB, CouchDB |
| Highly connected data, relationship traversal | Graph | Neo4j, OrientDB |
| Key-value lookup, high throughput, simple schema | Key-Value | Redis, DynamoDB |
| Time-series data, metrics, IoT | Time Series | InfluxDB, TimescaleDB |
| Audit log, event sourcing, streaming | Event Log / Stream | Kafka, Kinesis |
| Global distribution, multi-region writes | Wide-Column | Cassandra, HBase |
| Full-text search | Search Engine | Elasticsearch, Solr |

**Prefer peer-to-peer protocols where possible** — e.g., Cassandra (no single master) over systems
with master/slave replication, which create hidden privilege hierarchies and single points of failure.

---

## Multimodeling

A single domain entity may be legitimately stored in multiple persistence models for different purposes:

**Example: `Order`**
- In **relational DB**: for transactional integrity, financial reporting, join queries
- In **search engine**: for full-text search across order descriptions, customer notes
- In **event log**: as immutable audit trail of all state changes
- In **cache**: as a pre-computed projection for the most common read path

This is not duplication — it is appropriate modeling for different access patterns.
The canonical source of truth must be defined. Projections are derived from it.

---

## Event Sourcing and Streams

When to use event sourcing:
- The history of changes matters (audit requirements, regulatory, debugging)
- Multiple downstream systems need to react to state changes
- You want to be able to replay history to rebuild state or fix bugs
- The domain naturally models as a sequence of decisions (financial transactions, order lifecycle)

**Event log structure:** An immutable, append-only sequence of facts:
```
OrderCreated { orderId, customerId, items, timestamp }
OrderItemAdded { orderId, item, timestamp }
OrderShipped { orderId, trackingId, timestamp }
OrderDelivered { orderId, timestamp }
```

State is derived by replaying events. Projections (read models) are built from the event stream.

**Key design decision:** What is the event grain? (Per-field change? Per-operation? Per-business-event?)
The grain should reflect the business meaning of the event, not the technical implementation.

---

## Graph Databases

Use graph databases when **relationships are first-class concerns**:
- Social graphs, recommendation engines, fraud detection
- Complex access control (who can see what, through what chain of relationships)
- Supply chain, logistics routing, network topology
- Knowledge graphs, ontologies

**When to use Gremlin / Cypher traversals:**
- "Find all customers who bought X and also bought Y, but not Z"
- "Find all services that could be affected if Service A goes down"
- "Find shortest path between Node A and Node B through this relationship type"

In a graph database, a query that would require 5 joins in SQL is a single, readable traversal.

---

## Machine Learning Data Pipelines

When ML is a design concern, the data pipeline is a first-class architectural artifact.

**ML Pipeline stages:**

```
Raw Data Sources
    → Data Ingestion (collect, validate, deduplicate)
    → Feature Engineering (transform, normalize, encode)
    → Training (model fitting, validation)
    → Model Registry (versioned, tagged, with metadata)
    → Serving (inference API, batch, or streaming)
    → Feedback Loop (capture predictions and outcomes)
    → Retraining trigger (drift detection, scheduled, manual)
```

**Design principles for ML in production:**
- Feature engineering is *code* — version-controlled, tested, reproducible
- The model registry is the source of truth for which model version is in production
- Serving must support A/B testing (multiple models in parallel)
- The feedback loop is not optional — without it, models degrade silently
- Design for continuous learning, not just one-time training

---

## Data Aspect Analysis (MODE B)

**Questions for existing systems:**

1. Does each service fully own its data? Or do services share databases?
2. Is the persistence choice appropriate for the access pattern? (A document store used for relational queries? A relational DB used for a graph problem?)
3. Are there implicit consistency requirements being violated? (Services reading each other's data and expecting consistency they don't have)
4. Is there an event log? Is it used for auditing? For downstream consumption?
5. Are ML models versioned? Is there a feedback loop?
6. Is the schema documented? Is it versioned?
7. How are migrations handled? Is there a migration tool (FlywayDB, Liquibase)?
8. Is sensitive data (PII, PCI) identified, masked where appropriate, and excluded from logs?

**Common data anti-patterns:**

| Anti-Pattern | Description | Remedy |
|-------------|-------------|--------|
| Shared database | Multiple services read/write the same DB | Assign ownership; access through API only |
| Wrong tool | Graph data in a relational DB (join hell) | Migrate to graph DB for this access pattern |
| No audit trail | State changes have no history | Add event sourcing or at minimum audit log table |
| Mutable events | Events are updated in place | Events are immutable by definition; fix the model |
| Schema in production | Production DB is the "source of truth" for schema | Move to code-controlled migrations |
| ML in notebooks only | Models trained in Jupyter, deployed manually | Build a proper ML pipeline with CI/CD |

---

## Business Glossary and Data

The Business Glossary (from the Business Aspect) directly informs data modeling:
- Entity names in the data model must match Glossary terms exactly
- Relationships between entities must be named using Glossary verbs
- Where the Glossary has subtypes ("Customer" → "Individual" / "Business"), the data model must reflect this
- Discrepancies between the Glossary and the data model reveal modeling errors or outdated Glossary entries

This connection — Business Glossary → Domain Model → Data Model — is the chain that keeps the system semantically coherent.
