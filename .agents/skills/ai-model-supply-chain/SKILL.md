---
name: ai-model-supply-chain
description: "Verify AI model weights, adapters, and checkpoints before loading using SHA-256 hashes, safe tensor formats, and trusted provenance. Use when downloading or serving open-weight LLMs and LoRA adapters."
---

# AI Model & Weight Supply-Chain Defense

Untrusted model checkpoints can execute arbitrary code on load if using unsafe serialization formats.

## Rules

1. **Ban Unsafe Checkpoint Formats**: Prefer `safetensors` / GGUF over raw Python `pickle` (`.pkl`, `.pt`, `.bin`) weights from untrusted sources.
2. **Verify Checksums & Provenance**: Pin exact model revisions/commit hashes and verify SHA-256 digests before loading weights in inference or training workers.
3. **Disable Untrusted Remote Code**: Keep `trust_remote_code=False` unless you have audited every line of the model repository's custom Python files and pinned an immutable commit SHA.
4. **Isolate Model Loaders**: Run model serving inside non-root, egress-restricted containers with read-only weight mounts.
