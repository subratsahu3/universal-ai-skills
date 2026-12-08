# Universal AI Agent Instructions

These rules and skills are model-agnostic and work across Gemini, Claude, GPT/Codex, Cursor, OpenCode, and local LLMs.

## Universal Skills (`.agents/skills/`)

Load and follow the matching skill before acting:

| Skill | When To Use | Path |
| :--- | :--- | :--- |
| `grounding-verify` | Before editing files, citing symbols/paths, using APIs, or reporting results | `.agents/skills/grounding-verify/SKILL.md` |
| `repo-navigator` | Before planning or editing an unfamiliar repository | `.agents/skills/repo-navigator/SKILL.md` |
| `surgical-debug` | Whenever diagnosing errors, failing tests, crashes, or regressions | `.agents/skills/surgical-debug/SKILL.md` |
| `clean-code-guard` | When writing, refactoring, or reviewing code | `.agents/skills/clean-code-guard/SKILL.md` |
| `test-author` | When writing unit, integration, or regression tests | `.agents/skills/test-author/SKILL.md` |
| `api-contract-sync` | When changing endpoints, schemas, CLI flags, env vars, or shared types | `.agents/skills/api-contract-sync/SKILL.md` |
| `security-audit` | Before shipping changes touching auth, user input, SQL, shell, files, or URLs | `.agents/skills/security-audit/SKILL.md` |
| `safe-git-workflow` | Whenever staging, committing, branching, or reverting in git | `.agents/skills/safe-git-workflow/SKILL.md` |
| `done-gate` | Before claiming any coding, debugging, or config task is finished | `.agents/skills/done-gate/SKILL.md` |
| `model-handoff` | When resuming work, switching AI models, pausing, or ending a milestone | `.agents/skills/model-handoff/SKILL.md` |

## Baseline Rules

1. **Ground Everything**: Only cite file paths, symbols, commands, and outputs directly observed in the current session.
2. **Verify After Final Edit**: Run real checks (syntax, typecheck, tests, smoke run) after the last edit before reporting completion.
3. **Minimalism**: Keep diffs surgical and preserve unrelated behavior, comments, and formatting.
