---
name: retry-idempotency
description: "Design network calls, jobs, webhooks, and batch scripts to handle timeouts, partial failures, backoff, and safe retries without duplicate side effects. Use when calling external APIs, processing queues, or writing automation scripts."
---

# Retry & Idempotency Guard

External calls fail, time out, and run twice. Make operations safe to retry.

## Rules

1. **Always Set Timeouts**: Never issue an unbounded HTTP, DB, or subprocess call without an explicit timeout.
2. **Retry Only Transient Failures**:
   - Retry timeouts, `429`, and `5xx` with exponential backoff + jitter and a strict max-attempt cap.
   - Do **not** blindly retry `400`/`401`/`403`/`404` validation/auth failures.
3. **Idempotent Side Effects**:
   - Use idempotency keys, conditional upserts, or atomic temp-file + rename so re-running after a partial crash does not duplicate rows, charges, or corrupted files.
4. **Checkpoint Long Batches**: Record progress or skip already-completed items cleanly so interrupted batch scripts resume instead of restarting from zero.
