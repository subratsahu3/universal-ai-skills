---
name: threat-intel-enrichment
description: "Enrich alerts and logs with validated threat intelligence indicators while enforcing TTL expiration and false-positive checks. Use when integrating IOC feeds or reviewing suspicious domains and IPs."
---

# Defensive Threat-Intel Enrichment

Enrich investigations with external indicators carefully without blocking legitimate traffic on stale data.

## Hygiene Rules

1. **Contextualize Indicators**: Distinguish high-confidence indicators (verified malicious hashes) from ephemeral ones (shared cloud/CDN IPs or dynamic mobile carrier IPs).
2. **Enforce TTL Expiration**: Automatically expire old IP/domain indicators unless re-observed so stale feeds never cause outages.
3. **Never Block Blindly Without Allowlists**: Protect critical DNS resolvers, cloud provider endpoints, payment providers, and your own infrastructure with explicit safeguard allowlists.
4. **Record Provenance**: Store source feed, confidence score, first-seen, and last-seen timestamps on every indicator.
