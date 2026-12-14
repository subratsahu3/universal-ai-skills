---
name: deterministic-replay-trace
description: "Capture structured LLM and agent execution traces with prompt versions, model IDs, tool inputs/outputs, and timings so AI failures can be replayed and debugged. Use when building or debugging AI agents and workflows."
---

# Deterministic Replay & AI Tracing

Without full execution traces, non-deterministic AI bugs are nearly impossible to reproduce.

## What Every Trace Span Should Capture

1. **Run Envelope**: `trace_id`, `parent_span_id`, `prompt_version`, `model_id`, `temperature`/`seed`, and `git_sha`.
2. **Exact Inputs & Outputs**: Rendered prompt/messages, tool definitions hash, raw model output, parsed structured output, and validation errors.
3. **Tool & Retrieval Spans**: Tool name, arguments, return status/latency, and exact retrieved chunk IDs + scores.
4. **Usage & Cost**: Input tokens, cached tokens, output tokens, latency (TTFB + total ms), and estimated cost.

## Rules

- **Redact Secrets & PII First**: Scrub keys, auth headers, and sensitive fields *before* writing traces to disk or telemetry backends.
- **Replay Mode**: Support re-running a captured prompt/input snapshot locally against a different model or prompt version for regression debugging.
