---
name: database-security-hardening
description: "Harden PostgreSQL, MySQL, Redis, and document databases with TLS, least-privilege roles, encryption at rest, and audit logging. Use when deploying or auditing database configurations."
---

# Database Security Hardening

Protect stored records from unauthorized queries, weak transport, and over-privileged app accounts.

## Hardening Rules

1. **Dedicated Least-Privilege Roles**: Never connect application services as `postgres`/`root`/`sa`. Grant only required schema/table `SELECT`/`INSERT`/`UPDATE`/`DELETE` rights—no DDL in runtime app roles.
2. **Transport & Auth**: Require TLS/SSL (`sslmode=verify-full`) and strong auth (`scram-sha-256` / IAM auth); bind Redis/caches to private interfaces with ACLs and `AUTH`.
3. **Encryption & Network**: Enable encryption at rest with managed KMS keys and isolate databases inside private subnets with no public endpoint.
4. **Audit & Row Isolation**: Enable query/DDL audit logs and enforce PostgreSQL Row-Level Security (RLS) where appropriate for multi-tenant isolation.
