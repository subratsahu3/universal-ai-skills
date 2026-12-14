---
name: eval-contamination-guard
description: "Prevent train/test leakage, near-duplicate paraphrases across splits, label noise, and overfitting prompts to benchmark examples. Use when curating fine-tuning or evaluation datasets for AI models."
---

# Eval & Dataset Contamination Guard

High eval scores mean nothing if your test cases leaked into training data or prompt examples.

## Checklist

1. **Strict Split Isolation**: Group by source document, user/session ID, or problem family *before* splitting train/val/test—never split chunks of the same document across train and test.
2. **Exact & Near-Duplicate Deduplication**: Deduplicate exact hashes and near-duplicates (MinHash / embedding similarity check) between training/few-shot examples and eval sets.
3. **Never Put Eval Cases In Few-Shot Prompts**: Keep held-out eval examples completely out of system prompts and prompt-tuning loops.
4. **Audit Labels & Formatting Bias**: Check class balance, label consistency, and unintended shortcuts (e.g., all positive answers being longer).
5. **Keep A Fresh Holdout**: Maintain a private, rotating holdout slice of real production edge cases.
