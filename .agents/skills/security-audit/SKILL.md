---
name: security-audit
description: "Check code changes for common security vulnerabilities, secret exposure, and unsafe boundary handling before shipping. Use when handling auth, user input, file paths, SQL, shell commands, HTTP requests, or dependencies."
---

# Pre-Ship Security Audit

Catch high-impact vulnerabilities early across any language or framework.

## Audit Checklist

1. **Secrets & Credentials**:
   - Confirm zero hardcoded API keys, tokens, passwords, connection strings, or private keys in source, tests, or logs.
   - Verify sensitive config loads from environment variables or a secret manager, never committed `.env` files.
2. **Injection & Command Execution**:
   - **SQL**: Use parameterized queries / prepared statements only; never interpolate user input into SQL strings.
   - **Shell / OS Commands**: Avoid `shell=True` / `eval` / string-concatenated commands; pass argument arrays and validate inputs.
   - **XSS / HTML**: Escape untrusted output or use safe framework bindings; avoid raw HTML injection (`innerHTML`, `dangerouslySetInnerHTML`) on untrusted data.
3. **Path Traversal & File I/O**:
   - Resolve untrusted filenames/paths and verify the resolved path stays inside the intended base directory before reading or writing.
4. **Auth, Authz & SSRF**:
   - Verify authentication **and** resource-level authorization (ownership/tenant checks) on every protected route or action.
   - Restrict server-side outbound URLs (`fetch`/`requests`) against internal metadata/private IPs (`127.0.0.1`, `169.254.169.254`) when accepting user-supplied URLs.
5. **Safe Defaults & Error Responses**:
   - Return generic error messages to callers (never stack traces or internal secrets); fail closed on missing permissions or invalid signatures.
6. **Dependencies**: Run the repo's audit command if available (`npm audit`, `pip-audit`, `cargo audit`) when adding or updating packages.
