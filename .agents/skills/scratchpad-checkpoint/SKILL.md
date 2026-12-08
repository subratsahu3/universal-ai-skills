---
name: scratchpad-checkpoint
description: "Persist structured working memory to .agents/SCRATCHPAD.md during complex multi-step work so long tasks survive context compaction without losing findings or repeating steps. Use on multi-file features, deep investigations, or tasks spanning 5+ steps."
---

# Scratchpad Checkpoint

Externalize working memory so neither context limits nor model switches erase what you already discovered.

## Workflow

1. **Create `.agents/SCRATCHPAD.md` Early** (only for multi-step/complex tasks; clean it up or keep only if useful when finished).
2. **Keep It Crisp (Under 80 Lines)** with four sections:
   - **Objective & Constraints**: 2–3 bullets.
   - **Confirmed Facts**: Exact file paths, line ranges, symbol names, and observed behaviors already verified.
   - **Progress Checklist**: `[x]` completed vs `[ ]` remaining steps.
   - **Failed / Ruled-Out Paths**: What was checked and eliminated so you never re-test it.
3. **Update At Each Phase Transition**: Overwrite stale sections rather than appending endless logs.
4. **Delete Temporary Scratchpad**: If the repo shouldn't keep working notes, remove `.agents/SCRATCHPAD.md` before final commit (unless converting it to `.agents/HANDOFF.md`).
