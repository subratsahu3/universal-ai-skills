---
name: model-handoff
description: "Create or resume structured cross-model state handoffs so work can move cleanly between different AI models or sessions without losing context or repeating failed attempts. Use when starting a resumed task, switching models, pausing work, or finishing a milestone."
---

# Cross-Model Handoff & Memory

Keep project state portable across Gemini, Claude, GPT/Codex, Cursor, and local models.

## Resuming From a Handoff

1. Check for `.agents/HANDOFF.md` or `HANDOFF.md` in the project root before exploring or editing.
2. Read it completely, verify the referenced files still exist, and continue from **Exact Next Step** without repeating listed dead ends.

## Writing or Updating a Handoff

Copy and fill [HANDOFF_TEMPLATE.md](./resources/HANDOFF_TEMPLATE.md) into the project's `.agents/HANDOFF.md` whenever pausing, switching models, approaching context limits, or completing a phase.

Keep it under 120 lines and include only concrete facts:
1. **Goal & Constraints**: What "done" looks like and any non-negotiable rules (including target paths).
2. **Current Status**: What is implemented vs remaining.
3. **Files Touched**: Exact paths and one-line purpose of each change.
4. **Verified vs Unverified**: Exact commands run after the last edit and their results; list anything not yet tested.
5. **Dead Ends / Do Not Repeat**: Approaches already tried and why they failed.
6. **Exact Next Step**: The single next concrete action the incoming model should take.

## Validation

Confirm `.agents/HANDOFF.md` contains no secrets, tokens, or vague statements like "almost done" without specific file paths and next commands.
