---
name: concurrency-race-guard
description: "Detect and prevent race conditions, unawaited async calls, deadlocks, stale closures, and shared mutable state bugs. Use whenever writing or debugging async/await, threads, workers, locks, caches, or event-driven code."
---

# Concurrency & Race Condition Guard

Catch timing and shared-state bugs that pass simple single-threaded smoke tests.

## Audit Points

1. **Check Every Async Call**: Ensure every Promise/Task/Coroutine is either `await`ed, explicitly returned, or tracked with error handling (no silent fire-and-forget drops).
2. **Check-Then-Act Races**: Never check `if not exists(key): create(key)` across threads/processes/requests without a lock, atomic DB constraint/upsert, or `O_EXCL`/`mkdir` atomic primitive.
3. **Shared Mutable State**: Avoid module-level mutable globals/caches shared across concurrent requests without synchronization or per-request isolation.
4. **Stale State & Ordering**:
   - In UI/event handlers, cancel or ignore out-of-order async responses (AbortController / request ID check) so older slow responses don't overwrite newer state.
   - Acquire multiple locks in a consistent global order to prevent deadlocks.
5. **Test Concurrently**: Exercise concurrent operations (`Promise.all`, thread pool, parallel requests) when verifying concurrency-sensitive fixes.
