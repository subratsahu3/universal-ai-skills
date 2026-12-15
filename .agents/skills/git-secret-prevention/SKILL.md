---
name: git-secret-prevention
description: "Prevent committing credentials, keys, and .env files into git repositories and respond safely if a secret is ever exposed. Use when setting up repos, pre-commit hooks, or secret-scanning workflows."
---

# Git Secret Prevention & Remediation

Keep credentials out of commit history permanently—because deleting a file in a later commit does not erase git history.

## Prevention Controls

1. **`.gitignore` Baseline**: Ignore `.env`, `.env.*` (keep `.env.example`), `*.pem`, `*.key`, `*.p12`, service account JSONs, and local credential caches before the first commit.
2. **Automated Pre-Commit & CI Scanning**: Enable local secret-scanning pre-commit hooks and repository secret scanning / push protection.
3. **If A Secret Is Exposed**:
   - **Revoke and rotate the credential immediately** (assume any pushed secret is compromised).
   - Audit access logs for unauthorized usage during the exposure window.
   - Only after revocation, purge history cleanly if required and notify collaborators.
