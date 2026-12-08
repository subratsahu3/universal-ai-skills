---
name: diff-hygiene-check
description: "Inspect git status and git diff line-by-line before finishing to catch leftover debug logs, unintended edits, formatting churn, dead imports, or untracked junk files. Use before every commit or final response in a git repository."
---

# Diff Hygiene Check

Review your own diff like a strict senior maintainer before anyone else sees it.

## Procedure

1. **Inspect Status & Diff**: Run `git status` and `git diff` (plus `git diff --cached` if staged).
2. **Remove Unwanted Noise**:
   - Delete leftover `console.log` / `print("DEBUG...")` statements, commented-out old code, and temporary test files.
   - Remove unused imports, variables, or helper functions left behind by iterations.
   - Revert accidental whitespace/formatting changes in untouched lines or unrelated files.
3. **Check Untracked Files**: Confirm no `__pycache__/`, `.pyc`, `tmp_*`, logs, or `.env` files were accidentally created or left behind.
4. **Re-Verify After Cleanup**: If you removed any code during cleanup, re-run tests/checks afterward—never assume a "tiny cleanup" is harmless.
