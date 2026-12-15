---
name: evidence-preservation-chain
description: "Collect, hash, and store read-only forensic artifacts cleanly while preserving integrity and chain-of-custody records. Use during incident investigations or compliance audits."
---

# Forensic Evidence Preservation

Collect security artifacts methodically so evidence stays intact, verifiable, and trustworthy.

## Rules

1. **Work On Read-Only Copies**: Acquire disk snapshots, log exports, or artifact bundles and analyze only copies—never mutate original evidence sources.
2. **Hash Immediately**: Compute SHA-256 checksums at collection time and verify hashes before analysis or handoff.
3. **Preserve Metadata**: Capture exact UTC timestamps, host identifiers, collector identity, and original file paths/ACLs.
4. **Restrict Evidence Access**: Store collected artifacts in encrypted, access-logged storage accessible only to authorized responders.
