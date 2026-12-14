---
name: pii-secret-redaction-ai
description: "Redact or tokenize PII, API keys, credentials, and regulated fields before sending prompts to external LLM APIs or saving AI logs and training datasets. Use when logging prompts, calling cloud models, or building data pipelines."
---

# PII & Secret Redaction for AI

Prompts, traces, and fine-tuning files easily become shadow leaks of customer PII and API keys.

## Rules

1. **Scrub Before Leaving The Boundary**: Redact API keys, bearer tokens, passwords, private keys, SSNs, payment numbers, and unnecessary emails/phones *before* calling third-party LLM APIs or writing logs.
2. **Use Reversible Tokens Only When Needed**: Replace sensitive values with deterministic placeholders (`<EMAIL_1>`, `<USER_TOKEN_1>`) in memory and re-hydrate only in trusted local output if required.
3. **Audit Dataset & Eval Exports**: Scan all JSONL training/eval exports for secrets and PII before committing to git or uploading to training jobs.
4. **Respect Retention & Opt-Out**: Never store raw production user prompts in shared debugging artifacts or public benchmarks without explicit scrubbing and consent.
