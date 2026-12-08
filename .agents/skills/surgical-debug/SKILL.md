---
name: surgical-debug
description: "Diagnose and fix bugs systematically from root cause without guesswork, shotgun edits, or symptom masking. Use whenever troubleshooting errors, failing tests, crashes, regressions, or unexpected runtime behavior."
---

# Surgical Debug & Root-Cause Fix

Replace trial-and-error edits with disciplined diagnosis and minimal fixes.

## Workflow

1. **Reproduce Reliably**:
   - Run the exact failing command, test, or request and capture the full error, stack trace, and exit code.
   - If non-deterministic, identify the triggering condition (input, timing, env var, Windows `\` vs `/` paths, CRLF vs LF) before editing.
2. **Isolate & Trace**:
   - Read the failing frame and its callers/inputs — never guess from the error message alone.
   - Trace backward from the failure point to where invalid state or wrong assumptions first entered.
   - Form one explicit, falsifiable hypothesis ("X fails because Y receives Z when W happens") and test it with targeted inspection or a minimal repro.
   - **Stop Thrashing Rule**: If 2 consecutive hypotheses fail, stop editing, revert speculative tweaks, and re-examine actual runtime state/inputs from scratch.
3. **Fix At The Root Cause**:
   - Make the smallest, cleanest change at the source of the bug.
   - **Never** mask bugs by swallowing exceptions, loosening types/assertions, or deleting failing tests.
   - Check if the same assumption/bug appears in sibling code paths.
4. **Lock In With A Regression Test**:
   - Add or update a focused test that **fails before** the fix and **passes after** the fix.
   - Run both the new regression test and the surrounding test suite to verify zero regressions.
