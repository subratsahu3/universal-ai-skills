---
name: embedding-index-hygiene
description: "Prevent silent vector index corruption by pinning embedding model IDs, dimensions, distance metrics, content hashes, and stale-vector deletion. Use when creating, migrating, or syncing vector databases and embeddings."
---

# Embedding & Vector Index Hygiene

Changing an embedding model without re-indexing silently breaks similarity search without throwing an error.

## Mandatory Invariants

1. **Pin Index Metadata**: Store `embedding_model`, `dimensions`, `distance_metric`, and `chunker_version` alongside the index/collection; fail fast at startup if runtime config disagrees.
2. **Never Mix Models In One Space**: Vectors from different models or dimensions cannot be compared—use versioned collections/namespaces when upgrading and swap atomically after backfill.
3. **Content-Hash Deduplication**: Hash normalized chunk text before calling the embedding API so unchanged documents are skipped cleanly on re-sync.
4. **Handle Deletes & Updates**: Delete or tomb-stone vectors whenever source documents are edited or removed so RAG never cites deleted facts.
5. **Batch & Rate-Limit Safely**: Embed in bounded batches with retries and explicit timeouts.
