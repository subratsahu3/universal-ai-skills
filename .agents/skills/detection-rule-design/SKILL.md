---
name: detection-rule-design
description: "Write high-signal, low-false-positive behavioral detection rules mapped to high-level security categories for logs and monitoring systems. Use when building defensive alerts or SOC detections."
---

# Behavioral Detection Rule Design

Focus detections on durable attacker behaviors rather than brittle single hashes or IPs.

## Design Guidelines

1. **Start From High-Level Threat Categories**: Anchor each rule to a clear security goal (e.g., unauthorized access, privilege escalation, or data exfiltration) and document why it matters.
2. **Prefer Behavioral Correlation Over Static Strings**: Combine meaningful conditions (unusual actor + sensitive action + anomalous source/volume) to minimize alert fatigue.
3. **Validate Against Benign Noise**: Test new rules against historical normal telemetry to estimate false-positive volume before paging responders.
4. **Include Triage Context**: Every alert must include who, what, where, affected asset, and immediate containment/verification steps for the responder.
