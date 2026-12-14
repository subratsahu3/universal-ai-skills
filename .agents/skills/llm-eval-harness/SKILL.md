---
name: llm-eval-harness
description: "Build reproducible LLM evaluation suites with golden datasets, deterministic graders, calibrated LLM-as-judge rubrics, and regression gates. Use whenever testing prompts, fine-tunes, RAG pipelines, or AI agents."
---

# LLM Evaluation Harness

Never judge AI quality by eyeballing 3 manual chats. Measure every change systematically.

## Harness Design

1. **Build A Stratified Golden Dataset**: Include normal cases, edge cases, unanswerable/abstention cases, and adversarial inputs (start with 25–100 high-signal cases).
2. **Prefer Deterministic Graders First**:
   - Schema validity, exact/regex match, code execution/unit tests, tool-call assertions, and citation ID checks.
3. **Calibrate LLM-As-Judge Carefully**:
   - Use a binary or narrow rubric (1–3 / Pass-Fail) with explicit criteria and reference answers.
   - Swap pair order in pairwise comparisons to eliminate position bias, and validate the judge against human labels.
4. **Measure Variance & Cost**: Track pass rate (`pass@1` / `pass^k`), latency p50/p95, and cost per eval run.
5. **Pin Baseline & Diff**: Compare candidate runs against the baseline commit and block shipping on regressions.
