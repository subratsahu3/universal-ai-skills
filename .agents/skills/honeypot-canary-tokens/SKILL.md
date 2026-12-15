---
name: honeypot-canary-tokens
description: "Deploy low-maintenance defensive canary tokens and tripwire endpoints to detect unauthorized internal access or credential theft early. Use when hardening internal repos, docs, or cloud environments."
---

# Defensive Canary & Tripwire Design

Canary tokens give defenders zero-false-positive early warning when someone touches data they should never touch.

## Deployment Practices

1. **High-Signal Decoys**: Place realistic, clearly non-production canary tokens (e.g., unused AWS/API decoy keys, decoy admin endpoints, or tracked internal docs) outside normal operational paths.
2. **Zero Impact On Production**: Ensure canary credentials have zero real permissions and never get invoked by CI, monitoring bots, or backups.
3. **Instant Alerting**: Route any canary trigger directly to high-priority SOC/owner alerts with source IP, user agent, and timestamp.
4. **Track Inventory**: Document where each canary lives so internal staff don't accidentally trigger or forget them during audits.
