---
name: tool-calling-schema
description: "Design LLM tool and function definitions so models choose the right tool and valid arguments reliably. Use when building AI agent tools, MCP servers, or function-calling APIs."
---

# Tool-Calling Schema Design

Most agent failures happen because tool schemas are ambiguous, overloaded, or return unhelpful errors.

## Design Rules

1. **One Clear Job Per Tool**: Split multi-mode mega-tools into focused tools with unmistakable names (`search_orders` vs `query_everything`).
2. **High-Signal Parameter Specs**:
   - Use strict types, `enum`s, defaults, and concrete format examples in parameter descriptions (e.g., `"ISO-8601 date, e.g. 2026-12-01"`).
   - Keep required parameter count minimal; hide internal auth/tenant IDs in server context so the model never guesses or spoofs them.
3. **Actionable Tool Errors**: Return structured, self-correcting error messages (`{"error": "invalid_date", "expected": "YYYY-MM-DD"}`) instead of raw stack traces so the model can recover on the next step.
4. **Bound Output Size**: Truncate or paginate large tool responses with explicit `total` / `next_cursor` fields so a single tool call doesn't blow the context window.
5. **Mark Read vs Write Risk**: Enforce confirmation or policy checks on mutating/destructive tools at the server layer, never only in prompt text.
