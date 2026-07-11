---
name: hardening-scripts
description: Write shell (bash) and Python scripts that don't fail — anticipate and prevent the common, avoidable causes of breakage before they happen (spaces in paths, unset env vars, wrong interpreter, encoding/line-endings, missing dependencies, unquoted expansions); fail loudly and meaningfully when failure is genuinely unavoidable; and structure scripts along Unix-philosophy lines (do one thing well, clean contracts, composable, testable). Use when writing a new script, reviewing or hardening an existing one, or debugging a script that failed. Trigger phrases include "harden this script", "make this script robust", "why does my script fail", "make sure this doesn't break", "review this bash", "is this script portable".
metadata:
  author: br
  version: "1.0"
---

# Script Hardening

The goal, in priority order: (1) stop the script from failing in the first place — anticipate the common, avoidable causes of breakage and design them out; (2) when failure is genuinely unavoidable, fail loudly and meaningfully rather than silently limping on; (3) structure the script so it does one thing well and composes cleanly with others (Unix philosophy). A script that runs interactively should run the same on another machine or CI runner.

## When to use

- **Writing** a new bash / Python script → build in prevention from the start (non-negotiables below) and structure it per the composability principles.
- **Reviewing / hardening** an existing script → audit it against the checklists, flag each gap with the fix.
- **Debugging** a failing script → start from the failure triage, then design out the root cause so it can't recur.

Work from the rules below. When you hit a specific case they don't cover, look it up in [`reference.md`](./reference.md) — it holds the full catalog. Open only the section you need (see "Deeper reference" at the end for what's where); don't read it end-to-end.

## Non-negotiables

Apply these unless the user's context makes one wrong. When hardening someone else's script, treat a missing one as a finding.

**Bash**
- Start with `set -euo pipefail`. Know its blind spots: `-e` doesn't fire inside `if`/`&&`/`||`/command substitution, so check critical commands explicitly.
- Quote every expansion: `"$var"`, `"$@"` (never `$*`), `"${arr[@]}"`.
- Guard `cd`: `cd "$dir" || exit 1`. Never let a failed `cd` run the rest in the wrong directory.
- Anchor to the script's own dir, don't assume CWD: `SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)`.
- `mktemp` for temp files + `trap 'rm -rf "$tmp"' EXIT` to clean up on any exit.
- Check dependencies exist before use: `command -v tool >/dev/null || { echo "need tool" >&2; exit 1; }`.
- Portable shebang `#!/usr/bin/env bash`; diagnostics to stderr, real output to stdout.

**Python**
- Portable shebang `#!/usr/bin/env python3`; run inside a venv, install with `python -m pip`.
- `pathlib` for paths, `__file__` (not CWD) for script-relative locations.
- Always pass `encoding="utf-8"` to `open` (Windows default is not UTF-8); use `with open(...)`.
- No mutable default args (`items=None` → `items = items or []`).
- Catch specific exceptions, never bare `except:`; never silently `pass` — log or re-raise.
- `subprocess.run(..., check=True)` and pass an arg list, not `shell=True`.
- `logging` not `print`; `argparse` for CLI args.

**Any script (security — always)**
- Never interpolate untrusted input into a command, path, or query. Prefer arg lists over shell strings and allow-lists over deny-lists; never `eval` untrusted input.
- Keep secrets out of argv (visible in `ps`) and out of logs, don't hardcode them, and `chmod 600` on disk. Run with least privilege.

## Structure & composability

Prevention isn't only about individual gotchas — a well-structured script fails less because it does less. Apply the Unix-philosophy principles (full treatment in `reference.md` §4):

- **Do one thing well.** A script that fetches *and* transforms *and* uploads is three scripts wearing a trenchcoat — split it. Single responsibility means fewer places to break.
- **Clear contract.** Read from args/stdin, write real output to stdout, errors to stderr, exit `0`/nonzero meaningfully. A caller should know what goes in and comes out without reading the body.
- **Compose, don't couple.** Small units joined by a thin interface (text, JSON, exit codes), not one program reaching into another's internals.
- **Separate mechanism from policy.** The engine that does the work shouldn't hardcode *when* or *why* — pass those in.
- **Push side effects to the edges.** Keep core logic pure and independently testable (functional core, imperative shell). If you can't invoke a unit and check its output alone, it isn't modular.

## Writing a good script

Author in this order — it front-loads the thinking that prevents failure:

1. **State the contract first.** Before any logic, write the header block: what the script assumes on entry (**preconditions**), what it guarantees on exit (**postconditions**), what it touches (**side effects**), and what each **exit code** means. Writing this first surfaces hidden assumptions. Use the Google Shell Style Guide's `Globals` / `Arguments` / `Outputs` / `Returns` block, extended with pre/postconditions.
2. **Set safety options** — `set -euo pipefail` (bash); explicit error handling (Python).
3. **Enforce preconditions with guard clauses** — check inputs, dependencies, and files *before* doing work; fail early with a clear stderr message and a distinct exit code.
4. **Do the one job** — focused core logic, side effects at the edges.
5. **Verify postconditions after the side effect** — re-check that the output actually holds (file exists, valid JSON, expected row count). Verification-after is the pragmatic substitute for proof, since a script can't be pure.

### Worked example (bash)

```bash
#!/usr/bin/env bash
set -euo pipefail

#######################################
# Precondition:  $1 (config) is a readable file; jq installed.
# Arguments:     $1 = config path
# Side effects:  atomically writes ./out/report.json via temp+rename (creates ./out if absent).
# Postcondition: report.json is valid JSON with a top-level "results" key.
# Returns:       0 ok; 2 bad/missing input; 3 postcondition failed.
#######################################

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
config=${1:?usage: build-report <config-path>}

# Preconditions (guard clauses)
[[ -r "$config" ]]      || { echo "precondition: config unreadable: $config" >&2; exit 2; }
command -v jq >/dev/null || { echo "precondition: jq required" >&2; exit 2; }

out="$SCRIPT_DIR/out"
mkdir -p "$out"
tmp=$(mktemp "$out/report.XXXXXX.json")   # temp in the destination dir → rename stays on one fs
trap 'rm -f "$tmp"' EXIT

# Core work (one job) — your logic in place of generate_report
generate_report "$config" > "$tmp"

# Verify the postcondition BEFORE publishing, then move into place atomically
jq -e '.results' "$tmp" >/dev/null \
  || { echo "postcondition: report.json missing .results" >&2; exit 3; }
mv -f "$tmp" "$out/report.json"
```

Nearly every rule in this skill shows up in those ~25 lines: portable shebang, safety options, script-dir anchoring, `${1:?}` for a required arg, dependency and input guards, one named side effect, an atomic write (temp → verify → `mv`) with `trap` cleanup, and a verified postcondition.

### Contracts in Python

- `assert precond, "msg"` for cheap checks — but `assert` is stripped under `python -O`, so `raise` explicitly for anything security-critical.
- Type hints + `mypy`/`pyright` enforce part of the input contract *statically*, before the script runs.
- `icontract` / `deal` provide real `@require` / `@ensure` decorators when a script warrants them.

Full lineage and detail: `reference.md` §5.

### When this skill is ambiguous

Defer to the **Google Shell Style Guide** (https://google.github.io/styleguide/shellguide.html) for shell questions this skill doesn't settle — naming, formatting, function layout, header conventions. For Python, the **Google Python Style Guide** (https://google.github.io/styleguide/pyguide.html) is the equivalent tie-breaker.

## Hardening for the real world

Beyond "does it run correctly once" — apply these to any script that writes, deletes, runs concurrently, or has to be debugged later (full treatment in `reference.md` §6; idempotence/dry-run in §4):

- **Atomic writes** — write to a temp file, then `mv` into place (atomic on one filesystem); a crash leaves the old file or the new, never a half-written one. Don't delete the old output until the new one passes its postcondition.
- **Idempotence** — a state-mutating script should reach the same end state run twice as run once (check-before-create, "ensure exists" over "create"). This makes re-running after a partial failure safe.
- **Dry-run** — for anything destructive, a `--dry-run` that prints the actions instead of performing them (like `rsync -n`). Not the same as `bash -n`, which only checks syntax.
- **Concurrency** — if two copies can run at once (cron overlap, a double-click), take a lock (`flock` / `filelock`); prefer atomic operations over check-then-act races.
- **Determinism** — `LC_ALL=C` for stable sorting/formatting; pin dependency and tool versions; don't depend on wall-clock time or unseeded randomness unless that's the point.
- **Observability** — log to stderr with context (name the offending value and the expected condition, not just "error") and levels; a trace mode off by default (`set -x` / `logging` at `DEBUG`).
- **Exit codes** — one code per failure mode so callers can branch: `0` ok; `1`–`125` app-defined; `126` not executable, `127` not found; `128+n` killed by signal `n` (`130` = Ctrl-C).

## Failure triage

When a script "works on my machine" but fails elsewhere, check in this order — these cover the large majority of breakage (full list in `reference.md` §1):

1. **Paths** — unquoted spaces, `\` vs `/`, relative-CWD assumptions, trailing/double slashes, case sensitivity.
2. **Environment** — tool not on `PATH` under cron/CI (login profile not sourced), unset env var expanding to empty (`rm -rf "$ROOT/"` → `rm -rf /`), wrong interpreter (`sh` vs `bash`, bash-isms under `dash`).
3. **Encoding / line endings** — CRLF → `bad interpreter: /bin/bash^M`; UTF-8 vs UTF-16 BOM.
4. **Unchecked failures** — script continued past a failed step; only the last stage of a pipeline was checked.
5. **State & permissions** — not executable, target read-only or locked (common on Windows), stale temp/partial output from a prior run.
6. **Input** — empty/malformed input, lost quoting across a shell boundary, unquoted `$var` word-splitting or glob-expanding.

## Reviewing a script

1. Identify shell/interpreter and intended run context (interactive, cron, CI, another OS).
2. Walk the non-negotiables for that language; note each missing one as a finding with the concrete fix.
3. Run the failure triage against how it's actually invoked.
4. **Walk the verification hierarchy** — each rung catches what the ones below miss; don't stop at the floor:
   - *Syntax* — `bash -n` / `python -m py_compile` (parse errors only).
   - *Static analysis* — **ShellCheck** / **ruff** + **mypy/pyright**; catches most of the catalog automatically.
   - *Tests* — `bats` (bash) / `pytest` (Python), plus **Hypothesis** for property-based edge cases; cover at least each documented exit code.
   - *Design & automation* — idempotence / dry-run where relevant, then wire the above into pre-commit / CI so they run on every change, not on discipline.
5. Report findings most-to-least severe, each with the one-line fix.

## Deeper reference

Lookup index for [`reference.md`](./reference.md) — go to a section when the rules above don't settle the case in front of you:

- **§1 — a failure you can't place.** Full catalog of why scripts break (paths, environment, robustness, state/permissions, input), more granular than the triage list.
- **§2 — a bash construct behaving unexpectedly.** Test constructs (`[[ ]]`/`(( ))`), subshell/process-substitution, `read -r`, globbing, function/`local` exit codes, `IFS`, tracing.
- **§3 — a Python trap.** Late-binding closures, `is` vs `==`, float/int-division, list-mutation-while-iterating, copy semantics, `csv`/encoding, subprocess, `sys.executable`.
- **§4 — a design/structure question.** The cross-language principle→bash→Python mapping table, streaming vs buffering, the design properties idempotence & dry-run mode, scaling from scripts to services.
- **§5 — formalizing a contract.** Lineage (Hoare logic, Design by Contract, C++26), documented-vs-enforced, and handling side effects you can't prove pure.
- **§6 — real-world hardening beyond one language.** The verification hierarchy (syntax → static analysis → tests → design properties → CI), security (injection, secrets, least privilege), atomicity & consistent-state-on-failure, concurrency & locking, determinism/reproducibility, observability, and exit-code conventions.
