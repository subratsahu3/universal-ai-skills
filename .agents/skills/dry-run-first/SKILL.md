---
name: dry-run-first
description: "Require previewing destructive, bulk, or irreversible operations with a dry-run or item count before executing. Use before bulk file moves/deletes, database updates/deletes, mass refactors, cloud resource changes, or automated scripts."
---

# Dry-Run & Preview First

Never run an irreversible bulk operation without seeing exactly what it will touch.

## Procedure

1. **Classify Risk**: Any script or command that deletes, overwrites, moves >1 file, mutates database rows, or modifies cloud/remote state is high-risk.
2. **Preview First**:
   - Use built-in preview flags (`--dry-run`, `-WhatIf`, `git clean -n`, `EXPLAIN` / `SELECT COUNT(*)`) before executing.
   - If no dry-run flag exists, run a read-only print of the exact target list and count first.
3. **Verify Count & Scope**: Confirm the preview matches expectations (no unexpected parent directory, wildcard expansion, or missing `WHERE` clause).
4. **Execute & Verify**: Run the real operation only after the preview looks clean, then verify the post-state.
