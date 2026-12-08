---
name: loop-breaker
description: "Detect and break repetitive edit-fail loops and thrashing behavior when fixes stop making progress. Use whenever the same error persists across two edit attempts or a model starts guessing variations."
---

# Loop Breaker (Anti-Thrashing)

AI models often get trapped in edit → fail → tweak → same fail cycles. Break the loop immediately.

## Trigger

Activate as soon as **two consecutive attempts** fail with the same or oscillating errors.

## Recovery Protocol

1. **Hard Stop**: Stop editing files immediately. Do not try "one more quick tweak".
2. **Undo Speculative Noise**: Revert unverified edits from the failed attempts (`git diff` / `git restore`) if they muddied the baseline.
3. **Challenge Your Core Assumption**:
   - Write down what you *assumed* was true ("I assumed function X was called", "I assumed config Y was loaded").
   - Run a read-only probe (print/log actual runtime values, inspect loaded config path, check process/env/OS behavior) to verify or falsify that assumption.
4. **Zoom Out**: Read the caller, configuration, and environment around the failure — the real bug is usually one layer above or below where you were editing.
5. **Escalate Honestly**: If still blocked after verifying inputs and environment, report the exact verified state and blocker to the user.
