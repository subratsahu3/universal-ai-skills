---
name: schema-migration-safe
description: "Plan and verify database or persistent storage schema changes safely without data loss or downtime. Use when modifying SQL tables, NoSQL documents, indexes, migrations, or local storage formats."
---

# Safe Schema & Data Migrations

Never corrupt or lose existing data during schema evolution.

## Safe Migration Pattern

1. **Expand-And-Contract (Zero-Downtime)**:
   - Step 1: Make **additive** changes first (new nullable columns/tables/indexes).
   - Step 2: Backfill existing rows in safe batches.
   - Step 3: Update application reads/writes, then remove deprecated columns/fields only after old code is gone.
2. **Never Edit Applied Migrations**: Always create a new forward migration instead of mutating a migration already committed or run elsewhere.
3. **Include Rollback / Safety Guards**:
   - Ensure migrations run inside transactions where supported (or are idempotent with `IF NOT EXISTS`).
   - Verify destructive operations (`DROP`, `TRUNCATE`, type narrowing) are explicitly requested and backed up first.
4. **Test Against Realistic Data**: Run the migration up (and down if supported) against a non-empty test/seed dataset before shipping.
