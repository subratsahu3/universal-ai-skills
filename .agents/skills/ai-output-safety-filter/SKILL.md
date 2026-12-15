---
name: ai-output-safety-filter
description: "Add deterministic post-generation output checks for leaked secrets, PII, unsafe URLs, and policy violations before returning LLM responses to users. Use when deploying customer-facing AI apps."
---

# AI Output Safety & Leak Filter

Treat LLM output as untrusted until deterministic post-checks verify it is safe to display or execute.

## Output Guardrails

1. **Secret & PII Leak Scan**: Scan generated responses for API key patterns, connection strings, internal hostnames, and cross-tenant PII before sending to clients.
2. **Sink-Appropriate Encoding**: Escape Markdown/HTML and validate generated links against approved protocols (`https://`) to prevent client-side script/phishing injection.
3. **Structured Policy Checks**: Apply deterministic allowlists/validators on generated SQL, filters, or actions (e.g., read-only AST validation before running AI-generated SQL).
4. **Safe Fallback**: If an output filter triggers, log the event safely and return a clean, non-leaky fallback message.
