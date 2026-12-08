---
name: test-author
description: "Write high-signal, deterministic tests that verify real behavior and edge cases instead of tautological mocks. Use when adding unit, integration, or regression tests for new features or bug fixes."
---

# High-Signal Test Authoring

Write tests that catch real regressions without coupling to private implementation details.

## Rules

1. **Test Real Behavior, Not Mocks**:
   - Never mock the unit under test or mirror the implementation line-for-line in assertions.
   - Mock only true external boundaries (network APIs, clocks, payment/email providers); use real temp directories, in-memory DBs, or local fixtures whenever practical.
2. **Cover The High-Value Matrix**:
   - **Happy path**: Expected output and state transition for valid input.
   - **Boundaries**: Empty inputs (`""`, `[]`, `{}`), `0`, negative values, max lengths, Unicode, and Windows/POSIX path separators.
   - **Failure paths**: Invalid input, missing files/records, permission errors, and upstream timeouts — assert the expected error type/status, not just "didn't crash".
3. **Deterministic & Isolated**:
   - No reliance on wall-clock timing (`sleep`), network access, or pre-existing local state.
   - Use isolated temp paths/fixtures and clean up in `finally` / teardown hooks.
4. **Prove Each Test Works**:
   - For bug fixes, verify the test **fails** against the buggy behavior (or confirm via mutation) and **passes** after the fix.
   - Run the test suite after the final edit and report exact counts (`X passed, Y failed`).
