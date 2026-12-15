---
name: authn-session-hardening
description: "Harden user authentication, password storage, MFA enforcement, and session lifecycle management. Use when implementing or reviewing login, signup, password reset, or session cookie code."
---

# Authentication & Session Hardening

Protect user identities and session state against credential abuse and session hijacking.

## Hardening Checklist

1. **Password Storage**: Hash passwords with Argon2id (or bcrypt with sufficient cost) and never store or log plaintext credentials.
2. **Session Lifecycle**: Regenerate session IDs on login/privilege change, enforce idle and absolute timeouts, and invalidate active sessions on password reset or logout.
3. **Cookie Attributes**: Set `HttpOnly`, `Secure`, and `SameSite=Lax` (or `Strict`) on all session cookies.
4. **Recovery & MFA**: Use time-limited, single-use reset tokens hashed at rest; enforce constant-time checks and rate limits on login, OTP, and reset endpoints.
5. **Generic Responses**: Return uniform error messages on failed login/reset to prevent account enumeration.
