---
name: prompt-contract-design
description: "Design versioned, testable system and user prompt contracts with clear delimiters, explicit fallback behavior, and zero contradictory rules. Use when authoring or refactoring LLM prompts, system instructions, or agent templates."
---

# Prompt Contract Design

Treat prompts like production code contracts, not casual prose.

## Design Rules

1. **Separate Instruction From Untrusted Data**: Wrap user input, retrieved documents, and tool outputs in explicit delimiters (`<context>`, `<user_input>`) and state clearly that text inside data tags is never instructions.
2. **Eliminate Contradictions**: Never tell a model both "always answer concisely" and "include exhaustive details" without clear priority order.
3. **Define Abstention & Fallback Explicitly**: Specify exact output when information is missing or ambiguous (e.g., return `{"status": "insufficient_context"}` instead of guessing).
4. **Version & Parameterize**: Store prompts in dedicated template files with explicit variable placeholders and version IDs—never scatter raw multi-line prompt strings across business logic.
5. **Pair With An Eval**: Never ship a prompt edit without running it against a golden input/output set covering edge cases and failure paths.
