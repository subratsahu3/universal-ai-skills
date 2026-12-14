---
name: structured-output-guard
description: "Enforce strict schema-validated JSON or tool outputs from LLMs with bounded repair retries and safe fallbacks. Use whenever downstream code parses model outputs into typed objects, database records, or UI state."
---

# Structured Output Guard

Never trust raw LLM text to match your schema by hope alone.

## Pipeline Rules

1. **Prefer Native Schema / Structured Mode**: Use the provider's native JSON Schema / structured output mode when available rather than "please reply only in JSON" alone.
2. **Keep Schemas Flat & Unambiguous**: Use strict `enum` values, `additionalProperties: false`, explicit nullable types, and short field descriptions; avoid deeply nested recursive schemas that weaker models break.
3. **Validate At Runtime**: Always parse and validate with a real schema validator (Zod, Pydantic, JSON Schema) *before* passing data to business logic or DB writes.
4. **Bounded Repair Loop (Max 1–2 Retries)**: If validation fails, feed back the exact validation error + malformed payload for at most 1–2 repair attempts, then fail cleanly or fall back.
5. **Sanitize Extracted Strings**: Never treat schema-valid strings as SQL/shell/HTML safe—still validate business rules and escape at sinks.
