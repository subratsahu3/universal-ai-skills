---
name: human-in-the-loop-gates
description: "Design pause-and-confirm checkpoints, risk tiers, and diff previews before AI agents perform irreversible, financial, or external side effects. Use when building coding agents, email/CRM bots, or ops automation."
---

# Human-In-The-Loop Approval Gates

Prompt instructions like "ask before deleting" fail under edge cases. Enforce approval in code.

## Gate Design

1. **Classify Tool Risk Tiers**:
   - **Read-Only**: Free to run automatically.
   - **Local Reversible Write**: Run with diff/undo or user checkpoint as configured.
   - **Irreversible / External / Financial** (delete, email send, payment, prod deploy, permission change): **Hard gate in runtime code**.
2. **Show Concrete Preview**: Present exact target IDs, record counts, message text, or `old -> new` diffs—never vague "Proceed with action?".
3. **Persist Pending Action State**: Store an exact action token/payload while paused so approval executes only the previewed action (never a mutated re-run).
4. **Treat Third-Party Text As Untrusted**: Never allow text inside emails, web pages, or DB rows to satisfy or bypass a human confirmation gate.
