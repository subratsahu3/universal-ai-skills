---
name: anomaly-baseline-tuning
description: "Establish normal behavioral baselines for authentication, API volume, and outbound traffic to surface real anomalies without alert fatigue. Use when tuning security monitoring and rate thresholds."
---

# Behavioral Baseline & Alert Tuning

Static thresholds fail when traffic patterns vary; tune detections against real operational baselines.

## Rules

1. **Measure Normal Distributions**: Baseline per-service request rates, typical geo/ASN login patterns, admin hours, and normal egress destinations over 14–30 days.
2. **Suppress Known Automation Safely**: Allowlist verified healthchecks, CI runners, and backup jobs by *identity + expected behavior*, never by blanket disabling of alerts.
3. **Track Signal-To-Noise Ratio**: Measure precision/actionability of every alert weekly; retire or refine noisy rules responders ignore.
4. **Escalate Multi-Signal Anomalies**: Combine weak signals (e.g., new geo + off-hours + token creation) into higher-confidence composite alerts.
