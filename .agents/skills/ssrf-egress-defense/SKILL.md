---
name: ssrf-egress-defense
description: "Protect server-side HTTP clients, webhooks, and URL fetchers against Server-Side Request Forgery and internal network exposure. Use whenever backend services fetch user-supplied URLs or proxies."
---

# SSRF & Outbound Egress Defense

Ensure backend fetchers cannot be tricked into reaching internal services or cloud metadata endpoints.

## Defensive Controls

1. **Scheme & Host Allowlisting**: Permit only `https://` (or `http://` if strictly needed) and validate target domains against an explicit allowlist whenever possible.
2. **Block Internal IP Ranges**: Resolve DNS and reject loopback (`127.0.0.0/8`, `::1`), private (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`), and link-local/metadata (`169.254.0.0/16`, `fe80::/10`) ranges.
3. **Prevent DNS Rebinding & Redirect Bypass**: Pin the validated IP for the connection or disable automatic HTTP redirects and re-validate every redirect hop.
4. **Network-Layer Egress Policy**: Enforce firewall/VPC egress rules so application containers cannot reach cloud metadata or internal admin subnets directly.
