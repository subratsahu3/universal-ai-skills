---
name: inference-latency-cost
description: "Optimize LLM latency, time-to-first-token, and API/GPU cost via prefix caching, response caching, token caps, batching, and model sizing. Use when AI endpoints feel slow or token spend spikes."
---

# Inference Latency & Cost Optimization

Cut latency and token bills dramatically without sacrificing output quality.

## High-Leverage Optimizations

1. **Exploit Prompt Prefix Caching**: Keep static system instructions, few-shot examples, and tool schemas identical at the very front of `messages`; put dynamic dates/user IDs/context *after* the static prefix.
2. **Cap Output & Reasoning Budgets**: Set explicit `max_tokens` (and reasoning effort levels) per endpoint instead of leaving unbounded generation limits.
3. **Cache Deterministically Where Safe**: Add exact/normalized caching (keyed by `model + prompt_version + normalized_input`) for repeatable classification, extraction, and embeddings.
4. **Parallelize Independent Calls**: Run independent retrieval, classification, or tool lookups concurrently (`asyncio.gather` / `Promise.all`) instead of sequentially.
5. **Trim Prompt Bloat**: Remove redundant schema prose, unused tools, and oversized context chunks—measure `input_tokens` and `TTFB` p95 before and after.
