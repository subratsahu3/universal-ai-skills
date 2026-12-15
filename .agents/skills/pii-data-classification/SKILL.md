---
name: pii-data-classification
description: "Classify data into sensitivity tiers (Public, Internal, Confidential, Restricted) and enforce matching encryption, access, and logging rules. Use when designing schemas, buckets, or data lakes."
---

# Data Sensitivity Classification

Every system needs clear rules separating public catalog data from restricted credentials and PII.

## Tiering Controls

1. **Define Clear Tiers**:
   - **Public**: Safe for public docs/APIs.
   - **Internal**: Company/ops metadata requiring auth.
   - **Confidential**: Customer data and business records (strict RBAC + encryption).
   - **Restricted**: Passwords, keys, payment/gov IDs, raw PII (isolated storage, audit logging, never logged).
2. **Tag Schemas & Buckets**: Label tables, columns, and storage buckets by sensitivity tier in IaC and schema definitions.
3. **Enforce Tier Boundaries**: Block automated syncs or exports from moving Confidential/Restricted data into lower-trust dev/staging/analytics environments without masking.
