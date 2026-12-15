---
name: webhook-signature-verify
description: "Secure incoming and outgoing webhook handlers with HMAC signature verification, constant-time comparison, and replay-window checks. Use when integrating payment, GitHub, Slack, or partner webhooks."
---

# Webhook Signature & Replay Defense

Ensure webhook payloads genuinely come from the expected provider and cannot be replayed later.

## Implementation Checklist

1. **Verify Over Raw Body**: Compute the HMAC digest against the **exact raw request bytes** before JSON parsing/re-serialization alters whitespace or key order.
2. **Constant-Time Compare**: Always compare the computed signature against the request header using `timingSafeEqual` / `compare_digest`.
3. **Prevent Replay Attacks**: Validate the signed timestamp header (reject payloads older than ~5 minutes) and deduplicate delivery/event IDs idempotently.
4. **Fail Closed**: Reject missing, malformed, or unverified signatures with `401`/`403` before triggering any side effects.
