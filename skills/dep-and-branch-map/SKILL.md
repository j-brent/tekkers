---
name: dep-and-branch-map
description: Look up release branches, LTS support, EOL dates, and (when available) dependency relationships for a C++ library. Trigger when the user asks "which branches are still supported", "is X.Y still LTS", "when does X EOL", "what's the latest patch on branch Y", "what depends on X", or "what does X depend on". Returns normalized JSON with per-branch metadata. Pairs with cve-research to inform safe-upgrade decisions.
---

# dep-and-branch-map

Answers branch / LTS / EOL questions for C++ libraries, plus dependency relationships when a registry entry provides them. Authoritative-first: prefers the project's own release-policy page over `endoflife.date`, but uses `endoflife.date` as the workhorse for libraries it covers well.

## When to use

- "Which OpenSSL branches are still supported?"
- "Is OpenSSL 3.0 LTS, and when does it EOL?"
- "What's the latest patch on the 1.1.1 branch?"
- "Should I upgrade to 3.5 or 3.6?" (this skill answers the LTS half; pair with `cve-research` for the security half)
- "What does protobuf depend on?" / "What depends on abseil?" — but only if the registry has dep info; this is the weaker half today.

## When NOT to use

- The user wants CVE info → use `cve-research`.
- Non-C++ ecosystems → endoflife.date covers many languages but this skill is C++-scoped; for Node/Python/Rust/Go, recommend the ecosystem's native tooling.

## How it works

1. **Read the registry** for the library: `~/.claude/skills/_cpp-lib-intel/registry/<libname>.yaml`.
2. **Run the branch fetcher** named in `branch_source.fetcher`. The generic `endoflife.sh` takes a slug argument; library-specific fetchers may take none.
3. **Optionally cross-check** against the project's own release-strategy page for libraries where the registry's `branch_source.notes` flags a known divergence.
4. **Present** branches sorted newest-first, with LTS / non-LTS clearly labeled, EOL dates absolute (not "in 6 months"), and the latest patch per branch.

## Running the OpenSSL branch fetcher

```bash
bash ~/.claude/skills/_cpp-lib-intel/fetchers/branches/endoflife.sh openssl --out /tmp/openssl-branches.json
```

Sub-second over the wire (the endoflife.date API returns ~14 short rows for OpenSSL).

## Currently supported libraries

Whatever has a YAML file under `~/.claude/skills/_cpp-lib-intel/registry/` with a `branch_source` block. As of this writing:

- **openssl** — `branch_source.type: endoflife-api`. Run the generic endoflife.sh fetcher.
- **curl** — `branch_source.type: manual`. The registry's `branch_source.branches[]` carries the data inline (rolling release, no LTS); no fetcher to run. Read it directly from the YAML.

When `type: manual`, do not invoke a fetcher — the registry IS the data.

## Adding a new library

For branch info specifically:

1. Check whether `https://endoflife.date/api/<slug>.json` exists for the library. If yes, point the registry's `branch_source` at the generic `fetchers/branches/endoflife.sh` with the slug as `fetcher_args`.
2. If endoflife.date doesn't cover the library, find the project's own release-policy page or release tag stream (GitHub Releases API works for many) and write a library-specific fetcher under `fetchers/branches/<libname>.{sh,py,js}` emitting JSON per `schema/branch-output.schema.json`.
3. Note in the registry's `branch_source.notes` any quirks (e.g. premium-support tiers, branches not in the public list).

For dependency info — both directions are weaker than CVE research today and warrant per-library curation:

- **What does X depend on?** Read the project's package manifest. For C++ that means conan-center recipe (`conanfile.py` or `conanfile.txt`), vcpkg port (`portfile.cmake`, `vcpkg.json`), or the project's own CMakeLists. There is no clean cross-ecosystem manifest API; document the path in the registry's `deps.manifest` block.
- **What depends on X?** Reverse-deps require searching all manifests in a package index (conan-center, vcpkg). Treat this as a per-question task — search GitHub or the index directly when asked, and record findings in the registry as you accumulate them.

## Output schema (summary)

```
{
  library: string,
  source: { url, method: "endoflife-api"|"json-feed"|"html-scrape"|"manual" },
  fetched_at: ISO8601,
  schema_version: 1,
  branches: [
    {
      branch: "3.5",
      lts: true|false,
      released: "YYYY-MM-DD" | null,
      eol: "YYYY-MM-DD" | true | false | null,   // true = supported, no EOL date set; false = EOL, date unknown
      extended_support: "YYYY-MM-DD" | true | false | null,
      latest_patch: "3.5.6" | null,
      latest_patch_date: "YYYY-MM-DD" | null,
      link: URL | null
    }
  ]
}
```

Full schema: `~/.claude/skills/_cpp-lib-intel/schema/branch-output.schema.json`.

## Pairing with cve-research

The combined "should I upgrade?" workflow:

1. Run `cve-research` for the user's current version → list of open CVEs.
2. Run `dep-and-branch-map` for the same library → which branches are LTS, when each EOLs.
3. For each candidate target version, intersect: "moving from 3.0.13 to 3.0.15 closes CVE-X, CVE-Y, CVE-Z; staying on 3.0 keeps you on the LTS branch through 2026-09-07; moving to 3.5 extends LTS through 2030-04-08 but is a minor-version jump."

Don't merge the two skill invocations into one — run each, read each output, then synthesize. The skills are intentionally independent so each can be invoked alone when only one half of the question matters.

## Caveats

- `endoflife.date` is community-maintained. For high-stakes decisions, cross-check against the project's own release-strategy page (linked in the registry's `branch_source.notes`).
- "LTS" means different things to different projects. The registry's `notes` field documents the project's specific definition (e.g. OpenSSL premium-support tier, gRPC's rolling window).
- Branches with `eol: true` are still supported with no announced EOL; `false` means EOL with date unknown. Distinguish these in your presentation.
