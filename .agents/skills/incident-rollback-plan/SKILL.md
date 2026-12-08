---
name: incident-rollback-plan
description: "Prepare a concrete rollback and recovery path before executing risky infrastructure, deployment, database, or large-scale file changes. Use before production deploys, destructive migrations, system config edits, or automated batch updates."
---

# Incident & Rollback Readiness

Always know how to undo a risky change cleanly before you apply it.

## Pre-Change Checklist

1. **Capture Pre-Change Baseline**: Note current commit SHA (`git rev-parse HEAD`), active config values, or back up target files/data before mutating state.
2. **Define Trigger & Exact Rollback Command**: Write down the exact command to revert (`git revert <sha>`, restore backup file, re-promote previous deployment, run down-migration) *before* executing.
3. **Verify Health Immediately After Change**: Check logs, health endpoint, process status, and smoke test right after applying the change.
4. **Execute Rollback Cleanly If Broken**: If verification fails in a live/shared environment, roll back to known-good state first, then debug offline instead of patching frantically in place.
