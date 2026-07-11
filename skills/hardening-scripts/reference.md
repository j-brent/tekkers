# Script Hardening

## 1. Common Reasons Scripts Fail

### Path & filename issues
- **Unquoted paths with spaces** — `cd $dir` breaks; `cd "$dir"` works.
- **Path separators** — `\` vs `/`; backslashes get eaten as escapes on POSIX.
- **Relative paths** — script assumes it runs from a specific CWD; breaks when called from elsewhere. Anchor to script dir instead.
- **Trailing slashes / double slashes** — `$dir/` + `/file` = `//file`.
- **Case sensitivity** — works on Windows (case-insensitive), fails on Linux.
- **Long paths / special chars** — `&`, `(`, `'`, unicode, `~` not expanded inside quotes.

### Environment assumptions
- **PATH doesn't contain the tool** — works interactively, fails in cron/CI because login profile isn't sourced.
- **Missing/undefined env vars** — expands to empty string; `rm -rf "$ROOT/"` becomes `rm -rf /`.
- **Wrong interpreter** — bash-isms run under `sh`/`dash`; PowerShell 5.1 vs 7 syntax gaps.
- **Line endings** — CRLF in a shell script → `bad interpreter: /bin/bash^M`.
- **Locale/encoding** — UTF-8 vs UTF-16 BOM (PowerShell's default), sorting/collation differences.

### Robustness gaps
- **No error checking** — script continues after a failed step. (`set -euo pipefail` in bash; `$ErrorActionPreference='Stop'` in PS.)
- **Unhandled exit codes** — only the last command's status is checked in a pipeline.
- **Assuming a file/dir exists** — no existence check before read/write.
- **Assuming success of network/disk ops** — no retry, no timeout, no disk-full handling.
- **Race conditions** — reading a file another process is still writing.

### State & permissions
- **Permissions** — not executable, read-only target, needs elevation.
- **File already open / locked** (very common on Windows).
- **Stale state** — leftover temp files, partial output from a prior run.
- **Hardcoded absolute paths** tied to one machine/user.

### Input handling
- **Empty or malformed input** — empty arg list, missing header, unexpected format.
- **Argument parsing** — flags vs positional, quoting lost across a shell boundary.
- **Word-splitting / globbing** — unquoted `$var` splits on spaces or expands `*`.

## 2. Bash-Specific Best Practices & Gotchas

### Set the right options up front
- **`set -euo pipefail`** — the standard safety trio:
  - `-e` exit on any command failure.
  - `-u` error on unset variables (catches typos like `$OUPUT`).
  - `-o pipefail` make a pipeline fail if *any* stage fails, not just the last.
- **`IFS=$'\n\t'`** — drop space from the field separator to tame word-splitting.
- **Caveat on `-e`** — it does *not* fire inside `if`, `&&`, `||`, or command substitution in older bash, and a failing command whose status you check (`cmd || handle`) won't exit. Don't assume `-e` covers everything; check critical commands explicitly.

### Quoting & expansion
- **Always quote expansions** — `"$var"`, `"$@"`, `"${arr[@]}"`. Unquoted values word-split and glob-expand.
- **`"$@"` not `$*`** — `"$@"` preserves each argument; `"$*"` joins them into one string.
- **Braces for clarity/safety** — `"${var}_suffix"` avoids `$var_suffix` being read as a different variable.
- **`${var:-default}`** — provide a default; `${var:?msg}` — fail loudly if unset. Pair with `-u`.
- **Command substitution** — prefer `$(...)` over backticks; nests cleanly and is readable.

### Test constructs
- **Use `[[ ]]` over `[ ]`** — no word-splitting inside, supports `&&`/`||`/`=~`/pattern matching, fewer quoting traps.
- **Numeric comparison** — `(( a > b ))` for arithmetic; `[[ ]]` uses `-lt`/`-gt`, not `<`/`>` (those are string/redirection).
- **String vs number** — `[[ $x == 5 ]]` is a string compare; `(( x == 5 ))` is numeric.

### Common gotchas
- **`cd` without a guard** — `cd "$dir" || exit 1`; never let a failed `cd` run the rest of the script in the wrong directory.
- **Pipe to `while read` runs in a subshell** — variables set inside are lost. Use process substitution: `while read -r l; do ...; done < <(cmd)`.
- **`read` without `-r`** — mangles backslashes. Almost always want `read -r`.
- **Globs that match nothing** — expand to the literal pattern by default. Set `shopt -s nullglob` (or `failglob`) when iterating.
- **Unquoted `$(...)` in a loop** — word-splits the output; quote it or read line-by-line.
- **`for f in $(ls)`** — broken on spaces/newlines. Use `for f in *` or a `find ... -print0 | while IFS= read -r -d ''` loop.
- **Exit code of a function** — it's the last command's status unless you `return` explicitly.
- **`local` masks exit codes** — `local x=$(cmd)` always succeeds (the `local` succeeds); declare then assign on separate lines if you need `cmd`'s status.

### Paths, temp files, cleanup
- **Anchor to script directory** — `SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)`.
- **Safe temp files** — `tmp=$(mktemp)` / `dir=$(mktemp -d)`; never hardcode `/tmp/foo`.
- **Clean up on exit** — `trap 'rm -rf "$tmp"' EXIT` so temp files go even on error or interrupt.
- **Trap signals when needed** — `trap ... INT TERM` for interrupt handling.

### Robustness & debugging
- **`command -v tool >/dev/null || { echo "need tool" >&2; exit 1; }`** — check dependencies exist before using them.
- **Errors to stderr** — `echo "msg" >&2`; keep stdout clean for real output.
- **`bash -n script.sh`** — syntax-check without running.
- **`bash -x script.sh`** or `set -x` — trace execution line by line.
- **ShellCheck** — run it on every script; it catches most of the above automatically.
- **`bash -n script.sh` is a *syntax* check only** — it catches unclosed quotes, `if`/`fi` mismatches, bad redirections, and **nothing else** (not unset vars, not logic, not bad command names). It's the floor, not the ceiling; pair it with ShellCheck and tests.
- **Test with `bats`** (Bash Automated Testing System) or `shunit2` — the tooling behind "make units independently testable" (§4). Even a handful of cases covering the contract's exit codes catches regressions `bash -n` and ShellCheck can't.
- **`#!/usr/bin/env bash`** — portable shebang; don't assume bash lives at `/bin/bash`.

## 3. Python-Specific Best Practices & Gotchas

### Running & environment
- **Use `python3` explicitly** — on many systems `python` is Python 2 or missing entirely.
- **`#!/usr/bin/env python3`** — portable shebang; don't hardcode the interpreter path.
- **Virtual environments** — `python -m venv` and activate it; never `pip install` into the system Python. Pin deps in `requirements.txt` or `pyproject.toml`.
- **`python -m pip`, not bare `pip`** — guarantees you install into the interpreter you're actually running.
- **`if __name__ == "__main__":`** — guard entry-point code so the module can be imported without running.

### Paths & files
- **`pathlib` over string concatenation** — `Path(base) / name` handles separators cross-platform.
- **`__file__` for script-relative paths** — `Path(__file__).resolve().parent`; don't rely on CWD.
- **Always specify encoding** — `open(f, encoding="utf-8")`. The default is platform-dependent (often cp1252 on Windows) and a frequent source of `UnicodeDecodeError`.
- **Use `with open(...)`** — context managers close files even on exception; don't leak handles.
- **Newline handling** — pass `newline=""` to `open` when using the `csv` module to avoid blank lines on Windows.

### Mutable defaults & scoping (classic traps)
- **Never use mutable default args** — `def f(x, items=[])` shares one list across all calls. Use `items=None` then `items = items or []` inside.
- **Late-binding closures** — `[lambda: i for i in range(3)]` all return `2`. Capture with a default arg: `lambda i=i: i`.
- **Class-level mutable attributes** are shared across instances — initialize per-instance in `__init__`.
- **`is` vs `==`** — `is` compares identity, `==` compares value. Use `is` only for `None`/`True`/`False`/sentinels; small-int and string interning makes `is` *look* right until it isn't.

### Error handling
- **Catch specific exceptions** — `except ValueError:`, not bare `except:` (which swallows `KeyboardInterrupt`/`SystemExit` too). At minimum use `except Exception:`.
- **Don't silently `pass`** — log or re-raise; a swallowed exception hides the real failure.
- **`raise ... from e`** — preserve the exception chain when re-raising.
- **`finally` / context managers** for cleanup — runs even when an exception propagates.
- **Check subprocess results** — `subprocess.run(..., check=True)` raises on nonzero exit; without it, failures pass silently.

### Subprocess & shell
- **Avoid `shell=True`** — command injection risk and quoting headaches. Pass a list: `subprocess.run(["git", "status"])`.
- **Capture output explicitly** — `capture_output=True, text=True`; `text=True` decodes bytes to str.
- **`sys.executable`** — re-invoke the *current* interpreter for child Python processes, not whatever `python` resolves to.

### Numbers, types, iteration
- **Float equality** — `0.1 + 0.2 != 0.3`. Use `math.isclose()` or `decimal.Decimal` for money.
- **Integer division** — `/` is float division, `//` is floor division; `//` on negatives rounds toward `-∞`.
- **Modifying a list while iterating** — skips elements or errors. Iterate over a copy (`list(x)`) or build a new list/comprehension.
- **`dict`/`set` ordering** — dicts preserve insertion order (3.7+); sets do not — don't rely on set order.
- **Copy semantics** — assignment aliases; `list(x)`/`x.copy()` is shallow; use `copy.deepcopy` for nested structures.

### Tooling & hygiene
- **Syntax check without running** — `python -m py_compile script.py` (the Python analogue of `bash -n`); catches parse errors only, not logic.
- **Type hints + `mypy`/`pyright`** — catch type errors before runtime.
- **`ruff` / `flake8` + `black`** — lint and auto-format; catches unused imports, undefined names, style drift.
- **Test frameworks** — `pytest` / `unittest` for real tests, `doctest` for examples-as-tests in docstrings, **Hypothesis** for property-based testing (generates edge cases you wouldn't think to write). The tooling behind "make units testable" (§4).
- **Debug with `python -m pdb`** (or `breakpoint()`) — step through instead of scattering `print`s.
- **`logging`, not `print`** — configurable levels, destinations, and timestamps for anything beyond a quick script.
- **`argparse`** for CLI args — free `--help`, validation, and type conversion vs hand-parsing `sys.argv`.
- **Pin dependencies & Python version** — a lockfile (`pip freeze`, `uv.lock`, Poetry) makes runs reproducible.

## 4. Modularity & Composability

These are **language-agnostic design principles**, not shell tricks. They originate in the Unix philosophy but apply equally to Python, Go, services, and libraries — only the "universal interface" changes (text streams for CLIs, function signatures within a program, JSON/HTTP between services).

### The Unix philosophy, in one place
Doug McIlroy's classic summary (the pipe's inventor):
> Write programs that do one thing and do it well. Write programs to work together. Write programs to handle text streams, because that is a universal interface.

Eric Raymond later expanded this in *The Art of Unix Programming* into rules worth internalizing: **Modularity** (simple parts, clean interfaces), **Composition** (design to be connected to other programs), **Separation** (policy from mechanism, interface from engine), **Least Surprise**, and **Silence** (say nothing when there's nothing to say — so output can be piped cleanly).

### Core principles
- **Do one thing well** — single responsibility. A script that fetches *and* transforms *and* uploads is three scripts wearing a trenchcoat. Split them.
- **Clear, minimal contract** — well-defined inputs and outputs. A reader should know what goes in and what comes out without reading the body.
- **Text (or a stable format) as the interface** — line-oriented text, JSON, or CSV. A neutral format is what lets unrelated tools chain together.
- **Compose, don't couple** — small units connected by a thin interface, not one program reaching into another's internals.
- **Separate mechanism from policy** — the engine that does the work shouldn't hardcode the decisions about *when* or *why*. Pass those in.
- **Fail loudly, exit meaningfully** — return proper exit codes / raise typed errors so the caller (script, pipeline, or orchestrator) can react.

### How it maps across languages

| Principle | Bash | Python / general |
|---|---|---|
| One thing well | one script, one job | one function/module, one responsibility |
| Universal interface | stdin/stdout text streams | function signatures; JSON; typed return values |
| Composition | pipes `a \| b \| c` | function composition; imports; `x() → y()` |
| Reuse | source a shared `lib.sh` | import a module/package |
| Contract | args in, text + exit code out | typed params in, typed value out or raised error |
| Silence | print only real output | return data; log side-channel via `logging`, not `print` |

### Practical guidelines
- **Read from stdin / args, write to stdout, errors to stderr.** This single convention is what makes a script pipeable. Keep diagnostics off stdout.
- **One exit code = one meaning.** `0` success, nonzero for distinct failure modes. Callers branch on these.
- **Prefer streaming over buffering** when data is large — process line-by-line so tools compose without loading everything into memory.
- **Push side effects (I/O, network, config) to the edges;** keep the core logic pure and easy to test in isolation. This is the functional-core / imperative-shell pattern, and it's the Python analogue of "separate policy from mechanism."
- **Make units independently testable and runnable.** If you can't invoke it and check its output on its own, it isn't really modular.
- **Design for the caller you don't control yet** — the payoff of a clean contract is reuse in a context you didn't anticipate.

### Design properties: idempotence & dry-run

Two behaviors are decided at design time — you build them *into* the script, they aren't checks you run against it. Both make a side-effecting script safe to operate.

- **Idempotence** — running the script twice produces the same end state as running it once. For anything that mutates state (files, databases, infra), this is a core correctness property: check-before-create, prefer "ensure exists" over "create," make appends conditional. An idempotent script is safe to re-run after a partial failure — a large operational win, and the reason tools like `make` and configuration managers are built around it.
- **Dry-run / no-op mode** — a `--dry-run` flag that runs the decision logic but *prints* the destructive actions instead of performing them (the model behind `rsync -n`, `make -n`, `git … --dry-run`). Invaluable for any script that writes, deletes, or calls out: the caller previews exactly what will happen before committing. Note this is **not** the same as `bash -n` (§2), which only parses syntax — dry-run exercises your actual logic.

### Where it stops being about scripts
The same shape scales up: functions compose into modules, modules into packages, packages into services. A microservice with one responsibility and a JSON API *is* "do one thing well, communicate over a universal interface" at a larger grain. The failure mode is identical too — a monolith that does everything is just a giant script that fetches, transforms, and uploads. So no, these principles are not bash-specific; bash is simply where the composition is most literal.

## 5. Contracts & Assertions

Borrowing from formal methods, you can give a script an explicit **contract**: what it assumes on entry (preconditions), what it guarantees on exit (postconditions), what it touches along the way (side effects), and what invariants hold throughout. This makes a script's obligations legible to callers — the same benefit the modular contracts in Section 4 provide, made explicit and, where possible, enforced.

### The lineage
- **Hoare logic** (Tony Hoare, 1969) — the formal theory. The *Hoare triple* `{P} C {Q}`: if precondition `P` holds before command `C` runs, postcondition `Q` holds after.
- **Design by Contract (DbC)** (Bertrand Meyer, the Eiffel language) — the engineering form, with first-class `require` (preconditions), `ensure` (postconditions), and class `invariant`, all checked at runtime.
- **C++ contracts** — attempted for C++20, pulled, now landing in **C++26** as `pre(...)`, `post(...)`, and `contract_assert(...)`. Same concept, different point on the spectrum.

The key axis: a contract can be **documented** (a comment stating the obligation) or **enforced** (a runtime check that aborts on violation). Both are worth doing — they answer different questions ("what should I pass?" vs. "did it actually hold?").

### Documenting the contract
A structured header block per script or function. The Google Shell Style Guide standardizes `Globals` / `Arguments` / `Outputs` / `Returns`; extend it to full contract terms:

```bash
#######################################
# Precondition:  $INPUT_DIR exists and is readable; jq installed.
# Arguments:     $1 = config path
# Side effects:  writes $OUTPUT_DIR/report.json; creates it if absent.
# Postcondition: report.json is valid JSON with a top-level "results" key.
# Returns:       0 on success; 2 if config missing; 3 on validation failure.
#######################################
```

### Enforcing the contract (the part most people skip)

**Bash** — guard clauses *are* precondition checks:
```bash
[[ -r "$INPUT_DIR" ]] || { echo "precondition: $INPUT_DIR unreadable" >&2; exit 2; }
command -v jq >/dev/null || { echo "precondition: jq required" >&2; exit 2; }
```
Verify postconditions after the fact:
```bash
jq empty "$OUTPUT_DIR/report.json" || { echo "postcondition: invalid JSON" >&2; exit 3; }
```
Wrap these in an `assert()` helper to make the intent explicit.

**Python** — three layers, weakest to strongest:
- `assert precond, "msg"` for cheap checks — but `assert` is stripped under `python -O`, so never use it for security-critical guards; `raise` explicitly there.
- **Type hints + `mypy`/`pyright`** enforce part of the input contract *statically*, before the script runs.
- **Dedicated DbC libraries** — `icontract` and `deal` give real pre/post decorators (`deal` can even do some static verification and property-based test generation from the contracts):
  ```python
  import icontract

  @icontract.require(lambda path: path.exists(), "input must exist")
  @icontract.ensure(lambda result: result.is_file(), "output file produced")
  def build_report(path: Path) -> Path: ...
  ```

### The hard part: side effects
Scripts *are* side effects — files, network, processes — so you can't make them pure. Two moves make contracts work anyway:
1. **Name every side effect** in the header. An undocumented write is a broken contract.
2. **Verify the postcondition after the effect** rather than proving it beforehand — check the file exists, re-parse the output, confirm the row count. Verification-after is the pragmatic substitute for proof.

Heavier formal tooling exists (TLA+, property-based testing with Hypothesis or `deal`) but is usually overkill for a script. The documented-contract-plus-guard-clause pattern captures most of the value.

## 6. Cross-Cutting Correctness & Hardening

The earlier sections are organized by language (§2, §3) or by design principle (§4, §5). This section collects concerns that cut **across** all of those — they apply whatever language you write in, and most are about what happens when a script meets the real world: untrusted input, concurrent runs, partial failures, and the need to know afterward what it did.

### The verification hierarchy

There's no single step that "guarantees" correctness — it's a stack, each rung catching what the ones below miss. Don't stop at the floor:

1. **Syntax check** — `bash -n` / `python -m py_compile` (§2, §3). Necessary but weak: parse errors only.
2. **Static analysis** — ShellCheck / `ruff` + `mypy` (§2, §3). Catches most of this doc's gotchas automatically.
3. **Tests** — `bats` / `pytest` (§2, §3). Catch logic errors the two above can't see.
4. **Design properties** — idempotence and a dry-run mode (§4) make the script *safe* when checks aren't enough.
5. **Automation** — wire steps 1–3 into **pre-commit hooks** and **CI** so they run on every change instead of relying on discipline. This is what turns "things you could do" into "things that actually happened."

### Security & hardening

"Hardening" is largely this. Cross-cutting because injection and secret-leaks look the same in every language:

- **Validate and sanitize input** — never interpolate untrusted data into a command, path, or query. Command injection (`eval`, `bash -c "$user_input"`, `shell=True`), path traversal (`../../etc/passwd`), SQL injection. Prefer arg lists over shell strings; use allow-lists over deny-lists.
- **Never `eval` untrusted input** — and avoid `eval` generally; there's almost always a safer construct (arrays in bash, real data structures in Python).
- **Handle secrets carefully** — don't hardcode credentials; don't pass them in argv (visible in `ps`/process listings); prefer env vars or a secret store; keep them out of logs and error messages. On disk, restrict permissions (`chmod 600`).
- **Least privilege** — don't run as root when you don't need to; create files with minimal permissions (`umask`); request only the access the job requires.

### Atomicity & consistent-state-on-failure

A script interrupted halfway should not leave a mess. The companion to idempotence (§4):

- **Atomic writes** — write to a temp file, then `mv` into place (rename is atomic on the same filesystem). A crash mid-write then leaves either the old file or the new one, never a half-written one. `mktemp` in the *destination* directory so the rename stays on one filesystem.
- **Leave a valid state on failure** — use `trap ... EXIT/ERR` (bash) or `try/finally` + context managers (Python) to roll back or clean up partial work. Checkpoint long jobs so a re-run resumes rather than corrupts.
- **Don't destroy the old until the new is verified** — validate the postcondition (§5) *before* replacing the previous good output.

### Concurrency & locking

If two copies of the script can run at once (cron overlap, a user double-clicks, parallel CI):

- **Mutual exclusion** — a lockfile via `flock` (bash) or `fcntl`/`filelock` (Python) so only one instance touches shared state at a time.
- **Guard against races** — check-then-act is a race if another process can act in between; prefer atomic operations (atomic rename above, `mkdir` as a lock, `O_EXCL` open).
- **Idempotence helps here too** — a truly idempotent script tolerates overlap far better than one that assumes it runs alone.

### Determinism & reproducibility

Same input → same output, on any machine, any day:

- **Control locale** — `LC_ALL=C` for stable sorting and number/date formatting; collation differs by locale and silently changes `sort`/comparison results.
- **Pin everything that varies** — dependency versions (§3), tool versions, and the interpreter itself. A lockfile makes runs reproducible.
- **Isolate time and randomness** — don't let output depend on wall-clock time, timezone, or unseeded randomness unless that's the point; inject a seed or timestamp so a run can be reproduced.

### Observability & diagnosability

When it fails at 3 a.m. in CI, can you tell *why* from the output alone?

- **Log meaningfully to stderr** — not just that it failed, but what it was doing, with what inputs. Use log levels (`DEBUG`/`INFO`/`WARN`/`ERROR`) so noise is filterable.
- **Fail with context** — an error message should name the offending value and the expected condition, not just "error." Tie failures to the exit codes below.
- **Provide a trace mode** — `set -x` (bash) or `--verbose`/`logging` at `DEBUG` (Python), off by default, on when diagnosing.

### Exit-code conventions

§4 says "one exit code = one meaning" — here are the meanings to follow so callers and pipelines can react:

- **`0`** success; **`1`–`125`** application-defined failures (reserve distinct codes for distinct failure modes so a caller can branch).
- **`126`** command found but not executable; **`127`** command not found.
- **`128 + n`** terminated by signal `n` (e.g. `130` = SIGINT/Ctrl-C, `143` = SIGTERM).
- Bash's `sysexits.h` conventions (`64`–`78`, e.g. `EX_USAGE=64`, `EX_DATAERR=65`) are a reasonable scheme when you want standardized codes.
