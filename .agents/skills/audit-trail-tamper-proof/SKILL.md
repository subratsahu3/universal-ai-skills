---
name: audit-trail-tamper-proof
description: "Protect audit logs against tampering or deletion using append-only central storage, UTC synchronization, and integrity hashing. Use when designing compliance audit trails or security logging pipelines."
---

# Tamper-Resistant Audit Trails

If an attacker or buggy script can edit local logs, forensic investigations lose ground truth.

## Controls

1. **Write-Once Off-Host Streaming**: Stream audit records immediately to a separate security account/bucket with WORM / Object Lock retention policies.
2. **Strict Separation Of Duties**: Production app servers and even app admins must not have `DELETE` or `UPDATE` permissions on centralized security audit logs.
3. **Synchronized UTC Clocks**: Enforce NTP/chrony across all hosts and log every timestamp in UTC ISO-8601 for accurate cross-system correlation.
4. **Integrity Verification**: Chain or sign sensitive audit log batches (hashes/checksums) to detect gaps or tampering.
