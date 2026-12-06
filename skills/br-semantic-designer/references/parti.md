# The Parti — Reference

> Used in MODE A (New Project), Step 3: Parti.
> The parti is the unifying concept that organizes the entire design.

---

## What Is a Parti?

Borrowed from architecture school, the *parti* (from French *parti pris* — "position taken") is a single,
central organizing idea that captures the essence of the design. In software, it is a unifying metaphor,
figure, or concept that:

- Gives the design a coherent identity
- Guides naming, structural decisions, and team conversations
- Makes abstract design choices concrete and communicable
- Does **not** prescribe implementation — it inspires it

> *"The parti is the concept at its most essential — compressed to a single communicable image."*

The parti is not decorative. It is a **working tool** for the design process and for team alignment.

---

## What Makes a Good Parti

A good parti is:

- **Specific enough to guide decisions.** "Athena, goddess of wisdom and strategy, advisor to travelers" generates more design insight than "smart system."
- **Rich enough to have implications.** A good parti suggests things about naming, structure, principles, and even error handling.
- **Communicable in one sentence.** If you can't explain it in one sentence, it's not a parti yet.
- **Distinctive.** It should feel like *this* system, not any system.
- **Generative, not restrictive.** It opens up possibilities; it doesn't close them down.

---

## How to Develop a Parti

### Step 1: Draw from the Concept Canvas

Start with what you know from the Accomplish / Avoid / Fix:
- What is the *essence* of what this system does?
- What metaphor captures the relationship between the system and its users?
- Is there a figure from mythology, nature, history, or culture that embodies the system's purpose?

### Step 2: Explore Non-Building Metaphors

The book explicitly encourages looking beyond technology for metaphors:
- **Mythology:** Hermes (messenger, speed, connection), Athena (wisdom, strategy), Hephaestus (craft, transformation)
- **Nature:** A watershed (collects and routes), a mycelium network (distributed, peer-to-peer), an immune system (detection and response)
- **Professions:** A conductor (coordination without control), a master chef (transformation of raw ingredients into coherent whole)
- **Architecture (literal):** A bazaar vs. a cathedral, a switching station, a harbor
- **Other arts:** A film editor (makes meaning from raw material), a DJ (curates and mixes existing elements)

### Step 3: Test the Parti Against Design Decisions

A good parti generates useful design guidance. Test it by asking:
- What does this parti suggest about how the system should handle errors?
- What does it suggest about naming the core entities?
- What does it suggest about the relationship between components?
- Where does the metaphor break down? (That's where you need extra care in design)

### Step 4: Capture the Parti

Write it as: **[Name/Figure]: [essence of what makes it the right metaphor for this system]**

Examples from the book:
> *"Athena — Greek goddess of wisdom, strategy, craft, and advisor to travelers — for a machine learning travel system. The ML must be native throughout, not tacked on. The system should be a wise advisor, not just a database."*

---

## Using the Parti in Practice

### Parti in Team Conversations

The parti becomes a shared reference point:
- "Does this decision feel Athena-like? Or are we making something clever rather than wise?"
- "Athena advises — she doesn't do everything herself. Should this service advise or act?"
- "Hermes doesn't carry his own goods — he carries others'. Our message broker shouldn't transform, only route."

### Parti in Naming

The parti guides naming decisions. If the parti is "a harbor" for a logistics platform:
- Core concept: `Berth`, `Manifest`, `Vessel`, `Cargo`, `Port`
- Not: `OrderContainer`, `ShipmentManager`, `LogisticsService`

The domain vocabulary flows from the parti.

### Parti in Structural Decisions

The parti reveals structural implications:
- A "conductor" parti → the orchestration layer is central; services are players with defined roles
- A "watershed" parti → data flows are primary; the system routes and aggregates, never stores what it doesn't need
- An "immune system" parti → detection and response are first-class; anomaly handling is in the core design

### Parti and Aspect Design

When designing across the four aspects, ask what the parti implies for each:

| Aspect | Question |
|--------|----------|
| Business | What business capability does this parti make natural? |
| Application | How should services be structured if they embody this parti? |
| Data | What data flows, models, or storage strategies align with this parti? |
| Infrastructure | What deployment model, resilience pattern, or scaling approach fits this parti? |

---

## Adding Aspects to the Parti

Once you have one aspect designed under the parti's guidance, look across the whole field:
- Design that entire pole (e.g., the core orchestration service)
- Then "design across the whole field, only one inch deep" — place stakes at the boundaries of all other areas
- You don't need firm boundaries yet; you need enough to see the whole shape

---

## Parti Output Template

```
## PARTI: [System Name]

### The Parti
[Name/Figure]: [One-sentence description of what makes it the right organizing metaphor]

### Design Implications
**Naming:** [Key domain terms this parti suggests]
**Structure:** [Structural implications — how components relate]
**Principles:** [Design principles this parti reinforces]
**Error handling:** [How this parti suggests handling failure]
**Anti-patterns to avoid:** [What this parti warns against]

### Where the Metaphor Breaks Down
[Explicitly name where the parti stops being useful — these areas need special care]

### Parti-Derived Questions
- [Question the parti raises that we haven't answered yet]
- [Question the parti raises that we haven't answered yet]
```

---

## Common Mistakes

| Mistake | Example | Problem |
|---------|---------|---------|
| Generic parti | "A platform" | No generative value — any system is a platform |
| Technology as parti | "A microservices system" | This is an implementation choice, not a concept |
| Forced parti | Picking Athena because it's cool, not because it fits | A parti that doesn't fit generates wrong design guidance |
| Abandoning the parti | Using it once then forgetting it | The parti should be referenced throughout the entire design process |
| Over-literal mapping | Every entity must map to something in the mythology | The parti is a *guide*, not a strict schema |
