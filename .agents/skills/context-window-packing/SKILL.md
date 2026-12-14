---
name: context-window-packing
description: "Assemble system instructions, retrieved context, tool definitions, and chat history inside strict token budgets while preventing lost-in-the-middle degradation. Use when building chat memory, RAG prompts, or long-context agents."
---

# Context Window Packing

Stuffing a 128k context window blindly hurts accuracy, latency, and cost. Pack context deliberately.

## Packing Order & Rules

1. **Reserve Fixed Budgets First**: Measure and reserve exact token budgets for system prompt + tool schemas + expected max output *before* filling dynamic context.
2. **Prioritize Signal Over Recency Alone**:
   - Pin critical system rules and active task state at the very top (and repeat key constraints near the end if context is huge to avoid lost-in-the-middle drops).
   - Trim or summarize older turns once history exceeds its budget instead of dropping the system goal or current user request.
3. **Truncate Deterministically**: Never slice mid-JSON or mid-tool-call pair (an orphaned `tool_call` without its `tool_result` crashes most LLM APIs!). Drop or summarize complete turn groups.
4. **Deduplicate Retrieved Context**: Remove overlapping chunks and boilerplate headers before counting against the context budget.
