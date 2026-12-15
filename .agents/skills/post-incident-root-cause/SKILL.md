---
name: post-incident-root-cause
description: "Write structured, blameless post-incident reviews focused on control gaps, detection latency, and concrete engineering remediations. Use after resolving any security or reliability incident."
---

# Post-Incident Security Review

Turn every incident into permanent architectural resilience instead of repeating the same failure.

## Review Structure

1. **Facts & Timeline**: Exact UTC detection time, containment time, resolution time, and affected scope—no speculation.
2. **Root Cause & Control Gaps**: Explain *why* the weakness existed, *why* preventive controls missed it, and *why* detection took as long as it did.
3. **Concrete Action Items**: Assign each follow-up fix an owner, priority, and verifiable acceptance check (e.g., new unit test, IAM policy, CI check, or alert).
4. **Blameless Focus**: Fix broken systems, unclear defaults, and missing guardrails—never blame individual operators.
