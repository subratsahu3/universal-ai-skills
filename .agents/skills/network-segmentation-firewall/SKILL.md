---
name: network-segmentation-firewall
description: "Design zero-trust network segmentation, default-deny firewall rules, and private subnet boundaries between tiers. Use when architecting VPCs, firewalls, proxies, or internal service meshes."
---

# Network Segmentation & Firewall Defense

Contain potential compromises by isolating public ingress, application tiers, and sensitive datastores.

## Architecture Rules

1. **Default-Deny Posture**: Deny all inbound and outbound traffic by default; allow only documented protocol, port, and source/destination pairs.
2. **Tier Isolation**: Place databases, internal queues, and admin interfaces in private subnets with zero direct public IPs.
3. **East-West Controls**: Authenticate and authorize service-to-service traffic (mTLS / identity-aware proxy) rather than trusting flat internal LAN IPs.
4. **Egress Filtering**: Restrict outbound internet access from backend workloads to approved domains/endpoints to prevent unauthorized external connections.
