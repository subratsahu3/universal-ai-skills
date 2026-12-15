---
name: threat-modeling-stride
description: "Conduct structured defensive threat modeling to map trust boundaries, assets, threat categories, and concrete mitigations before building features. Use during architecture design or security reviews."
---

# Defensive Threat Modeling

Identify structural design risks early when fixes are cheap architectural adjustments.

## 5-Step Session

1. **Define Scope & Assets**: List what you are protecting (credentials, PII, tenant data, billing integrity, availability).
2. **Diagram Data Flows & Trust Boundaries**: Mark every boundary where untrusted input crosses into privileged code, internal services, or external APIs.
3. **Analyze High-Level Threat Categories**: For each boundary, evaluate spoofing, tampering, repudiation, information disclosure, denial of service, and elevation of privilege risks.
4. **Map Concrete Mitigations**: Pair every realistic risk with a specific code, IAM, network, or monitoring control (or record accepted residual risk explicitly).
5. **Turn Mitigations Into Tests**: Add verification tasks or security tests for top controls before shipping.
