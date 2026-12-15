---
name: csrf-cors-csp-hardening
description: "Configure strict CORS policies, CSRF defenses, and Content-Security-Policy browser security headers. Use when configuring web servers, reverse proxies, API gateways, or frontend apps."
---

# Browser & Origin Defense (CSRF, CORS, CSP)

Restrict cross-origin access and script execution surfaces using strict browser security policies.

## Checklist

1. **CORS Allowlist**: Replace wildcard `*` origins with an explicit origin allowlist; never reflect arbitrary `Origin` headers alongside `Access-Control-Allow-Credentials: true`.
2. **CSRF Protection**: For cookie-authenticated state-changing requests, enforce `SameSite` cookies plus anti-CSRF tokens or strict `Origin`/`Referer` verification.
3. **Content-Security-Policy (CSP)**: Restrict `script-src` using nonces or hashes, disable `unsafe-inline`/`unsafe-eval` where possible, and set `frame-ancestors 'none'` (or trusted origins).
4. **Baseline Headers**: Enable `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Strict-Transport-Security` (HSTS).
