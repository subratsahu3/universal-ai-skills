---
name: siem-log-normalization
description: "Standardize security audit log schemas across applications and infrastructure with UTC timestamps, actor identity, outcomes, and secret redaction. Use when designing security telemetry or SIEM ingestion."
---

# Security Telemetry & Log Normalization

Consistent, structured logs turn blind incident investigations into fast root-cause queries.

## Schema Standards

1. **Core Fields On Every Security Event**: Emit JSON with `timestamp` (UTC ISO-8601), `event_type`, `actor_id`, `source_ip`, `target_resource`, `action`, `outcome` (`success`/`failure`), and `correlation_id`.
2. **Capture Auth & Admin Actions**: Log logins, failed auth bursts, MFA changes, role/permission grants, API key creation/revocation, and sensitive data exports.
3. **Sanitize Log Values**: Redact passwords, tokens, session cookies, and full PII; neutralize newlines to prevent log injection.
4. **Ship Off-Host Immediately**: Forward logs continuously to a centralized SIEM/store so local host compromise cannot hide activity.
