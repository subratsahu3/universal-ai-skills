---
name: fine-tuning-preflight
description: "Run mandatory pre-flight checks before launching LLM SFT, LoRA, or DPO fine-tuning jobs to prevent silent token, chat-template, or loss-masking bugs. Use before training runs."
---

# Fine-Tuning Preflight Guard

Most failed fine-tunes waste GPU hours because of silent chat-template or label-masking bugs—not bad hyperparameters.

## Preflight Checklist (Before Full Training)

1. **Inspect Rendered Tokens Directly**: Decode 5 formatted training samples back from token IDs and verify special tokens (`BOS`, `EOS`, `<|assistant|>`, stop tokens) match the target inference template exactly.
2. **Verify Loss Masking**: Confirm prompt/system/user tokens are masked (`-100`) if doing assistant-only SFT, and verify `EOS` is **not** masked (otherwise the model never learns to stop!).
3. **Check Sequence Length Distribution**: Measure p50/p95/max token lengths so `max_seq_len` isn't silently truncating answers/labels.
4. **Overfit A 10-Sample Smoke Run**: Run 10–30 steps on a tiny slice first to confirm loss drops cleanly, checkpoints save/resume, and VRAM fits with margin.
5. **Measure Base Model Eval First**: Always record baseline eval metrics *before* fine-tuning so you know whether training actually improved target tasks without breaking general capability.
