# Universal AI Agent Instructions

These rules and 40 skills are model-agnostic and work across Gemini, Claude, GPT/Codex, Cursor, OpenCode, and local LLMs.

## Universal Skills (`.agents/skills/`)

Load the matching `SKILL.md` on demand:

### Memory, Context & Anti-Hallucination
- `grounding-verify`: Verify files, symbols, APIs, and outputs before claiming
- `context-anchor`: Re-anchor goals and hard constraints after long outputs
- `scratchpad-checkpoint`: Persist `.agents/SCRATCHPAD.md` working memory on complex tasks
- `decision-log`: Record architectural choices and rejected options in `.agents/DECISIONS.md`
- `token-budget-trim`: Slice reads and filter noisy logs to protect context quality
- `loop-breaker`: Stop after 2 failed edits, reset assumptions, re-check truth
- `model-handoff`: Write/resume `.agents/HANDOFF.md` across models and sessions

### Planning & Edge Cases
- `repo-navigator`: Map unfamiliar codebases cheaply before editing
- `ambiguity-resolver`: Clarify risky unknowns or state explicit safe defaults
- `spec-before-code`: Lock inputs, invariants, and acceptance tests before multi-file edits
- `impact-blast-radius`: Find all callers, configs, and tests before changing shared code
- `edge-case-matrix`: Check null/empty, bounds, Unicode, timezones, and partial failures
- `backwards-compat-guard`: Avoid breaking existing callers, CLI flags, or stored data

### Shell, Config & Dependencies
- `cross-platform-shell`: Respect Windows PowerShell 5.1 vs POSIX bash and UTF-8 rules
- `dry-run-first`: Preview bulk/destructive changes before executing
- `error-message-decoder`: Trace wrapped/cascading errors to the earliest root cause
- `dependency-hygiene`: Verify existing manifests and real packages before adding deps
- `env-config-parity`: Keep `.env.example`, startup validation, and defaults secret-free

### Data, Async & Reliability
- `concurrency-race-guard`: Catch unawaited async calls, races, stale closures, deadlocks
- `retry-idempotency`: Add timeouts, bounded retries, and idempotent side effects
- `schema-migration-safe`: Use additive expand-and-contract migrations with rollback
- `resource-leak-guard`: Close files, connections, timers, and subprocesses reliably
- `encoding-serialization`: Prevent UTF-8/BOM, CSV, JSON, binary, and float-money bugs

### Code Quality, Refactoring & Docs
- `clean-code-guard`: Keep diffs minimal; avoid duplication, silent catches, and AI slop
- `refactor-invariants`: Lock baseline tests and refactor in small reversible steps
- `performance-bottleneck-hunt`: Measure hotspots before fixing O(n^2), N+1, or memory bloat
- `observability-logging`: Add structured, secret-free contextual logs
- `cli-ux-polish`: Provide clear `--help`, exit codes, stdout/stderr split, `--json`/`--dry-run`
- `docs-sync`: Keep README, examples, and docstrings matched to real code

### Debugging, Security, Testing & Verification
- `surgical-debug`: Reproduce, trace root cause, minimal fix, regression test
- `test-author`: Write deterministic tests for real behavior and edge cases
- `flaky-test-triage`: Fix shared state, timing, and ordering causes of flaky tests
- `api-contract-sync`: Align backend/frontend/DB/CLI contracts atomically
- `security-audit`: Check secrets, injection, path traversal, authz, SSRF, and deps
- `safe-git-workflow`: Prevent destructive git commands and leaked secrets
- `adversarial-self-review`: Actively try to break your own diff before finishing
- `diff-hygiene-check`: Audit `git diff` and `git status` for leftovers before finishing
- `done-gate`: Run final checks after last edit and report observed evidence
- `subagent-orchestrator`: Delegate non-overlapping work and verify returned results
- `incident-rollback-plan`: Capture baseline and exact rollback steps before risky changes
