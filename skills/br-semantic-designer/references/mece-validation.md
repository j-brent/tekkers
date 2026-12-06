# MECE Validation — Reference

> Used in both modes.
> MECE = Mutually Exclusive, Collectively Exhaustive.
> The test for any decomposition: services, document sections, team responsibilities, capabilities.

---

## What Is MECE?

**Mutually Exclusive:** No two items in the set overlap in responsibility.
If the same concern could belong to either A or B, the decomposition is not mutually exclusive.

**Collectively Exhaustive:** The set covers the entire domain without gaps.
If there is a concern that doesn't fit neatly into any item in the set, the decomposition is not collectively exhaustive.

> *"After you have this arrangement, test whether they are MECE. You do this by forming the names
> at the same level into a single list and checking whether they are Mutually Exclusive and
> Collectively Exhaustive."* — Hewitt, Chapter 3

MECE applies to:
- Service names and responsibilities
- Document sections in the Design Definition Document
- Business capabilities in the Capabilities Model
- Team responsibilities in a service-oriented organization
- Any hierarchical decomposition

---

## Running a MECE Test

### Step 1: Collect All Items at the Same Level

List all services (or sections, or capabilities) at the same level of the hierarchy.
Do not mix levels — don't test `OrderService` against `validate-address` (different levels).

Example:
```
Services in the Commerce Domain:
- OrderService
- CartService  
- ProductService
- InventoryService
- CustomerService
- ShippingService
- PaymentService
- NotificationService
```

### Step 2: Mutually Exclusive Check

For each pair of items, ask: **Could the same feature / responsibility / piece of data belong to either?**

**Questions to ask for each pair:**
- Is there any data that both services might reasonably own?
- Is there any operation that a developer might reasonably put in either?
- Is there any business rule that spans both? (If so, who owns it?)
- If a new developer joins and needs to add Feature X, is there any ambiguity about which service it belongs in?

**Common ME violations:**

| Overlap Pattern | Example | Problem |
|----------------|---------|---------|
| Process + Data same service | `OrderService` and `OrderRepository` exist separately but both "own" order data | Who is authoritative? |
| Two names for one thing | `OrderManager` and `OrderProcessor` in the same system | Likely doing the same thing with different names |
| Cross-cutting concern split | Logging in `LoggingService` and also in `AuditService` | What's the difference? |
| Business logic in two places | Pricing calculated in both `OrderService` and `CartService` | Which is the source of truth? |

### Step 3: Collectively Exhaustive Check

Ask: **What is left over? What doesn't fit?**

List all the business capabilities, user stories, or feature areas the system must support.
For each one, assign it to a service. If any capability doesn't fit cleanly, you have a CE gap.

**Questions to ask:**
- What happens to a feature request about [domain area]? Which service owns it?
- Are there any capabilities in the Business Capabilities Model that don't map to a service?
- Are there any user stories that "fall between" two services?
- Are there any business rules that live nowhere (usually in the UI, in scripts, or "in people's heads")?

**Common CE violations:**

| Gap Pattern | Example | Problem |
|------------|---------|---------|
| Cross-service orchestration with no owner | "Order fulfillment" spans Cart, Order, Inventory, Shipping — nobody owns the orchestration | The process exists but no service does it |
| Implicit business rules | Tax calculation "just works" via some shared util nobody owns | When tax rules change, nobody knows where to change them |
| Missing capability | The Capabilities Model has "Manage Returns" but no `ReturnService` exists | Gap in coverage |
| Boundary in the wrong place | `CustomerService` owns both customer profile AND order history | Order history belongs in Order domain |

---

## MECE for Document Sections

The Design Definition Document (DDD) must be MECE.

**Mutually Exclusive for documents:** Each concept, decision, or piece of information appears in exactly one section.
If you find yourself thinking "I should mention this in both the Business section and the Application section," you have an ME violation. Pick one and reference it from the other.

**Collectively Exhaustive for documents:** The document covers all four aspects (Business, Application, Data, Infrastructure) and all sub-topics within each. A reader should be able to answer any architectural question by reading the DDD without having to go elsewhere.

**The foreign key principle:** When a concept must be referenced in multiple sections, define it once (authoritatively) and reference it from other sections — like a foreign key in a relational database. Don't copy the definition.

---

## MECE Validation Report Format

```
## MECE VALIDATION: [System/Document Name]
Date: [date]

### Items Tested (Level: [Service / Section / Capability])
[List all items]

### Mutually Exclusive Findings
| Item A | Item B | Overlap | Recommendation |
|--------|--------|---------|----------------|
| [service] | [service] | [what overlaps] | [how to resolve] |

### Collectively Exhaustive Findings
| Missing Capability / Gap | Currently Handled By | Recommended Owner |
|--------------------------|---------------------|------------------|
| [capability] | [nothing / workaround] | [recommended service] |

### Overall Assessment
MECE Status: PASS / FAIL
Priority issues to resolve: [list top 3]
```

---

## Common MECE Violations and Resolutions

### God Object
**Sign:** One service/section covers far more than it should
**Test:** Can you explain its responsibility in one sentence?
**Resolution:** Decompose by finding the distinct business capabilities it covers; split into separate services

### Fragmentation  
**Sign:** Multiple services/sections that together cover one capability
**Test:** When a developer needs to change how [capability] works, how many places must they touch?
**Resolution:** Consolidate under one authoritative owner

### Naming Ambiguity (ME failure through vagueness)
**Sign:** Two names that could both apply to the same thing
**Test:** Could `OrderManager` and `OrderProcessor` have the same implementation?
**Resolution:** Be specific: what does each one do that the other doesn't?

### Gap at the Boundary (CE failure)
**Sign:** There is a capability that "falls between" two services
**Test:** If I need to implement [feature], which service do I put it in?
**Resolution:** Either assign to one existing service (expand its scope explicitly) or create a new service with a well-defined responsibility

### Cross-Cutting Without Owner (CE failure)
**Sign:** There is a concern (logging, security, auth, notifications) implemented differently in every service
**Test:** If I need to change how all services do [thing], how many places do I change?
**Resolution:** Create a shared library or a dedicated service for the cross-cutting concern
