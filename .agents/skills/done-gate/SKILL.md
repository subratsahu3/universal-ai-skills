---
name: done-gate
description: "Require end-to-end verification before claiming any coding or debugging task is complete. Use before finishing any implementation, bug fix, refactor, config change, or script creation."
---

# Verification & Done-Gate

Never claim a task is complete based on intuition or pre-edit checks. Prove that the final state works.

## Procedure

1. **Define Checks For This Change**: Pick the checks that actually exercise what changed:
   - Syntax / typecheck (`tsc --noEmit`, `python -m py_compile`, `mypy`, `cargo check`, `go vet`, `node --check`)
   - Unit / integration tests covering the modified behavior
   - Linter / formatter check (if configured in the repo)
   - Build / bundle step (if applicable)
   - Runtime smoke test (CLI `--help` / sample input, HTTP request, or script run — especially when a standalone script has no test suite)
2. **Run After Final Edit**: Execute all selected checks **after** your last file modification. Any earlier run is stale.
3. **Inspect Full Evidence**:
   - Read the actual exit code and output (watch for silently skipped tests, warnings-as-errors, or mocked passes).
   - If a check fails, fix the root cause and re-run from step 2.
4. **Diff & Hygiene Check**:
   - Inspect changed files (`git status` / `git diff` when in a git repo) to confirm no unintended edits, leftover debug prints, temp files, or secrets were introduced.
5. **Report With Evidence**: Summarize only what you directly observed using a compact verification table:

| Check | Command | Outcome | Scope / Notes |
| :--- | :--- | :--- | :--- |
| Typecheck | `<exact cmd>` | Pass / Fail | `<scope>` |
| Tests | `<exact cmd>` | `<X passed, 0 failed>` | `<exact target>` |

If a check could not run (e.g., missing dependency or environment limit), state `NOT RUN` and why.
