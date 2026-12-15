---
name: alert-triage-playbook
description: "Triage security alerts systematically by scoping affected assets, verifying benign vs suspicious context, containing active threats, and escalating cleanly. Use when investigating security alerts."
---

# Security Alert Triage Playbook

Separate genuine security incidents from benign operational noise without overlooking real risk.

## Triage Sequence

1. **Validate The Signal**: Confirm the raw event fields, source integrity, and whether a legitimate deploy, maintenance window, or known scanner explains it.
2. **Scope Blast Radius**: Pivot on the actor, API key, host, and IP across adjacent logs to see if activity is isolated or spreading.
3. **Assess Severity & Act**:
   - **False Positive**: Document exact evidence and tune the detection filter safely.
   - **Active Compromise**: Trigger containment (revoke sessions/keys, isolate host) immediately before continuing deep forensics.
4. **Record Timeline**: Log timestamps, verified evidence, and actions taken in an incident ticket.
