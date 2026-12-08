---
name: cross-platform-shell
description: "Prevent OS and shell command failures across Windows PowerShell 5.1, PowerShell 7, and POSIX bash/zsh. Use whenever writing shell scripts, running terminal commands, or handling file paths and text encoding across operating systems."
---

# Cross-Platform Shell & OS Guard

Stop assuming bash syntax in Windows PowerShell or backslash paths on Linux.

## Checklist Before Running Or Writing Commands

1. **Detect The Actual Shell First**:
   - **Windows PowerShell 5.1**: Do NOT use `&&` or `||` command chaining (use `;` and check `$LASTEXITCODE` / `$?`). Do NOT assume GNU flags (`head -n`, `tail -n`, `rm -rf`, `grep -rn`). Use `Get-Content -TotalCount`, `Remove-Item -Recurse -Force`, `Select-String`.
   - **POSIX bash/sh**: Quote all `"$variables"`, use `set -euo pipefail`, and avoid Windows-only paths.
2. **Pass Multi-Line Data Safely**: When passing code/JSON to `python`, `node`, or CLIs from PowerShell, pipe a single-quoted here-string (`@' ... '@ | python -`) instead of fighting nested quote escaping.
3. **Use Path Libraries In Code**: Always use `pathlib.Path` / `os.path.join` / Node `path.join` instead of hardcoding `/` or `\` separators.
4. **Enforce UTF-8 Explicitly**: Specify `encoding="utf-8"` when reading/writing text files in Python (Windows defaults to `cp1252`!).
