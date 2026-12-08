---
name: clean-code-guard
description: "Prevent common LLM coding pitfalls such as over-engineering, duplicated logic, silent error swallowing, dead code, and unrequested refactors. Use when writing new features, refactoring existing code, or reviewing AI-generated changes."
---

# Clean Code & AI-Slop Guard

Keep changes surgical, idiomatic, and review-ready across any model.

## Guardrails

1. **Minimal Diff Discipline**:
   - Change only what the task requires. Match the repo's existing formatting, naming, and error conventions. Do not rewrite unrelated modules or delete existing comments/docstrings unless asked.
   - Do not invent speculative abstractions, extra config flags, or fallback paths for hypothetical future cases.
2. **No Duplicate Logic**:
   - Reuse existing repository helpers, utilities, types, and error patterns before adding new ones.
   - If two blocks share non-trivial logic, extract one parameterized helper rather than copy-pasting.
3. **Clear Structure**:
   - Keep functions small and single-purpose with shallow nesting; prefer early returns over deep `if/else` pyramids.
   - Handle uniform variants via lookup tables/mappings instead of long `if/elif` or `switch` chains.
4. **Fail Loudly, Never Silently**:
   - Never use empty `catch {}` / `except: pass` blocks. Propagate errors or handle them with actionable context.
   - Validate untrusted external inputs at boundaries (CLI args, API payloads, file paths, env vars).
5. **Hygiene & Security Sweep**:
   - Zero hardcoded API keys, tokens, passwords, or private paths.
   - Remove unused imports, dead variables, commented-out trials, `TODO` placeholders, and temporary debug logs before finishing.
