---
name: resource-leak-guard
description: "Ensure file handles, database connections, HTTP sessions, subprocesses, timers, streams, and temporary files are reliably closed or cleaned up on both success and error paths. Use when handling I/O, servers, workers, or tests."
---

# Resource & Handle Leak Guard

Prevent silent handle exhaustion, locked files (especially on Windows), and zombie subprocesses.

## Checklist

1. **Always Scope Lifetimes**:
   - Python: `with open(...)`, `contextlib.closing`, `tempfile.TemporaryDirectory()`.
   - JS/TS: `try { ... } finally { ... }`, `AbortController`, close streams/servers/timers in teardown.
   - Go/Rust/C#: `defer`, RAII/`Drop`, `using` / `IAsyncDisposable`.
2. **Clean Up Subprocesses & Background Tasks**: Kill or wait on spawned child processes and clear `setInterval`/timers on shutdown or error.
3. **Windows File Lock Awareness**: On Windows, open handles prevent deleting or renaming files—close readers/writers/DB connections *before* cleanup assertions in tests.
4. **Bound In-Memory Buffers & Caches**: Never let unbounded lists, logs, or in-memory caches grow forever in long-running processes; enforce max sizes or TTLs.
