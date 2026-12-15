---
name: rate-limit-abuse-shield
description: "Protect APIs and auth endpoints against credential stuffing, scraping, and resource exhaustion with layered throttling and quotas. Use when securing public endpoints, auth routes, or expensive compute APIs."
---

# Rate Limiting & Abuse Protection

Keep services available and protect user accounts from automated abuse.

## Defensive Design

1. **Layered Limits**: Apply distinct rate limits by IP, authenticated user/API key, and target account (e.g., strict thresholds on login, OTP, signup, and password reset).
2. **Protect Expensive Endpoints**: Enforce concurrency caps and cost/token quotas on search, export, report generation, and AI inference routes.
3. **Use Atomic Store Counters**: Track sliding windows or token buckets in shared atomic stores (Redis/edge gateway) rather than per-process memory in multi-instance deployments.
4. **Standard Client Feedback**: Return `429 Too Many Requests` with `Retry-After` headers and log sustained spikes for anomaly alerting.
