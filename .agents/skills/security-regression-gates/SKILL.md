---
name: security-regression-gates
description: "Enforce automated security regression tests, SAST, secret scanning, and dependency audits as required CI gates before merge. Use when hardening repository workflows and release checks."
---

# CI Security Regression Gates

Ensure fixed vulnerabilities stay fixed and insecure patterns cannot slip back in unnoticed.

## Required CI Checks

1. **Secret & Config Scanning**: Run secret scanners and IaC/Dockerfile policy checks on every pull request.
2. **Static Analysis (SAST) & Lockfile Audit**: Run language-appropriate SAST rules and dependency vulnerability checks (`npm audit`, `pip-audit`, `cargo audit`) against frozen lockfiles.
3. **Security Regression Tests**: Write unit/integration tests for every fixed authz, validation, SSRF, or parser bug so regressions break CI immediately.
4. **Branch Protection**: Require passing CI security checks and peer review before merging into `main` or publishing releases.
