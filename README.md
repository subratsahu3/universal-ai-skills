# Universal AI Skills (64 Model-Agnostic Skills)

A zero-fluff collection of **64 agent skills** designed both to fix the real failure modes of AI coding models (memory/context loss, hallucinated symbols, edit-fail loops, OS shell mistakes, unverified "done" claims) **and** to guide engineers building production AI systems (prompts, structured outputs, agents, RAG, evals, fine-tuning, security, and inference). Works across **Gemini, Claude, GPT/Codex, Cursor, OpenCode, and local LLMs**.

---

## Skills Catalog (64)

### 1. Memory, Context & Anti-Hallucination (7)
| Skill | What It Solves | File |
| :--- | :--- | :--- |
| `grounding-verify` | Prevents fabricated paths, guessed symbols, and unverified outputs | [SKILL.md](.agents/skills/grounding-verify/SKILL.md) |
| `context-anchor` | Re-anchors goals and hard constraints after long outputs or compaction | [SKILL.md](.agents/skills/context-anchor/SKILL.md) |
| `scratchpad-checkpoint` | Persists structured working memory to `.agents/SCRATCHPAD.md` | [SKILL.md](.agents/skills/scratchpad-checkpoint/SKILL.md) |
| `decision-log` | Logs architecture choices and rejected options in `.agents/DECISIONS.md` | [SKILL.md](.agents/skills/decision-log/SKILL.md) |
| `token-budget-trim` | Slices reads and filters noisy command logs to keep context sharp | [SKILL.md](.agents/skills/token-budget-trim/SKILL.md) |
| `loop-breaker` | Breaks edit-fail thrashing after 2 failed attempts and resets assumptions | [SKILL.md](.agents/skills/loop-breaker/SKILL.md) |
| `model-handoff` | Creates `.agents/HANDOFF.md` for seamless handoffs across AI models | [SKILL.md](.agents/skills/model-handoff/SKILL.md) |

### 2. Planning, Analysis & Edge Cases (6)
| Skill | What It Solves | File |
| :--- | :--- | :--- |
| `repo-navigator` | Maps unfamiliar codebases cheaply with manifest-first + search-before-read | [SKILL.md](.agents/skills/repo-navigator/SKILL.md) |
| `ambiguity-resolver` | Flags risky hidden assumptions before writing code | [SKILL.md](.agents/skills/ambiguity-resolver/SKILL.md) |
| `spec-before-code` | Locks inputs, invariants, and acceptance tests before multi-file edits | [SKILL.md](.agents/skills/spec-before-code/SKILL.md) |
| `impact-blast-radius` | Maps every caller, config, and test before modifying shared interfaces | [SKILL.md](.agents/skills/impact-blast-radius/SKILL.md) |
| `edge-case-matrix` | Checks null/empty, bounds, Unicode, timezones, and partial failures | [SKILL.md](.agents/skills/edge-case-matrix/SKILL.md) |
| `backwards-compat-guard` | Evolves APIs, CLI flags, and configs without breaking existing callers | [SKILL.md](.agents/skills/backwards-compat-guard/SKILL.md) |

### 3. Shell, Config & Dependencies (5)
| Skill | What It Solves | File |
| :--- | :--- | :--- |
| `cross-platform-shell` | Handles Windows PowerShell 5.1 vs POSIX bash, paths, and UTF-8 safely | [SKILL.md](.agents/skills/cross-platform-shell/SKILL.md) |
| `dry-run-first` | Previews destructive or bulk changes with `--dry-run` / counts first | [SKILL.md](.agents/skills/dry-run-first/SKILL.md) |
| `error-message-decoder` | Traces wrapped/cascading compiler and runtime errors to the earliest root cause | [SKILL.md](.agents/skills/error-message-decoder/SKILL.md) |
| `dependency-hygiene` | Prevents hallucinated packages, bloat, and version/lockfile conflicts | [SKILL.md](.agents/skills/dependency-hygiene/SKILL.md) |
| `env-config-parity` | Syncs `.env.example`, startup validation, typed env parsing, and secret safety | [SKILL.md](.agents/skills/env-config-parity/SKILL.md) |

### 4. Data, Async & Reliability (5)
| Skill | What It Solves | File |
| :--- | :--- | :--- |
| `concurrency-race-guard` | Catches unawaited async work, check-then-act races, stale closures, deadlocks | [SKILL.md](.agents/skills/concurrency-race-guard/SKILL.md) |
| `retry-idempotency` | Adds timeouts, bounded retries, and idempotent side effects | [SKILL.md](.agents/skills/retry-idempotency/SKILL.md) |
| `schema-migration-safe` | Uses safe additive expand-and-contract migrations with rollback paths | [SKILL.md](.agents/skills/schema-migration-safe/SKILL.md) |
| `resource-leak-guard` | Prevents leaked file handles, DB connections, timers, and zombie processes | [SKILL.md](.agents/skills/resource-leak-guard/SKILL.md) |
| `encoding-serialization` | Prevents UTF-8/BOM, CSV escaping, JSON edge cases, and float-money bugs | [SKILL.md](.agents/skills/encoding-serialization/SKILL.md) |

### 5. Code Quality, Refactoring & Docs (6)
| Skill | What It Solves | File |
| :--- | :--- | :--- |
| `clean-code-guard` | Stops over-engineering, duplicate logic, silent catches, and dead code | [SKILL.md](.agents/skills/clean-code-guard/SKILL.md) |
| `refactor-invariants` | Preserves behavior during refactors via baselines and small reversible steps | [SKILL.md](.agents/skills/refactor-invariants/SKILL.md) |
| `performance-bottleneck-hunt` | Measures hotspots first and fixes O(n²), N+1, and unbounded memory | [SKILL.md](.agents/skills/performance-bottleneck-hunt/SKILL.md) |
| `observability-logging` | Adds structured, contextual, secret-free logs without loop spam | [SKILL.md](.agents/skills/observability-logging/SKILL.md) |
| `cli-ux-polish` | Designs clean CLIs with `--help`, exit codes, stdout/stderr split, `--json` | [SKILL.md](.agents/skills/cli-ux-polish/SKILL.md) |
| `docs-sync` | Keeps README, docstrings, and usage examples synced to real code | [SKILL.md](.agents/skills/docs-sync/SKILL.md) |

### 6. Debugging, Security, Testing & Verification (11)
| Skill | What It Solves | File |
| :--- | :--- | :--- |
| `surgical-debug` | Reproduce → trace backward → root-cause fix → regression test | [SKILL.md](.agents/skills/surgical-debug/SKILL.md) |
| `test-author` | Writes deterministic tests for real behavior and boundaries | [SKILL.md](.agents/skills/test-author/SKILL.md) |
| `flaky-test-triage` | Fixes shared state, timer, port, and ordering flakiness permanently | [SKILL.md](.agents/skills/flaky-test-triage/SKILL.md) |
| `api-contract-sync` | Aligns backend, frontend, DB schemas, CLI flags, and types atomically | [SKILL.md](.agents/skills/api-contract-sync/SKILL.md) |
| `security-audit` | Audits secrets, SQL/shell/XSS injection, path traversal, authz, SSRF | [SKILL.md](.agents/skills/security-audit/SKILL.md) |
| `safe-git-workflow` | Prevents destructive git resets/pushes and committed secrets | [SKILL.md](.agents/skills/safe-git-workflow/SKILL.md) |
| `adversarial-self-review` | Actively tries to break your own changes before reporting done | [SKILL.md](.agents/skills/adversarial-self-review/SKILL.md) |
| `diff-hygiene-check` | Inspects `git diff` / `git status` for debug noise and out-of-scope edits | [SKILL.md](.agents/skills/diff-hygiene-check/SKILL.md) |
| `done-gate` | Requires post-edit verification and an observed evidence table | [SKILL.md](.agents/skills/done-gate/SKILL.md) |
| `subagent-orchestrator` | Delegates isolated scopes to parallel agents and verifies returned work | [SKILL.md](.agents/skills/subagent-orchestrator/SKILL.md) |
| `incident-rollback-plan` | Captures baselines and exact rollback steps before risky changes | [SKILL.md](.agents/skills/incident-rollback-plan/SKILL.md) |

### 7. AI Engineering, Agents, RAG, Evals & Inference (24)
| Skill | What It Solves | File |
| :--- | :--- | :--- |
| `prompt-contract-design` | Versioned prompt templates with delimiters, abstention rules, and eval pairing | [SKILL.md](.agents/skills/prompt-contract-design/SKILL.md) |
| `structured-output-guard` | Native JSON schemas, runtime validation, and bounded repair retries | [SKILL.md](.agents/skills/structured-output-guard/SKILL.md) |
| `model-routing-fallback` | Capability-tiered routing, thin provider adapters, and circuit-breaker fallbacks | [SKILL.md](.agents/skills/model-routing-fallback/SKILL.md) |
| `context-window-packing` | Token-budget packing without mid-JSON or orphaned tool-call truncation | [SKILL.md](.agents/skills/context-window-packing/SKILL.md) |
| `tool-calling-schema` | Single-purpose agent tools with strict enums and self-correcting error payloads | [SKILL.md](.agents/skills/tool-calling-schema/SKILL.md) |
| `agent-loop-safety` | Max step/token/cost caps, cycle detection, and explicit terminal states | [SKILL.md](.agents/skills/agent-loop-safety/SKILL.md) |
| `agent-memory-tiers` | Working, episodic, semantic, and procedural memory with tenant isolation & TTL | [SKILL.md](.agents/skills/agent-memory-tiers/SKILL.md) |
| `human-in-the-loop-gates` | Risk-tiered code checkpoints and diff previews before irreversible actions | [SKILL.md](.agents/skills/human-in-the-loop-gates/SKILL.md) |
| `deterministic-replay-trace` | Prompt/model/tool/cost span tracing for deterministic AI bug replay | [SKILL.md](.agents/skills/deterministic-replay-trace/SKILL.md) |
| `rag-chunking-strategy` | Heading/AST/table-aware chunking with stable IDs and parent links | [SKILL.md](.agents/skills/rag-chunking-strategy/SKILL.md) |
| `hybrid-retrieval-rerank` | Metadata pre-filter + dense + BM25 + RRF + cross-encoder reranking | [SKILL.md](.agents/skills/hybrid-retrieval-rerank/SKILL.md) |
| `embedding-index-hygiene` | Pins model/dimensions, dedupes hashes, and cleans stale/deleted vectors | [SKILL.md](.agents/skills/embedding-index-hygiene/SKILL.md) |
| `citation-grounding-rag` | Chunk-level `[C#]` citations, abstention on missing context, and claim checks | [SKILL.md](.agents/skills/citation-grounding-rag/SKILL.md) |
| `query-rewrite-routing` | Multi-turn coreference resolution, filter extraction, and retrieval routing | [SKILL.md](.agents/skills/query-rewrite-routing/SKILL.md) |
| `llm-eval-harness` | Golden datasets, deterministic graders, calibrated LLM judges, and CI gates | [SKILL.md](.agents/skills/llm-eval-harness/SKILL.md) |
| `eval-contamination-guard` | Prevents train/eval leakage, near-duplicates, and prompt overfitting | [SKILL.md](.agents/skills/eval-contamination-guard/SKILL.md) |
| `ai-hallucination-redteam` | Tests unanswerable questions, false premises, fake entities, and conflicts | [SKILL.md](.agents/skills/ai-hallucination-redteam/SKILL.md) |
| `prompt-injection-defense` | Privilege separation, untrusted data isolation, and tool/URL allowlists | [SKILL.md](.agents/skills/prompt-injection-defense/SKILL.md) |
| `pii-secret-redaction-ai` | Scrubs PII and keys before external LLM calls, traces, and training sets | [SKILL.md](.agents/skills/pii-secret-redaction-ai/SKILL.md) |
| `synthetic-dataset-curation` | Seeded, deduplicated, execution-verified, and human-audited AI datasets | [SKILL.md](.agents/skills/synthetic-dataset-curation/SKILL.md) |
| `fine-tuning-preflight` | Verifies decoded tokens, `-100` loss masking, sequence lengths, and smoke runs | [SKILL.md](.agents/skills/fine-tuning-preflight/SKILL.md) |
| `inference-latency-cost` | Prompt prefix caching, exact caching, token caps, and parallel tool/RAG calls | [SKILL.md](.agents/skills/inference-latency-cost/SKILL.md) |
| `streaming-ux-resilience` | End-to-end stream abort propagation, partial JSON buffering, and recovery | [SKILL.md](.agents/skills/streaming-ux-resilience/SKILL.md) |
| `multimodal-pipeline-guard` | Pre-validates MIME/size/pages, EXIF/resizing, OCR fallbacks, and illegible inputs | [SKILL.md](.agents/skills/multimodal-pipeline-guard/SKILL.md) |

---

## Quick Install

### Option 1: Install via GitHub Packages CLI (npm / npx)

Configure GitHub Packages for `@subratsahu3` once (or pass `--registry=https://npm.pkg.github.com`):

```bash
npm install -g @subratsahu3/universal-ai-skills --registry=https://npm.pkg.github.com
universal-ai-skills init . --claude
```

Available CLI commands:
- `universal-ai-skills list` — List all skills
- `universal-ai-skills init [dir] [--claude] [--dry-run]` — Copy `.agents/skills` and `AGENTS.md` into a project
- `universal-ai-skills global-antigravity` — Register skills globally in `~/.gemini/config/skills.json`

### Option 2: Download from GitHub Releases

Download `universal-ai-skills-v1.1.0.zip` or `universal-ai-skills-v1.1.0.tar.gz` from [Releases](https://github.com/subratsahu3/universal-ai-skills/releases) and extract into your repository root.

### Option 3: Install from git clone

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

### Option 4: Register globally in Antigravity

Clone this repository, then run:

```powershell
.\scripts\install.ps1 -GlobalAntigravity
```

This adds the cloned `.agents/skills` directory to `~/.gemini/config/skills.json` so every workspace can load all 64 skills automatically.

### Option 5: Use with Claude Code, Codex, Cursor, OpenCode, or Local LLMs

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
