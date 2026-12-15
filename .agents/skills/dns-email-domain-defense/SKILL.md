---
name: dns-email-domain-defense
description: "Configure SPF, DKIM, DMARC, CAA, and DNSSEC records defensively to protect domains from email spoofing and unauthorized certificate issuance. Use when setting up custom domains or email infrastructure."
---

# DNS & Email Domain Defense

Protect your brand and users from domain spoofing, phishing impersonation, and rogue certificates.

## Controls

1. **Email Authentication**:
   - **SPF**: List only authorized mail senders and end with `-all` (fail) or `~all` during staged rollout.
   - **DKIM**: Sign outbound mail with 2048-bit keys and rotate keys periodically.
   - **DMARC**: Publish `_dmarc` starting at `p=none` with `rua=` reporting, then enforce `p=quarantine` -> `p=reject`.
2. **Certificate Authority Authorization (`CAA`)**: Restrict which CAs may issue TLS certificates for your domain.
3. **DNSSEC & Registrar Lock**: Enable DNSSEC where supported and lock registrar accounts with hardware/app MFA to prevent hijacking.
