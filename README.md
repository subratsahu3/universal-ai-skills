# Universal AI Skills

Model-agnostic agent skills and baseline rules designed to make **any AI coding model** (Gemini, Claude, GPT/Codex, Cursor, OpenCode, or local LLMs) more reliable, grounded, and disciplined.

## Included Skills (10)

| Skill | What It Solves | Path |
| :--- | :--- | :--- |
| **`grounding-verify`** | Prevents hallucinated file paths, invented symbol names, guessed API flags, and fabricated outputs | [SKILL.md](.agents/skills/grounding-verify/SKILL.md) |
| **`repo-navigator`** | Helps models (especially smaller-context or local models) map unfamiliar codebases cheaply via manifest-first and search-before-read workflows | [SKILL.md](.agents/skills/repo-navigator/SKILL.md) |
| **`surgical-debug`** | Replaces shotgun edits with reproduce → trace backward → 2-strike rule → root-cause fix → regression test | [SKILL.md](.agents/skills/surgical-debug/SKILL.md) |
| **`clean-code-guard`** | Prevents AI slop: over-engineering, duplicated logic, silent `catch`/`except` swallowing, dead code, and leaked secrets | [SKILL.md](.agents/skills/clean-code-guard/SKILL.md) |
| **`test-author`** | Teaches models to write deterministic, behavior-focused tests covering boundaries and failure paths instead of tautological mocks | [SKILL.md](.agents/skills/test-author/SKILL.md) |
| **`api-contract-sync`** | Prevents frontend/backend/CLI/schema drift by keeping producers, consumers, env vars, and types aligned | [SKILL.md](.agents/skills/api-contract-sync/SKILL.md) |
| **`security-audit`** | Pre-ship security audit covering secrets, SQL/command/XSS injection, path traversal, authz, SSRF, and dependency audits | [SKILL.md](.agents/skills/security-audit/SKILL.md) |
| **`safe-git-workflow`** | Prevents destructive git commands, leaked `.env`/secrets in commits, and mixed/messy history | [SKILL.md](.agents/skills/safe-git-workflow/SKILL.md) |
| **`done-gate`** | Enforces running real syntax, typecheck, test, lint, and smoke checks **after** the final edit with an observed evidence table | [SKILL.md](.agents/skills/done-gate/SKILL.md) |
| **`model-handoff`** | Enables clean session handoffs via `.agents/HANDOFF.md` so work moves across different AI models without losing state or repeating dead ends | [SKILL.md](.agents/skills/model-handoff/SKILL.md) |

## Quick Install

### Option 1: Install into any project (recommended)

**Windows (PowerShell):**
```powershell
git clone https://github.com/subratsahu3/universal-ai-skills.git
.\universal-ai-skills\scripts\install.ps1 -Target "C:\path\to\your-project"
```

**macOS / Linux:**
```bash
git clone https://github.com/subratsahu3/universal-ai-skills.git
./universal-ai-skills/scripts/install.sh /path/to/your-project
```

### Option 2: Register globally in Antigravity

Clone this repository, then run:

```powershell
.\scripts\install.ps1 -GlobalAntigravity
```

This adds the cloned `.agents/skills` directory to `~/.gemini/config/skills.json` so every workspace can use the skills automatically.

### Option 3: Use with Claude Code, Codex, Cursor, OpenCode, or Local LLMs

- **Codex / OpenCode / Cursor / Antigravity**: Uses `.agents/skills/*/SKILL.md` and `AGENTS.md` automatically.
- **Claude Code**: Copy `CLAUDE.md` + `AGENTS.md` + `.agents/skills/` (or pass `-IncludeClaude` to the install scripts to mirror into `.claude/skills/`).
- **Local LLMs / Custom Agents**: Include `AGENTS.md` in your system prompt and load the relevant `SKILL.md` file on demand.

## Validate Locally

Zero external Python dependencies required (Python 3.10+):

```bash
python scripts/validate_skills.py
```

## License

[MIT](LICENSE)
