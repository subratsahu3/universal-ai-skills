---
name: query-rewrite-routing
description: "Resolve multi-turn coreferences, extract metadata filters, decompose multi-hop questions, and skip unnecessary RAG lookups on simple queries. Use when building conversational search or multi-step RAG pipelines."
---

# Query Rewrite & Intent Routing

Searching a vector DB with raw follow-up text like `"what about its pricing?"` fails every time.

## Pipeline Steps

1. **Resolve Coreferences**: Rewrite follow-up questions into standalone queries using recent conversation turns (`"its pricing"` -> `"Acme Pro plan pricing"`).
2. **Classify & Route Intent**:
   - Greeting / chit-chat / meta question -> skip retrieval entirely.
   - Exact lookup (ID, filename, symbol) -> route to lexical/SQL/exact lookup.
   - Broad semantic or multi-part question -> run query decomposition or hybrid RAG.
3. **Extract Structured Filters**: Pull dates, versions, product names, or categories into metadata filters (`year >= 2025`) rather than burying them only in vector text.
4. **Preserve Original Query**: Keep both the raw user query and rewritten query in traces and final generation so subtle user intent isn't lost in rewriting.
