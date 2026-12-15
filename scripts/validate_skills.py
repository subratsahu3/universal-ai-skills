"""Validate all universal AI skills, frontmatter, links, and rule files."""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_ROOT = REPO_ROOT / ".agents" / "skills"
RULE_FILES = [
    REPO_ROOT / "AGENTS.md",
    REPO_ROOT / "CLAUDE.md",
]
EXPECTED_SKILLS = {
    "adversarial-self-review",
    "agent-loop-safety",
    "agent-memory-tiers",
    "agent-sandbox-isolation",
    "ai-hallucination-redteam",
    "ai-model-supply-chain",
    "ai-output-safety-filter",
    "alert-triage-playbook",
    "ambiguity-resolver",
    "anomaly-baseline-tuning",
    "api-contract-sync",
    "artifact-signing-verify",
    "audit-trail-tamper-proof",
    "authn-session-hardening",
    "backwards-compat-guard",
    "cicd-pipeline-hardening",
    "citation-grounding-rag",
    "clean-code-guard",
    "cli-ux-polish",
    "cloud-iam-least-priv",
    "concurrency-race-guard",
    "container-dockerfile-hardening",
    "context-anchor",
    "context-window-packing",
    "credential-compromise-response",
    "cross-platform-shell",
    "crypto-hygiene-check",
    "csrf-cors-csp-hardening",
    "database-security-hardening",
    "ddos-availability-defense",
    "decision-log",
    "dependency-hygiene",
    "deserialization-xxe-guard",
    "detection-rule-design",
    "deterministic-replay-trace",
    "diff-hygiene-check",
    "dns-email-domain-defense",
    "docs-sync",
    "done-gate",
    "dry-run-first",
    "edge-case-matrix",
    "embedding-index-hygiene",
    "encoding-serialization",
    "env-config-parity",
    "error-message-decoder",
    "eval-contamination-guard",
    "evidence-preservation-chain",
    "file-upload-sandbox",
    "fine-tuning-preflight",
    "flaky-test-triage",
    "git-secret-prevention",
    "graphql-grpc-hardening",
    "grounding-verify",
    "honeypot-canary-tokens",
    "human-in-the-loop-gates",
    "hybrid-retrieval-rerank",
    "iac-security-review",
    "impact-blast-radius",
    "incident-containment-triage",
    "incident-rollback-plan",
    "inference-latency-cost",
    "kubernetes-pod-security",
    "llm-eval-harness",
    "loop-breaker",
    "malware-triage-static",
    "model-handoff",
    "model-routing-fallback",
    "multimodal-pipeline-guard",
    "network-segmentation-firewall",
    "oauth-oidc-jwt-defense",
    "observability-logging",
    "os-host-hardening",
    "owasp-code-review",
    "performance-bottleneck-hunt",
    "pii-data-classification",
    "pii-secret-redaction-ai",
    "post-incident-root-cause",
    "privacy-by-design-review",
    "prompt-contract-design",
    "prompt-injection-defense",
    "query-rewrite-routing",
    "rag-chunking-strategy",
    "rag-tenant-acl-isolation",
    "ransomware-backup-resilience",
    "rate-limit-abuse-shield",
    "rbac-abac-authz-guard",
    "refactor-invariants",
    "repo-navigator",
    "resource-leak-guard",
    "retry-idempotency",
    "safe-git-workflow",
    "sbom-provenance-audit",
    "schema-migration-safe",
    "scratchpad-checkpoint",
    "secrets-lifecycle-vault",
    "security-audit",
    "security-regression-gates",
    "siem-log-normalization",
    "spec-before-code",
    "ssrf-egress-defense",
    "streaming-ux-resilience",
    "structured-output-guard",
    "subagent-orchestrator",
    "surgical-debug",
    "synthetic-dataset-curation",
    "test-author",
    "third-party-sdk-isolation",
    "threat-intel-enrichment",
    "threat-modeling-stride",
    "tls-cert-pinning-guard",
    "token-budget-trim",
    "tool-calling-schema",
    "vulnerability-patch-triage",
    "webhook-signature-verify",
}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", re.S)
REL_LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)#\s]+)\)")


def parse_frontmatter(block: str) -> dict[str, str]:
    """Parse single-line YAML key/value frontmatter without external dependencies."""
    fields: dict[str, str] = {}
    for raw_line in block.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"Unsupported multiline or malformed YAML line: {raw_line!r}")
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
            value = value[1:-1]
        fields[key.strip()] = value
    return fields


def validate_skill_dir(skill_dir: Path) -> list[str]:
    """Validate one skill directory and return a list of error strings."""
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir.name}: missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        return [f"{skill_dir.name}: missing or unclosed YAML frontmatter"]

    try:
        meta = parse_frontmatter(match.group(1))
    except ValueError as exc:
        return [f"{skill_dir.name}: {exc}"]

    name = meta.get("name", "")
    desc = meta.get("description", "")
    if not NAME_RE.match(name):
        errors.append(f"{skill_dir.name}: invalid skill name {name!r}")
    if name != skill_dir.name:
        errors.append(f"{skill_dir.name}: frontmatter name {name!r} does not match folder")
    if not desc or len(desc) > 1024:
        errors.append(f"{skill_dir.name}: description must be 1..1024 chars (got {len(desc)})")
    if not match.group(2).strip():
        errors.append(f"{skill_dir.name}: empty markdown body")

    for rel in REL_LINK_RE.findall(match.group(2)):
        target = (skill_dir / rel).resolve()
        if not target.exists():
            errors.append(f"{skill_dir.name}: broken relative link {rel}")

    return errors


def main() -> int:
    """Validate all skills and rule files in this repository."""
    errors: list[str] = []
    if not SKILLS_ROOT.is_dir():
        print(f"FAIL: missing skills directory {SKILLS_ROOT}", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in SKILLS_ROOT.iterdir() if p.is_dir())
    found_names = {p.name for p in skill_dirs}
    missing = EXPECTED_SKILLS - found_names
    if missing:
        errors.append(f"Missing expected skills: {sorted(missing)}")

    for skill_dir in skill_dirs:
        skill_errors = validate_skill_dir(skill_dir)
        errors.extend(skill_errors)
        status = "PASS" if not skill_errors else "FAIL"
        print(f"[{status}] skill: {skill_dir.name}")

    for rule_file in RULE_FILES:
        if not rule_file.is_file():
            errors.append(f"Missing rule file: {rule_file}")
            print(f"[FAIL] rule: {rule_file.name}")
        else:
            size = rule_file.stat().st_size
            if size == 0 or size > 24000:
                errors.append(f"Rule file size out of range: {rule_file} ({size} bytes)")
                print(f"[FAIL] rule: {rule_file.name} ({size} bytes)")
            else:
                print(f"[PASS] rule: {rule_file.name} ({size} bytes)")

    if errors:
        print("\nErrors:", file=sys.stderr)
        for err in errors:
            print(f" - {err}", file=sys.stderr)
        return 1

    print(f"\nAll {len(skill_dirs)} skills and rule files validated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
