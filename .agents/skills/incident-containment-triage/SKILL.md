---
name: incident-containment-triage
description: "Execute rapid, evidence-preserving security incident containment without prematurely destroying volatile forensic clues. Use during active security incidents or suspected compromises."
---

# Evidence-Preserving Incident Containment

Stop ongoing harm fast while preserving the evidence needed to understand root cause and full scope.

## Containment Order

1. **Snapshot Before Wipe**: Never immediately reboot or delete a compromised VM/container before capturing snapshots, memory/process state, and logs—unless active catastrophic damage forces an emergency kill.
2. **Cut Access Paths Cleanly**:
   - Revoke compromised user sessions, OAuth tokens, and API/IAM keys.
   - Apply network isolation (quarantine security group blocking lateral/outbound access while keeping forensic access).
3. **Verify Containment Actually Held**: Check active connections and post-containment logs to confirm the compromised identity/host is no longer active.
4. **Keep A Timestamped Action Log**: Record every containment action and exact UTC timestamp for post-incident reconstruction.
