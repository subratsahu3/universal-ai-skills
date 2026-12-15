---
name: cicd-pipeline-hardening
description: "Harden CI/CD workflows (GitHub Actions, GitLab CI) against token over-privileging, untrusted PR injection, and unpinned third-party actions. Use when authoring or auditing CI workflows."
---

# CI/CD Pipeline Hardening

Treat CI runners and workflow files as privileged production infrastructure.

## Hardening Rules

1. **Least-Privilege Tokens**: Set top-level `permissions: read-all` (or `{}`) and grant only per-job minimal scopes (`contents: read`, `packages: write`).
2. **Pin Third-Party Actions**: Pin external GitHub Actions to immutable full commit SHAs (`uses: owner/action@<40-char-sha>`) rather than mutable `@v4` or `@main` tags.
3. **Guard Untrusted Pull Requests**: Avoid `pull_request_target` with PR code checkout; never interpolate untrusted `${{ github.event.pull_request.title }}` or branch names directly inside `run:` shell commands.
4. **Protect Environments & Secrets**: Restrict production deployment secrets to protected branches/environments with required reviewer approvals.
