---
name: secrets-lifecycle-vault
description: "Manage secret storage, rotation, short-lived OIDC/STS credentials, and runtime injection safely across apps and CI/CD. Use when handling API keys, service accounts, or vault integrations."
---

# Secrets Lifecycle & Vault Hygiene

Minimize the blast radius and lifetime of every credential in your systems.

## Rules

1. **Prefer Short-Lived Federation**: Use OIDC workload identity / STS temporary tokens in CI and cloud workloads instead of static long-lived API keys.
2. **Centralized Secret Stores**: Fetch runtime secrets from environment injection or dedicated secret managers—never bake secrets into source code, Docker images, or client bundles.
3. **Least Scope & Expiration**: Issue scoped credentials per environment (`dev`, `staging`, `prod`) with explicit expiration dates and rotation schedules.
4. **Mask In Logs & Errors**: Register secret values for masking in CI runners and scrub sensitive headers/query parameters (`?token=`, `Authorization`) from logs and error trackers.
