---
name: tls-cert-pinning-guard
description: "Enforce strong TLS transport security, certificate verification, and HSTS while removing insecure SSL bypass flags. Use when configuring HTTP clients, servers, proxies, or mobile/desktop TLS."
---

# TLS & Certificate Verification Guard

Ensure encrypted transport verifies peer identity strictly on every connection.

## Checklist

1. **Enforce Modern TLS**: Require TLS 1.2+ (prefer TLS 1.3) and disable SSLv3, TLS 1.0, TLS 1.1, and weak cipher suites.
2. **Never Disable Verification**: Flag and remove `verify=False`, `rejectUnauthorized: false`, `InsecureSkipVerify: true`, or `NODE_TLS_REJECT_UNAUTHORIZED=0` from code and configs.
3. **Custom & Internal CAs**: Load private/enterprise CA certificates explicitly into trust stores instead of disabling TLS validation globally.
4. **Browser & Service Hardening**: Enable HSTS (`Strict-Transport-Security`) with appropriate `max-age` and automate certificate renewal before expiration.
