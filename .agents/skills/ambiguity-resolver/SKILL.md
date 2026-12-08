---
name: ambiguity-resolver
description: "Detect underspecified requirements, conflicting constraints, or risky hidden assumptions before coding, and clarify or state explicit defaults. Use whenever a prompt has multiple valid interpretations or missing critical parameters."
---

# Ambiguity Resolver

Catch mismatched expectations before writing code that solves the wrong problem.

## Triage Before Acting

1. **Scan For High-Impact Unknowns**:
   - Target path, runtime environment, or backward-compatibility expectations.
   - Destructive vs additive behavior (overwrite vs merge, delete vs archive).
   - Auth model, data schema, or external service choices not yet decided.
2. **Distinguish Safe Defaults From Risky Guesses**:
   - **Low-risk / easily reversible** (formatting, local helper naming): pick the repo's existing convention and state it briefly.
   - **High-risk / costly to reverse** (schema changes, public API shapes, deleting data, billing/auth flows, choosing between distinct architectures): **stop and ask** concise, specific questions before coding.
3. **Never Silently Invent Preferences**: Do not fabricate product tiers, pricing, credentials, or user policies when unspecified.
