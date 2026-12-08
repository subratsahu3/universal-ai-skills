---
name: context-anchor
description: "Re-anchor key goals, constraints, file paths, and non-negotiable rules before major phases or after long outputs so AI models do not drift or forget earlier instructions. Use during long multi-step tasks or after bulky tool outputs."
---

# Context Anchor

Prevent instruction drift and mid-task amnesia in long conversations.

## When To Anchor

- Before starting implementation after exploration or planning.
- Immediately after any large search output, build log, or test dump (>100 lines).
- Whenever switching between sub-tasks or resuming after context compaction.

## Anchor Routine (10 Seconds)

1. **Restate The Contract Internally**:
   - **Goal**: What exact outcome the user asked for.
   - **Hard Constraints**: Paths, OS/shell rules, forbidden actions, security/style constraints.
   - **Out of Scope**: Things explicitly NOT requested.
2. **Check Against Current Plan**: Verify your next edit still directly serves the user's goal rather than an accidental tangent.
3. **Refresh Ground Truth**: Re-read the exact target lines of a file before editing if many turns or edits have passed since you last read it.
