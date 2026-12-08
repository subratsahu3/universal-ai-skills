---
name: grounding-verify
description: "Enforce strict factual grounding before reading, editing, or answering about code, files, APIs, or tool output. Use whenever an AI model is about to modify code, cite symbols or paths, use external libraries, or report execution results."
---

# Universal Grounding & Anti-Hallucination

Prevent fabricated file paths, guessed symbol names, invented API flags, and unverified claims across any AI model.

## Core Rules

1. **Read Before Edit**: Never modify, refactor, or describe the internals of a file you have not read in the current session. Search matches and filenames are pointers, not proof of behavior.
2. **Verify Symbols & Paths On Disk**: Before importing, calling, or referencing any file path, function, class, config key, or CLI flag, confirm its exact spelling and existence in the workspace or installed package.
3. **Verify External APIs**: Do not rely on memory for fast-changing library versions, SDK methods, or CLI flags. Check local `package.json` / `pyproject.toml` / `Cargo.toml`, type definitions, `--help`, or official docs first.
4. **Separate Fact From Inference**:
   - State file paths, symbols, line numbers, exit codes, and outputs only as directly observed.
   - Label any hypothesis or unexecuted path explicitly as `[inferred]` or `[unverified]`.
   - Never extrapolate partial test runs or skipped checks as full passes.
5. **Fail Honest**: If a file is missing, a command fails, or requirements are ambiguous, stop and report the exact gap or ask the user instead of guessing or silently working around it.

## Quick Pre-Response Checklist

- [ ] Every cited file path and symbol was directly observed in files read/written or tool output.
- [ ] Every command result or test pass was actually executed **after** the final edit.
- [ ] Unchecked areas and assumptions are explicitly disclosed.
