---
name: refactor-invariants
description: "Preserve exact external behavior during code refactoring using baseline tests, small reversible steps, and post-step verification. Use whenever restructuring, extracting modules, renaming APIs, or cleaning up legacy code."
---

# Safe Refactoring & Behavior Invariants

Never break working behavior while trying to make code prettier.

## Protocol

1. **Lock A Baseline First**: Run existing tests (or write a quick characterization test covering current inputs/outputs) *before* changing any structure.
2. **Separate Refactor From Feature/Fix**: Do not mix structural reorganization and behavior changes in the same step—make it obvious what changed behavior vs what only moved code.
3. **Small Reversible Steps**: Extract, rename, or simplify one piece at a time and re-run tests after each step.
4. **Verify Invariants**: Confirm public exports, return types, error types, and performance characteristics remain equivalent (or explicitly documented if intentionally changed).
