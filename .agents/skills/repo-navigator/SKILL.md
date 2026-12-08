---
name: repo-navigator
description: "Explore and map unfamiliar codebases with minimal token and context waste. Use before planning or editing an unfamiliar repository, or when working with tight context limits or local models."
---

# Token-Smart Repo Navigator

Understand any repository quickly without dumping huge files or blowing the context window.

## Exploration Order

1. **Top-Level Shape First** (1–2 commands):
   - List root files and 2 levels of directories while excluding noise (`node_modules`, `.git`, `.venv`, `dist`, `build`, `target`, `__pycache__`).
   - Windows PowerShell example: `Get-ChildItem -Depth 2 -Name -Exclude node_modules,.git,.venv,dist,build,target,__pycache__`
   - Check for `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `README.md`, and the project manifest (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`).
2. **Locate Before Reading**:
   - Search for symbols, routes, CLI commands, or error strings (`rg -n`, `git grep -n`, or PowerShell `Get-ChildItem -Recurse -File | Select-String -Pattern "..."`) before opening source files.
   - Read only the relevant line slice (~80–150 lines around a function or module) unless the file is small (< 200 lines). Never re-read unchanged sections.
3. **Build A 10-Line Architecture Map**:
   Before proposing or making edits, summarize:
   - **Entrypoints**: main/CLI/server/app root
   - **Core Modules**: where business logic, state, and I/O live
   - **Data / Control Flow**: how input moves to output
   - **Toolchain**: exact install, build, lint, and test commands from the manifest
4. **Stop Exploring Once Ready**: As soon as you have located the exact files, callers, and tests affected by the task, transition directly to planning or editing.
