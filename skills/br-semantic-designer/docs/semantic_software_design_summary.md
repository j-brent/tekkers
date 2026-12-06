# Semantic Software Design — Summary
**Eben Hewitt · O'Reilly Media, 2019**

> *A new theory and practical guide for modern architects who want to stop failing at software and start designing concepts.*

---

## Table of Contents (Book Structure)

```
Part I   — Episteme: The Philosophy of Design      (Chapters 1–3)
Part II  — Semantic Design in Practice             (Chapters 4–9)
Part III — Operations, Process, and Management     (Chapters 10–12)
Appendix A — The Semantic Design Toolbox
Appendix B — Further Reading
```

---

## Core Thesis

Software architecture has been built on broken metaphors borrowed from civil engineering and factory production.
The title "architect" was adopted at the 1968 NATO Software Engineering Conference with no supporting argument —
it was analogy-as-fact, and it has silently crippled how we think ever since.

Software is not a building. It is **semantic**: a structure of signs, logic, and language whose entire existence is conceptual.
The appropriate metaphors come from **philosophy, design, fashion, and art** — fields that deal in concepts, not in concrete.

The book proposes a method called **Semantic Software Design** (also called *Deconstructive Design* or *Architecture X*)
that re-centers the architect's role as a **producer of concepts** rather than a classifier of layers.

---

## Part I — Episteme: The Philosophy of Design

### Chapter 1 — Origins of Software Architecture

**The problem with our history:**
The 1968 NATO conference chose the analogy of "architect" to give software engineering legitimacy.
This metaphor calcified into received truth. We now design like we build buildings — despite software being purely conceptual.

**Why projects fail (McKinsey, Deloitte, IBM data):**
- 68–71% of all software projects fail
- Large IT projects run 45% over budget, deliver 56% less value than predicted
- 17% of IT projects threaten the company's very existence
- The root causes: unclear objectives, shifting requirements, lack of business focus, technical complexity, unaligned teams

**Key insight:** These first five failure causes are *semantic* failures — failures of conceptual design, not of code.
Software belongs to the world of ideas, like music and mathematics. Poland legally classifies software developers as creative artists.

> *"We are doing semantics: creating a complex conceptual structure of signs, whose meaning, value, and very existence is purely logical and linguistic."*

---

### Chapter 2 — The Production of Concepts

This is the philosophical heart of the book.

**Designers are producers of concepts.** A concept is not a requirement list — it is a coherent *image* of the world the software represents.

**Key tools introduced:**

| Tool | Purpose |
|------|---------|
| **Concept Canvas** | One-page structured capture of core concept (Accomplish / Avoid / Fix) |
| **Lookbook** | Scrapbook of ideas, screenshots, sketches, analogies — borrowed from fashion design |
| **Parti** | A single unifying idea or figure that organizes the whole design (e.g., "Athena" for a travel ML system) |
| **Semantic Field** | The bounded universe of terms and relations the software represents |

**The Concept Canvas — three questions:**
1. **Accomplish** — What does the system accomplish for users?
2. **Avoid** — What problems, paths, or anti-features must it avoid?
3. **Fix** — What broken situation in the world does it repair?

**The Parti:**
Borrowed from architecture school — a sketch that captures the essence of a design in one image or idea.
In software, a parti is a unifying metaphor or character (e.g., *Athena, goddess of wisdom and strategy* for a travel AI system).
It guides naming, design decisions, and team conversations without prescribing implementation.

**Semantic concepts:**
- **Sense Certainty** — Only assert what you can actually observe; resist premature abstraction
- **Metacognition** — Think about how you and your team are thinking; expose hidden assumptions
- **Context** — Meaning is context-dependent; bounded contexts must be explicit
- **Sets and Relations** — The system is fundamentally a set of entities and the relations between them

```mermaid
flowchart TD
    A[Business Problem] --> B[Concept Canvas\nAccomplish / Avoid / Fix]
    B --> C[Lookbook\nideas, sketches, analogies]
    C --> D[Parti\nunifying metaphor or figure]
    D --> E[Semantic Field\nbounded context + named relations]
    E --> F[Design Definition Document]
    F --> G[Software System]
```

---

### Chapter 3 — Deconstruction and Design

Hewitt draws on Derrida's deconstruction: all systems contain binary oppositions where one term is privileged over the other
(e.g., server/client, success/failure, main/legacy). These hidden hierarchies cause design glitches.

**Deconstructive design principles:**

- **Simplexity** — The right complexity: not simpler than reality, not more complex than needed
- **(De)composition** — Decompose to find the hidden structure, not just cut into layers
- **Affordance** — Design makes behavior obvious without documentation
- **Negative Space** — Give intentional value to what the system *doesn't* do or *can't* reach
- **Two Justifications Rule** — Every significant design decision should have at least two independent reasons
- **Multiple Perspectives** — Design from business, user, developer, operations viewpoints simultaneously
- **Quarantine / Embassy** — Isolate problematic legacy or external systems behind well-defined interfaces
- **Design for Failure** — Treat failure as a first-class design concern, not an afterthought
- **Start Opposite the User** — Begin with infrastructure and data, not the UI, to avoid UI-driven constraints
- **Disappearing** — The best design makes the technology invisible to the user

---

## Part II — Semantic Design in Practice

### Chapter 4 — Design Thinking

Design Thinking (from IDEO / d.school) is adopted as the method for discovering *what* to make.

**The five stages:**

```mermaid
flowchart LR
    A[Empathize\nunderstand users] --> B[Define\nframe the problem]
    B --> C[Ideate\ngenerate concepts]
    C --> D[Prototype\nbuild quickly]
    D --> E[Test\nlearn and iterate]
    E -->|revise| A
```

**Key principle:** Design Thinking is *divergent first, convergent later* — resist the urge to jump to solutions.
Hewitt positions this phase as explicitly separate from and prior to technical architecture.

---

### Chapter 5 — Semantic Design Practices and Artifacts

Practical tools the semantic designer uses:

| Artifact | Description |
|----------|-------------|
| **Design Principles** | Named, team-agreed rules that govern all decisions |
| **Pair Designing** | Two architects on every major design decision (like pair programming) |
| **Murals** | Large collaborative visual spaces for whole-system exploration |
| **Vision Box** | Physical or virtual "product box" that captures the system's value proposition |
| **Mind Maps** | Non-hierarchical exploration of a concept's connections |
| **Use Cases** | Outside-in functional specification from user goals |
| **Design Definition Document (DDD)** | Master artifact capturing business, application, data, and infra views |
| **Position Papers** | Short documents advocating a specific architectural position |
| **RAID Log** | Risks, Assumptions, Issues, Dependencies — tracked continuously |

**The Design Definition Document (DDD)** is the centerpiece artifact — a living document organized by architectural aspects
(Business, Application, Data, Infrastructure) that replaces the "big upfront design" while preserving architectural intent.

**Package structure guidelines:**
```
service-api      → interface contracts only
service-impl     → implementation (no public API)  
service-client   → client library for consumers
utils/domain     → shared domain model
```

---

### Chapter 6 — The Business Aspect

Architecture must begin with business strategy, not technology.

**Business Architecture Framework steps:**

```mermaid
flowchart TD
    A[Capture Business Strategy] --> B[Business Glossary\ncommon vocabulary]
    B --> C[Organizational Map\nwho does what]
    C --> D[Business Capabilities Model\nwhat the business does]
    D --> E[Process Map\nhow it does it]
    E --> F[Systems Inventory\nwhat already exists]
    F --> G[Metrics Definition\nhow success is measured]
    G --> H[Governance Framework]
```

**Business Capabilities Model:** A hierarchical map of what the business *does*, independent of *how* it currently does it.
This is the foundation for aligning IT investment with strategic value — and for identifying microservice boundaries.

---

### Chapter 7 — The Application Aspect

**Key design principles for services:**

- **Decouple UIs** — UI is a separate deployable package (UI Package service); never bake UI into services
- **Domain Language** — All naming follows the Business Glossary; no technical aliases leaking into domain
- **Independently Buildable** — Every service must compile, test, and deploy without building its dependencies
- **Deconstructed Versioning** — Version by semantic change, not by sprint or date
- **Radical Immutability** — Deployed artifacts are immutable; configuration is externalized
- **Idempotent Operations** — All mutating operations should be safely repeatable
- **Cacheability** — Design for caching from the beginning, not as an afterthought
- **Design for Resilience** — Circuit breakers, retries, timeouts, dead letter queues are first-class

**Anatomy of a service:**

```mermaid
flowchart TB
    subgraph Service
        UI[UI Package\nexternal-facing]
        Orch[Orchestrations\ncoordinate other services]
        Eng[Engines\nbusiness logic processing]
        DA[Data Accessors\npersistence layer]
        Evt[Eventing\nasync messaging]
    end
    UI --> Orch
    Orch --> Eng
    Eng --> DA
    Eng --> Evt
```

**Eventing / Event Structure:**
Events are first-class citizens. A well-formed event carries:
`eventId | eventType | timestamp | source | correlationId | payload`

**Specifications:** Every service exposes a machine-readable spec (OpenAPI / AsyncAPI). Interactive documentation
(Swagger UI) is mandatory — not optional.

---

### Chapter 8 — The Data Aspect

**Polyglot Persistence:** No single database fits all problems. The semantic designer evaluates each data use case independently.

**Persistence Scorecard** — evaluate each store on: consistency, availability, partition tolerance, query flexibility,
schema flexibility, cost, operational complexity, community maturity.

**Data modeling strategies:**
- **Multimodeling** — Use multiple models (relational + document + graph) for different views of the same data
- **Graph Databases** (OrientDB, Neo4j + Gremlin) — for highly connected domain data; relationships are first-class
- **Streams / Event Sourcing** — Immutable event log as the source of truth; projections rebuild state
- **Machine Learning Pipelines** — Feature engineering, training pipelines, and model serving are architectural concerns

```mermaid
flowchart LR
    subgraph Data Persistence Strategy
        R[(Relational\nSQL)] 
        D[(Document\nMongoDB)]
        G[(Graph\nOrientDB/Neo4j)]
        T[(Time Series\nInfluxDB)]
        S[(Stream\nKafka/Kinesis)]
    end
    BC[Bounded Context] --> R
    BC --> D
    BC --> G
    BC --> T
    BC --> S
```

**Machine Learning Data Pipeline:**
Raw data → Feature Engineering → Training → Model Registry → Serving → Feedback Loop → Retraining

---

### Chapter 9 — The Infrastructure Aspect

**DevOps and Infrastructure as Code:**
All infrastructure is code, versioned, tested, and deployed via pipelines. No manual configuration.

**Key principles:**

- **Metrics First** — Define and instrument metrics before (or alongside) feature development
- **Pipelines Also First** — CI/CD pipelines are built when the code is "Hello World", not at the end
- **Automated Compliance** — Security scanning, license checks, and policy compliance run in the pipeline
- **Feature Toggles** — The system runs as a multiverse; features are enabled/disabled per user cohort
- **Multi-Armed Bandits** — Machine learning selects the winning feature variant automatically
- **Chaos Engineering** — Deliberately break production to harden resilience

```mermaid
flowchart LR
    Code[Code Commit] --> CI[CI Pipeline\nbuild / test / scan]
    CI --> Staging[Staging Multiverse\nmultiple parallel envs]
    Staging --> Toggle{Feature Toggle\n+ Canary Deploy}
    Toggle -->|champion| Prod[Production]
    Toggle -->|challenger| Prod
    Prod --> Chaos[Chaos Monkey\nresiliency testing]
    Prod --> Metrics[Metrics / Alerting]
    Metrics -->|feedback| Code
```

---

## Part III — Operations, Process, and Management

### Chapter 10 — The Creative Director

The semantic designer's role is modeled on the **Creative Director** — not the "master builder" implied by "architect."

Creative directors across industries (fashion, film, video games, advertising, theater) share a common profile:
- They hold and communicate a coherent vision
- They translate concept into execution across a diverse team
- They maintain quality standards without dictating implementation details
- They mentor and inspire, not manage by compliance

**The semantic designer is the philosopher of the organization** — advising leadership, shaping vocabulary,
curating concepts, and managing meaning across the entire system.

---

### Chapter 11 — Management, Governance, Operations

**Oblique Strategies:** Brian Eno's card deck of lateral provocations. When stuck, draw a card:
*"Use an old idea," "Work at a different speed," "Emphasize the differences."*
Applied to software design to break conventional thinking.

**Lateral Thinking (de Bono's four tools):**
1. Idea-generating tools (break patterns)
2. Focus tools (broaden the search space)
3. Harvest tools (extract value from ideas)
4. Treatment tools (apply real-world constraints)

**The Service-Oriented Organization:**
Conway's Law dictates that software structure mirrors organizational structure.
The book recommends designing the *organization* as a set of services: cross-functional, independently deployable teams
structured around business capabilities — mirroring the target software architecture.

**SOLID principles applied to organizational design:**
- **Single Responsibility** → Each team owns one business capability
- **Open-Closed** → Teams are cross-functional and self-contained; extend without reorganizing
- **Liskov Substitution** → Build bench; any team member can represent the team's position
- **Interface Segregation** → Teams define explicit engagement contracts with other teams
- **Dependency Inversion** → Teams depend on abstractions (APIs / contracts), not on internal implementation

**Scalable Business Machine:** A documented, repeatable organizational pattern for managing a service-oriented team
with defined inputs, outputs, SLAs, and governance.

**Governance Framework (Service Design Checklist) covers:**
Service Design · Service Operations · Business Processes · Data · Errors · Performance · Security · QA · Availability · Deployment · Documentation

---

### Chapter 12 — The Semantic Design Manifesto

The book's conclusion. A philosophical proclamation and a practical checklist.

**The core rejection:**
> *"Architecture is a dead metaphor. We use it without understanding what it means. It stops people from thinking."*

The method is called **Architecture X** — where X stands for: the horizontal (flat, non-hierarchical), the unknown,
the experimental, the ex-architect. The X architect is a **Semantic Designer**.

**The Four Ideals:**

1. **Concepts first** — Design the concept of the system before designing software; resist taxonomy and frozen layers
2. **Comprehensive view** — Business, application, data, infrastructure, documentation, and teams are all design objects
3. **Decentered / deconstructed** — Embrace imagination, diversity, context, complexity, contradiction, and change
4. **Becoming over being** — Design for movement and change, not frozen snapshots; foreground pluggability

**Key Practice Categories:**

```mermaid
mindmap
  root((Semantic Design\nKey Practices))
    Concept Design
      Concept Canvas
      Parti and lookbook
      Design Thinking
      Lateral thinking
      Two justifications rule
    Decentered Deconstruction
      Defer implementation
      Design for becoming
      Radical immutability
      Prefer peer-to-peer
      Chaos engineering
      Interfaces over inheritance
    Diversity of Customers
      Outcomes over activity
      Outside-in use cases
      Internationalization first
      Developers as first users
      Multiple UI targets
    Operations
      Metrics first
      Pipelines first
      CI/CD as first-class code
      Test automation radical
      Event-driven defaults
```

---

## The Semantic Design Toolbox (Appendix A)

A summary of all artifacts produced across the method:

**Part I (Philosophy):**
Concept Canvas · Lookbook · Parti · Semantic Field definition

**Part II (Practice):**
Design Principles · Murals · Vision Box · Mind Maps · Use Cases · Design Definition Document · Position Papers · RAID Log

**Part III (Operations & Governance):**
Role definition template · Lateral thinking guide · Operational scorecard · Service-oriented organization template ·
Scalable business machine template · Program management framework · Change management framework ·
Governance framework · Service design checklist · Deconstruction design practice list

---

## Key Themes Across the Book

```mermaid
flowchart TD
    A[Software fails because\nwe use wrong metaphors] --> B[Architecture = dead metaphor\nfrom 1968 NATO conference]
    B --> C[Software is semantic:\nit lives in language and logic]
    C --> D[The role is Concept Producer\nnot Master Builder]
    D --> E[The method:\nSemantic Design / Architecture X]
    E --> F1[Part I:\nPhilosophy of concepts]
    E --> F2[Part II:\nPractical design by aspect]
    E --> F3[Part III:\nOrganization as a system]
    F1 --> G[Better outcomes:\nfewer failures, more coherent systems]
    F2 --> G
    F3 --> G
```

---

## One-Sentence Chapter Summaries

| Chapter | One-Sentence Summary |
|---------|---------------------|
| 1 | Software projects fail at alarming rates because we misidentify software as engineering or factory work — it is fundamentally semantic and conceptual. |
| 2 | The architect's true job is to produce a concept — a coherent image of the world the software represents — using tools like the Concept Canvas, Lookbook, and Parti. |
| 3 | Deconstructive design means actively finding and resolving the hidden binary oppositions in a system before they cause runtime failures. |
| 4 | Design Thinking (Empathize → Define → Ideate → Prototype → Test) is the prescribed method for discovering what to build. |
| 5 | A range of practical artifacts — from the Vision Box to the Design Definition Document — give the concept concrete form across the team. |
| 6 | Every architecture must be grounded in a Business Capabilities Model and a shared Business Glossary before technology choices are made. |
| 7 | Application services should be independently buildable, event-driven, radically immutable, and organized into UI packages, orchestrations, engines, data accessors, and eventing layers. |
| 8 | Data architecture is polyglot by default; ML pipelines, graph databases, and streaming are first-class architectural citizens, not afterthoughts. |
| 9 | Infrastructure is code, pipelines are built first, metrics are defined first, and production is a multiverse of feature-toggled environments tested by deliberate chaos. |
| 10 | The architect's role is best understood as Creative Director — a vision-holder and concept-communicator, not a compliance enforcer. |
| 11 | Organizations should be designed using the same SOLID principles as software services, structured around business capabilities with explicit team contracts. |
| 12 | The Semantic Design Manifesto proclaims four ideals — concepts first, comprehensive view, decentered mode, becoming over being — and a full checklist of practices. |

---

*Summary prepared from the full text. Ask for a deeper dive into any chapter, concept, or tool.*
