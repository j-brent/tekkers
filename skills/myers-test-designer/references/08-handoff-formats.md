# Handoff formats **[pair convention]**

Not from the book. These are the formats `myers-test-designer` and `myers-test-critic` agree on so that each can consume the other's output without translation. The Standard checks (`00-the-standard.md` section 6) are the common yardstick; these formats are the common envelope.

## 1. Analysis block (the designer's working record; the critic reads or rebuilds it)

```
Subject:      <function / module / feature>
Process:      <module | function | system | acceptance | installation>   (see Standard section 4)
Spec source:  <what expected behaviour was derived from; if only code, say so>
Assumptions:  A1 ..., A2 ...                 (what the spec left open that cases depend on)
Open items:   Q1 ...                         (cannot be decided without an answer; provisional expectation stated)

Input conditions and classes (EP):
  IC1 <condition>:  V1 <valid class>; I1 <invalid class>; I2 ...
Boundaries (BVA):   B1 <input/output edge and the values on/below/above it>
Causes / effects (CE), if the spec combines conditions:
  Cause 1 ...; Effect 1 ...; constraints ...; decision table columns D1..Dn
Error-guess list (EG): G1 <situation>
Coverage criterion for the logic audit: <statement | decision | condition | decision/condition | multiple-condition>, and which decisions it was applied to
```

## 2. Case record

One row per case, in a table.

| ID | Process | Technique | Covers | Input | Expected result | Basis |
|----|---------|-----------|--------|-------|-----------------|-------|
| TC-01 | function | EP-valid | V1, V3 | ... | exact value / exact error / exact state | spec sentence or Assumption id |

- **Technique codes**: `CE` (cause-effect column), `BVA`, `EP-valid`, `EP-invalid`, `EG`, `LC` (added for a coverage gap; name the criterion element).
- **Covers** cites ids from the analysis block (V, I, B, D, G).
- **Expected result** is concrete and independent of the code. "Works", "valid", "no crash" are not results.
- **Basis** names where the expectation came from; a case that rests on an assumption cites it, so it is cheap to revisit.
- A case that checks absence of a side effect says so in its expected result (what must be unchanged).

## 3. Gap report (the critic's findings, shaped for the designer to act on)

```
Verdict:     <2-4 sentences>
Standard score: <Met>/<applicable>, Partly <n>, Not met <n>, N/A <n with reasons>
Calibration:    <ch.1 checks met, if applicable>

Checks:       C1 Met|Partly|Not met|N/A - evidence
              C2 ... (every Standard check, in order)

Findings (ordered by how many errors the gap hides):
  F1 [High|Medium|Low]  <title>
     Check:    <Standard id, e.g. S2, R1>
     Where:    <test names / rows / lines>
     Evidence: <what is observable>
     Hides:    <class of error that can slip through>
     Fix:      <technique step and the concrete change>
     Cases:    <Case records to add, in the format above>

Missing cases:  <all Case records from the findings, consolidated, no duplicates>
Already sound:  <specific things worth keeping>
```

High/Medium/Low are reporting labels only (how much a gap hides), not a book concept.

## 4. The loop
1. Designer: analysis block, then case records, then runnable tests; run the Standard checks on its own output before delivering; report any unmet check honestly rather than hiding it.
2. Critic: audit any suite (the designer's or someone else's) against the same checks; return a gap report.
3. Designer, given a gap report: extend the analysis block where the report shows an analysis hole, add the report's cases (re-deriving them if the critic's expectation conflicts with the spec), re-run the checks, and say what changed.
