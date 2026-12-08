---
name: spec-before-code
description: "Write a concise contract and acceptance criteria before implementing non-trivial features or multi-file changes. Use when building new modules, APIs, CLI tools, or workflows spanning multiple files."
---

# Mini-Spec Before Code

Prevent half-baked implementations by locking inputs, outputs, and failure modes first.

## 1-Minute Spec Checklist

Before editing multiple files, define:
1. **Inputs & Outputs**: Exact arguments, payloads, file formats, and return types.
2. **Invariants**: What must always remain true (uniqueness, ordering, atomicity, bounds).
3. **Error & Edge Behavior**: What happens on missing input, invalid format, timeout, or partial failure.
4. **Files To Touch**: List the exact files you expect to create or modify.
5. **Acceptance Test**: The concrete command or test that proves the spec is satisfied.

## Rule

If the code diverges from the spec mid-implementation, update the spec consciously instead of leaving mismatched behavior.
