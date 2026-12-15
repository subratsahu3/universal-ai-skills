---
name: owasp-code-review
description: "Audit source code defensively against common web and API vulnerability classes such as broken access control, injection, and misconfiguration. Use when reviewing application code or hardening endpoints."
---

# Defensive AppSec Code Review

Systematically inspect application code for structural security weaknesses before release.

## Review Focus

1. **Access Control**: Verify every route and handler enforces authentication and resource ownership checks server-side.
2. **Input & Sink Separation**: Trace user-controlled parameters to SQL, OS commands, templates, URLs, and file paths; ensure parameterized APIs or strict allowlists are used.
3. **Authentication & Session Safety**: Check password hashing, token expiration, and secure session handling.
4. **Configuration & Defaults**: Flag debug modes, permissive CORS, verbose stack traces, and weak fallback secrets.
5. **Remediation Output**: Report each finding with file path, weakness category, impact, and minimal defensive patch.
