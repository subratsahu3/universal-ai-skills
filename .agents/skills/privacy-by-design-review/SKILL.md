---
name: privacy-by-design-review
description: "Audit architectures and features for data minimization, consent/purpose limits, retention TTLs, and user deletion workflows. Use when designing data pipelines, analytics, or user-facing apps."
---

# Privacy-By-Design Architecture Review

Collect only the data you truly need, protect it tightly, and delete it automatically when its purpose ends.

## Checklist

1. **Data Minimization**: Question every sensitive field collected; drop unnecessary personal attributes or replace raw identifiers with pseudonymous IDs.
2. **Purpose Limitation**: Prevent sensitive data (auth, billing, health, support) from leaking into general analytics, marketing pixels, or unvetted LLM prompts.
3. **Retention & Automated Expiry**: Enforce explicit TTLs and scheduled purge jobs on logs, sessions, exports, and backups.
4. **Deletion & Export Flows**: Ensure user deletion cascades cleanly across primary DBs, caches, search/vector indexes, and object storage.
