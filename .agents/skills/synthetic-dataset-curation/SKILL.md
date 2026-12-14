---
name: synthetic-dataset-curation
description: "Generate, filter, deduplicate, and human-audit synthetic training or eval datasets without model-collapse slop or fabricated ground truth. Use when bootstrapping SFT, DPO, or RAG eval data."
---

# Synthetic Dataset Curation

Uncurated synthetic data amplifies model quirks, repetitive phrasing, and subtle hallucinations.

## Curation Pipeline

1. **Seed From Real Distributions**: Ground generation in real user tasks, real codebases, or verified documents—never prompt `"generate 1,000 random examples"` in a vacuum.
2. **Enforce Diversity & Constraints**: Vary personas, difficulty, input lengths, error cases, and formatting; reject near-duplicate prompts/answers via similarity filtering.
3. **Verify Answers Independently**:
   - For code/math/SQL/tools: run an actual compiler, test suite, or executor to verify ground truth (`execution-filtered` data).
   - For factual QA: verify answers against source passages; discard ungrounded samples.
4. **Human-Audit A Stratified Sample**: Manually inspect at least 30–50 random rows per batch before training or treating the dataset as a benchmark.
