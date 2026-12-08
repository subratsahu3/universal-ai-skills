---
name: cli-ux-polish
description: "Design intuitive, script-friendly CLI tools with clear --help, proper exit codes, stdout/stderr separation, --json/--dry-run flags, and actionable error messages. Use when building or updating command-line tools and developer scripts."
---

# CLI & Script UX Polish

Make command-line tools pleasant for both humans and automated agents/scripts.

## Checklist

1. **Clear Help & Usage**: Support `-h` / `--help` with concise descriptions, defaults, and 1–2 copy-pasteable examples.
2. **Clean Streams & Exit Codes**:
   - Write primary output/data to `stdout` and diagnostics/errors/progress to `stderr`.
   - Return `0` on success, non-zero (`1` or `2` for bad usage) on failure—never exit `0` when an operation fails.
3. **Automation-Friendly Flags**:
   - Offer `--json` (machine-readable output) and `--dry-run` (for mutating commands) where useful.
   - Support non-interactive flags so CI/scripts never hang waiting on `input()`.
4. **Actionable Errors**: Tell the user *what* failed and *how* to fix it (missing flag, unreadable path, invalid format).
