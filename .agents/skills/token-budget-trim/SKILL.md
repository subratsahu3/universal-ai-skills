---
name: token-budget-trim
description: "Prevent context-window bloat and model degradation by filtering noisy command output, reading targeted line ranges, and avoiding redundant file reads. Use whenever inspecting large files, logs, build outputs, or working with tight context limits."
---

# Token-Budget & Context Hygiene

Smaller and frontier models alike degrade when flooded with irrelevant text. Keep context lean and high-signal.

## Rules

1. **Slice File Reads**: Never dump entire files over ~200 lines; locate target symbols with search first and read only the needed line window.
2. **Filter Command Output At The Source**:
   - Use quiet/summary flags (`--quiet`, `--oneline`, `-q`, `--tb=short`) and pipe or tail noisy logs (`Select-Object -First 40` / `-Last 40`).
   - Exclude generated/vendor folders (`node_modules`, `.git`, `dist`, `.venv`, `target`, `__pycache__`) from every tree or grep.
3. **Never Re-Read Unchanged Files**: Trust what you already read in the current session unless the file was modified since.
4. **Summarize Before Continuing**: After a long diagnostic run, extract only the 3–5 relevant facts (file, line, root error) into your working reasoning and ignore boilerplate stack frames.
