---
name: citation-grounding-rag
description: "Enforce chunk-level citations, clean abstention when evidence is missing, and claim verification in RAG answers. Use when building Q&A assistants, research tools, or knowledge-base copilots."
---

# Citation & Evidence Grounding for RAG

Force retrieval-augmented models to prove every claim from retrieved sources or honestly say they don't know.

## Rules

1. **Tag Every Retrieved Chunk**: Assign short stable IDs (`[C1]`, `[C2]`) in the prompt context mapped to source URL/path + title.
2. **Require Inline Evidence Binding**: Instruct the model to attach `[C#]` to factual claims and forbid citing IDs not present in the context.
3. **Explicit Abstention Rule**: When retrieved chunks have low relevance or lack the answer, instruct the model to state what is missing instead of filling gaps from parametric memory.
4. **Verify Citations Programmatically**: Check that every `[C#]` in the response exists in the retrieved set and strip/flag ungrounded citations before display.
5. **Preserve Conflicts**: If `[C1]` and `[C2]` contradict each other, surface both sources and timestamps rather than silently picking one.
