---
name: flaky-test-triage
description: "Diagnose and permanently fix intermittent or order-dependent test failures instead of re-running until green. Use whenever a test passes sometimes and fails other times or fails only in CI/parallel runs."
---

# Flaky Test Triage

A flaky test is a real bug in either the code or the test isolation. Never ignore it by retrying.

## Common Root Causes To Check

1. **Shared Mutable State**: Global singletons, module caches, env vars, or uncleaned temp files leaking between tests.
2. **Time & Timers**: `sleep()` races, wall-clock comparisons near midnight/second boundaries—replace with fake clocks, deterministic polling with deadlines, or explicit signals.
3. **Port / Resource Collisions**: Hardcoded ports or shared temp filenames failing in parallel runs—bind port `0` (ephemeral) and use unique per-test temp dirs.
4. **Non-Deterministic Ordering**: Tests asserting exact dict/set/filesystem `readdir` order without sorting first.
5. **Reproduce Under Stress**: Run the test in a loop (`10–20` iterations) or in parallel/shuffled order to prove the flakiness is truly gone after fixing.
