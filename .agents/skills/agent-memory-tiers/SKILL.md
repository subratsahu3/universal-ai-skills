---
name: agent-memory-tiers
description: "Architect working, episodic, semantic, and procedural memory tiers for AI agents with provenance, TTL, and conflict resolution. Use when building stateful assistants, personalized agents, or cross-session memory systems."
---

# Agent Memory Architecture

Dumping every message into a vector database creates noisy, contradictory agent memory. Separate memory by purpose.

## Four Memory Tiers

1. **Working Memory (In-Context)**: Active task state, current plan, recent turns—ephemeral and tightly budgeted.
2. **Episodic Memory (Session Summaries)**: Timestamped outcomes, decisions, and unresolved follow-ups stored per session/thread.
3. **Semantic Memory (Facts & Preferences)**: Structured user/project facts with explicit `source`, `updated_at`, and `confidence`—never overwrite newer truths with stale embeddings.
4. **Procedural Memory (Skills & Rules)**: Versioned instructions/workflows loaded only when relevant.

## Hygiene Rules

- **Scope By Tenant & User**: Enforce strict user/workspace isolation on every memory read and write.
- **Resolve Contradictions Explicitly**: Support updates/deletions ("user moved from X to Y") rather than keeping both conflicting memories forever.
- **Never Trust Memory As Authorization**: Stored memory is context, not proof of permission or secret validity.
