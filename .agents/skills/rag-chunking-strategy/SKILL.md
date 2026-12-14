---
name: rag-chunking-strategy
description: "Chunk documents, code, and tables cleanly along structural boundaries with stable IDs and context headers instead of arbitrary character slicing. Use when building RAG ingestion pipelines or document indexers."
---

# Structure-Aware RAG Chunking

Bad chunking breaks tables, splits code functions in half, and ruins retrieval regardless of how good your LLM is.

## Rules

1. **Chunk By Document Structure First**:
   - **Markdown / Docs**: Split by heading hierarchy (`#` / `##` / `###`) and preserve the heading breadcrumb inside each chunk.
   - **Code**: Split at AST boundaries (classes, functions, modules) with file path + signature header.
   - **Tables**: Keep small tables intact; for large tables, repeat the header row in every split chunk.
2. **Respect Token Bounds & Overlap**: Target coherent chunk sizes (typically ~300–800 tokens depending on embedding model) with small overlap only within prose sections.
3. **Deterministic Chunk IDs**: Derive IDs from `(source_doc_id, content_hash, offset)` so re-ingestion updates cleanly without duplicates.
4. **Store Parent Links**: Link fine retrieval chunks back to their parent section/page so generation can expand context cleanly.
