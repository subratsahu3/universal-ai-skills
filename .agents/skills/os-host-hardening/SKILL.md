---
name: os-host-hardening
description: "Harden Linux and Windows hosts by minimizing exposed services, enforcing patch baselines, SSH key auth, and least-privilege accounts. Use when provisioning servers, VMs, or bastion hosts."
---

# Host & OS Baseline Hardening

Reduce the host attack surface to only what the workload strictly requires.

## Baseline Controls

1. **Minimal Footprint**: Disable unused daemons, remove unneeded packages/compilers from production hosts, and close all unnecessary listening ports.
2. **Remote Access Security**: Disable password-based SSH and direct root login (`PermitRootLogin no`); require key-based auth + MFA or session-broker access (SSM/Tailscale/bastion).
3. **Patch & Integrity Cadence**: Enable timely OS security updates, verify disk encryption, and enforce host firewall rules (`ufw`/`nftables`/Windows Defender Firewall).
4. **Least-Privilege Service Accounts**: Run each daemon under a dedicated unprivileged OS account with minimal filesystem ACLs.
