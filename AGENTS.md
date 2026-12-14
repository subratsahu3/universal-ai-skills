# Universal AI Agent Instructions

These rules and 64 skills are model-agnostic and work across Gemini, Claude, GPT/Codex, Cursor, OpenCode, and local LLMs.

## Universal Skills (`.agents/skills/`)

Load the matching `SKILL.md` on demand:

### Memory, Context & Anti-Hallucination (7)
- `grounding-verify`: Verify files, symbols, APIs, and outputs before claiming
- `context-anchor`: Re-anchor goals and hard constraints after long outputs
- `scratchpad-checkpoint`: Persist `.agents/SCRATCHPAD.md` working memory on complex tasks
- `decision-log`: Record architectural choices and rejected options in `.agents/DECISIONS.md`
- `token-budget-trim`: Slice reads and filter noisy logs to protect context quality
- `loop-breaker`: Stop after 2 failed edits, reset assumptions, re-check truth
- `model-handoff`: Write/resume `.agents/HANDOFF.md` across models and sessions

### Planning & Edge Cases (6)
- `repo-navigator`: Map unfamiliar codebases cheaply before editing
- `ambiguity-resolver`: Clarify risky unknowns or state explicit safe defaults
- `spec-before-code`: Lock inputs, invariants, and acceptance tests before multi-file edits
- `impact-blast-radius`: Find all callers, configs, and tests before changing shared code
- `edge-case-matrix`: Check null/empty, bounds, Unicode, timezones, and partial failures
- `backwards-compat-guard`: Avoid breaking existing callers, CLI flags, or stored data

### Shell, Config & Dependencies (5)
- `cross-platform-shell`: Respect Windows PowerShell 5.1 vs POSIX bash and UTF-8 rules
- `dry-run-first`: Preview bulk/destructive changes before executing
- `error-message-decoder`: Trace wrapped/cascading errors to the earliest root cause
- `dependency-hygiene`: Verify existing manifests and real packages before adding deps
- `env-config-parity`: Keep `.env.example`, startup validation, and defaults secret-free

### Data, Async & Reliability (5)
- `concurrency-race-guard`: Catch unawaited async calls, races, stale closures, deadlocks
- `retry-idempotency`: Add timeouts, bounded retries, and idempotent side effects
- `schema-migration-safe`: Use additive expand-and-contract migrations with rollback
- `resource-leak-guard`: Close files, connections, timers, and subprocesses reliably
- `encoding-serialization`: Prevent UTF-8/BOM, CSV, JSON, binary, and float-money bugs

### Code Quality, Refactoring & Docs (6)
- `clean-code-guard`: Keep diffs minimal; avoid duplication, silent catches, and AI slop
- `refactor-invariants`: Lock baseline tests and refactor in small reversible steps
- `performance-bottleneck-hunt`: Measure hotspots before fixing O(n^2), N+1, or memory bloat
- `observability-logging`: Add structured, secret-free contextual logs
- `cli-ux-polish`: Provide clear `--help`, exit codes, stdout/stderr split, `--json`/`--dry-run`
- `docs-sync`: Keep README, examples, and docstrings matched to real code

### Debugging, Security, Testing & Verification (11)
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

### AI Engineering, Agents, RAG, Evals & Inference (24)
- `prompt-contract-design`: Versioned prompts with injection delimiters and abstention rules
- `structured-output-guard`: Schema-validated JSON outputs with bounded repair retries
- `model-routing-fallback`: Capability-tiered routing, adapters, and circuit breakers
- `context-window-packing`: Token-budgeted packing without mid-JSON/tool-call truncation
- `tool-calling-schema`: Single-purpose tool schemas with actionable self-correcting errors
- `agent-loop-safety`: Step/token/cost caps, cycle detection, and terminal states
- `agent-memory-tiers`: Working, episodic, semantic, and procedural memory with TTL
- `human-in-the-loop-gates`: Risk-tiered pauses and diff previews before side effects
- `deterministic-replay-trace`: Full prompt/tool/token/latency tracing for replay
- `rag-chunking-strategy`: Structure/AST-aware chunking with stable IDs and headers
- `hybrid-retrieval-rerank`: Metadata pre-filter + dense + BM25 + RRF + reranking
- `embedding-index-hygiene`: Pin embedding model/dimensions, dedupe hashes, sync deletes
- `citation-grounding-rag`: Chunk-level `[C#]` citations, abstention, and claim checks
- `query-rewrite-routing`: Coreference resolution, filter extraction, and intent routing
- `llm-eval-harness`: Golden datasets, deterministic graders, and calibrated judges
- `eval-contamination-guard`: Prevent train/eval leakage and benchmark overfitting
- `ai-hallucination-redteam`: Stress-test unanswerable, false-premise, and conflict traps
- `prompt-injection-defense`: Privilege separation, data isolation, and tool allowlists
- `pii-secret-redaction-ai`: Scrub PII/keys before external LLM APIs and trace logs
- `synthetic-dataset-curation`: Execution-filtered, deduplicated, human-audited datasets
- `fine-tuning-preflight`: Inspect decoded tokens, `-100` label masking, and 10-step overfit
- `inference-latency-cost`: Prefix caching, response caching, token caps, parallel calls
- `streaming-ux-resilience`: SSE/WS abort propagation, partial chunk buffering, recovery
- `multimodal-pipeline-guard`: Pre-validate MIME/size/pages, resize, and OCR fallbacks
