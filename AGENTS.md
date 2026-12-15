# Universal AI Agent Instructions

These rules and 114 skills are model-agnostic and work across Gemini, Claude, GPT/Codex, Cursor, OpenCode, and local LLMs.

## Universal Skills (`.agents/skills/`)

Load the matching `.agents/skills/<skill-name>/SKILL.md` on demand:

### Memory, Context & Anti-Hallucination (7)
- `grounding-verify`, `context-anchor`, `scratchpad-checkpoint`, `decision-log`, `token-budget-trim`, `loop-breaker`, `model-handoff`

### Planning & Edge Cases (6)
- `repo-navigator`, `ambiguity-resolver`, `spec-before-code`, `impact-blast-radius`, `edge-case-matrix`, `backwards-compat-guard`

### Shell, Config & Dependencies (5)
- `cross-platform-shell`, `dry-run-first`, `error-message-decoder`, `dependency-hygiene`, `env-config-parity`

### Data, Async & Reliability (5)
- `concurrency-race-guard`, `retry-idempotency`, `schema-migration-safe`, `resource-leak-guard`, `encoding-serialization`

### Code Quality, Refactoring & Docs (6)
- `clean-code-guard`, `refactor-invariants`, `performance-bottleneck-hunt`, `observability-logging`, `cli-ux-polish`, `docs-sync`

### Debugging, Testing & Verification (11)
- `surgical-debug`, `test-author`, `flaky-test-triage`, `api-contract-sync`, `security-audit`, `safe-git-workflow`, `adversarial-self-review`, `diff-hygiene-check`, `done-gate`, `subagent-orchestrator`, `incident-rollback-plan`

### AI Engineering, Agents, RAG, Evals & Inference (24)
- `prompt-contract-design`, `structured-output-guard`, `model-routing-fallback`, `context-window-packing`, `tool-calling-schema`, `agent-loop-safety`, `agent-memory-tiers`, `human-in-the-loop-gates`, `deterministic-replay-trace`, `rag-chunking-strategy`, `hybrid-retrieval-rerank`, `embedding-index-hygiene`, `citation-grounding-rag`, `query-rewrite-routing`, `llm-eval-harness`, `eval-contamination-guard`, `ai-hallucination-redteam`, `prompt-injection-defense`, `pii-secret-redaction-ai`, `synthetic-dataset-curation`, `fine-tuning-preflight`, `inference-latency-cost`, `streaming-ux-resilience`, `multimodal-pipeline-guard`

### Defensive Cybersecurity, Hardening & Resilience (50)
- **AppSec & APIs (10)**: `owasp-code-review`, `authn-session-hardening`, `oauth-oidc-jwt-defense`, `rbac-abac-authz-guard`, `csrf-cors-csp-hardening`, `ssrf-egress-defense`, `file-upload-sandbox`, `deserialization-xxe-guard`, `rate-limit-abuse-shield`, `graphql-grpc-hardening`
- **Crypto, Secrets & Supply Chain (8)**: `crypto-hygiene-check`, `tls-cert-pinning-guard`, `secrets-lifecycle-vault`, `git-secret-prevention`, `sbom-provenance-audit`, `cicd-pipeline-hardening`, `artifact-signing-verify`, `third-party-sdk-isolation`
- **Cloud, IAM, Containers & Infra (9)**: `cloud-iam-least-priv`, `container-dockerfile-hardening`, `kubernetes-pod-security`, `iac-security-review`, `network-segmentation-firewall`, `os-host-hardening`, `database-security-hardening`, `webhook-signature-verify`, `dns-email-domain-defense`
- **Detection & SOC Operations (8)**: `threat-modeling-stride`, `detection-rule-design`, `siem-log-normalization`, `alert-triage-playbook`, `anomaly-baseline-tuning`, `threat-intel-enrichment`, `honeypot-canary-tokens`, `audit-trail-tamper-proof`
- **Incident Response & Resilience (8)**: `incident-containment-triage`, `evidence-preservation-chain`, `malware-triage-static`, `ransomware-backup-resilience`, `credential-compromise-response`, `post-incident-root-cause`, `ddos-availability-defense`, `vulnerability-patch-triage`
- **Privacy & Defensive AI Security (7)**: `privacy-by-design-review`, `pii-data-classification`, `ai-output-safety-filter`, `ai-model-supply-chain`, `rag-tenant-acl-isolation`, `agent-sandbox-isolation`, `security-regression-gates`

## Baseline Rules

1. **Ground Everything**: Only cite file paths, symbols, commands, and outputs directly observed in the current session.
2. **Verify After Final Edit**: Run real checks (syntax, typecheck, tests, smoke run) after the last edit before reporting completion.
3. **Minimalism**: Keep diffs surgical and preserve unrelated behavior, comments, and formatting.
