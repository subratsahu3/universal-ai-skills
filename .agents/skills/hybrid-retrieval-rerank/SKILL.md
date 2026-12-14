---
name: hybrid-retrieval-rerank
description: "Combine dense vector search with lexical BM25/FTS, metadata pre-filtering, Reciprocal Rank Fusion, and reranking instead of relying on raw cosine top-k alone. Use when building or tuning RAG search quality."
---

# Hybrid Retrieval & Reranking

Dense embeddings miss exact error codes, IDs, and rare terms; keyword search misses synonyms. Combine both.

## Retrieval Pipeline

1. **Pre-Filter By Metadata**: Filter by tenant, permissions, language, date range, or source type *before* scoring—never leak unauthorized chunks into context.
2. **Run Hybrid Candidates**:
   - **Dense Vector Search** (semantic similarity) + **Lexical Search** (BM25 / Postgres FTS / FTS5 for exact symbols, SKUs, error strings).
3. **Fuse & Deduplicate**: Combine ranked lists with Reciprocal Rank Fusion (RRF) and drop near-duplicate chunks.
4. **Rerank Top Candidates**: Pass top ~20–50 candidates through a cross-encoder or lightweight reranker down to the top ~5–10 chunks packed into the prompt.
5. **Measure Retrieval Separately From Generation**: Track Recall@k and MRR on a golden query set so you know whether errors come from bad retrieval or bad prompting.
