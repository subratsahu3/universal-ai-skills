---
name: oauth-oidc-jwt-defense
description: "Harden OAuth 2.0, OIDC, and JWT validation flows against token forgery, algorithm confusion, and CSRF. Use when implementing SSO, API token verification, or identity integrations."
---

# OAuth, OIDC & JWT Defense

Ensure identity tokens are strictly validated and bound to intended clients and sessions.

## Verification Rules

1. **Strict JWT Verification**: Explicitly pin allowed asymmetric algorithms (e.g., `RS256`/`EdDSA`), verify `exp`, `nbf`, `iss`, and `aud`, and reject `alg: none` or unexpected key types.
2. **Key Management**: Fetch JWKS only over HTTPS from trusted issuers, respect key IDs (`kid`), and avoid trusting unverified header parameters (`jku`, `x5u`).
3. **OAuth Flow Protection**: Require PKCE (`S256`), cryptographically random `state` (CSRF protection), and OIDC `nonce` verification; use exact redirect URI matching.
4. **Least-Scope & Storage**: Request minimal OAuth scopes and avoid storing long-lived bearer/refresh tokens in accessible browser `localStorage`.
