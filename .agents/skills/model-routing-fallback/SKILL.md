---
name: model-routing-fallback
description: "Route AI requests across fast, reasoning, and local models by task difficulty, latency, and cost with clean provider adapters and fallback chains. Use when building multi-model AI backends or LLM gateways."
---

# Model Routing & Fallback

Stop sending trivial classification to expensive frontier models or hard reasoning to tiny models without fallbacks.

## Architecture Rules

1. **Abstract Behind A Thin Adapter**: Keep provider-specific SDK calls behind a single normalized interface (messages, tools, schema, usage/cost metadata) so models can swap without rewriting app logic.
2. **Route By Capability Tier**:
   - **Small/Fast Tier**: Classification, extraction, routing, short summaries.
   - **Frontier/Reasoning Tier**: Multi-step planning, complex code synthesis, ambiguous judgment.
   - **Local/Offline Tier**: Privacy-sensitive or zero-marginal-cost batch jobs.
3. **Verify Capability Before Fallback**: Only fall back to a model that supports the required features (tool calling, JSON schema, context size, vision).
4. **Circuit Breakers & Budgets**: On `429`/`5xx`/timeouts, switch to backup model/region with bounded retries; never retry indefinitely across providers.
5. **Log Model Identity**: Record exact model ID, route reason, latency, and token cost per request for tuning.
