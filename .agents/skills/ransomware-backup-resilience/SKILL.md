---
name: ransomware-backup-resilience
description: "Architect immutable 3-2-1 backups, offline recovery isolation, and regular restore drills to survive destructive incidents or ransomware. Use when designing backup and disaster recovery systems."
---

# Immutable Backup & Recovery Resilience

Backups only count if they cannot be deleted by a compromised admin key and actually restore cleanly.

## Resilience Rules

1. **3-2-1-1-0 Principle**: Maintain 3 copies, across 2 media types, 1 offsite, 1 immutable/air-gapped (Object Lock / separate recovery account), with 0 restore errors.
2. **Separate Backup Credentials**: Backup deletion/retention policies must never be controllable by production app roles or compromised domain admin credentials.
3. **Test Full Restores Regularly**: Run scheduled automated restore drills into an isolated sandbox and measure actual RTO/RPO—never assume backups work untested.
4. **Scan Before Restoring**: Verify clean restore points from before initial compromise so re-infection doesn't occur during recovery.
