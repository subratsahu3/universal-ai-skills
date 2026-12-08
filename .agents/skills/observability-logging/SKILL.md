---
name: observability-logging
description: "Add structured, actionable, secret-free logging and contextual error reporting without noisy console spam. Use when building services, CLIs, background workers, or diagnosing production behavior."
---

# Observability & Actionable Logging

Make failures self-explanatory in logs without leaking secrets or drowning operators in noise.

## Rules

1. **Log Context, Not Just Strings**: Include the operation name, correlation/request ID, entity ID, duration, and error cause—never bare `"something failed"`.
2. **Respect Log Levels**:
   - `ERROR`: Actionable failure requiring attention (with root cause).
   - `WARN`: Recoverable anomaly or fallback triggered.
   - `INFO`: Key lifecycle milestones (startup, config loaded, job completed).
   - `DEBUG`: Detailed diagnostics disabled by default in production.
3. **Never Log Secrets Or PII**: Redact tokens, passwords, authorization headers, cookies, and full payment/personal records.
4. **No Noisy Loop Spam**: Never log every iteration of a 10,000-item loop at `INFO`; log start, periodic summary, and failures.
