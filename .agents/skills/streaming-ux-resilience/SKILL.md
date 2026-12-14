---
name: streaming-ux-resilience
description: "Build reliable SSE or WebSocket AI streaming with partial payload handling, cancellation cleanup, reconnect recovery, and clean mid-stream error states. Use when building streaming AI APIs or chat UIs."
---

# Streaming AI UX & Resilience

Streaming breaks in ugly ways on slow networks, user aborts, or mid-response provider drops.

## Rules

1. **Propagate Cancellation End-To-End**: Wire client `AbortController` / socket close events directly to the server's upstream LLM request so canceled streams stop burning tokens immediately.
2. **Handle Partial Chunks Safely**: Never assume one SSE frame equals one JSON object or complete markdown fence; buffer incomplete lines and parse incrementally.
3. **Never Leave UI Or DB Half-Broken**:
   - Emit explicit `start`, `delta`, `error`, and `done` events.
   - Persist partial assistant text clearly marked as `interrupted`/`failed` (or roll back) so refresh doesn't silently lose or corrupt thread state.
4. **Set Heartbeats & Read Timeouts**: Detect stalled upstream streams cleanly and surface a retry option without duplicating the user's message.
