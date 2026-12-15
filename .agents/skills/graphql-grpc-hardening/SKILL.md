---
name: graphql-grpc-hardening
description: "Harden GraphQL and gRPC APIs against deep query exhaustion, schema leakage, and missing resolver authorization. Use when building or auditing GraphQL schemas or gRPC services."
---

# GraphQL & gRPC API Hardening

Apply tailored defenses for typed query and RPC protocols where single requests can fan out deeply.

## Checklist

1. **Bound GraphQL Queries**: Enforce maximum query depth, query complexity/cost limits, alias caps, and execution timeouts.
2. **Production Schema Hygiene**: Disable GraphQL introspection and playground UIs in production unless explicitly required for authenticated partners.
3. **Per-Resolver Authorization**: Enforce authorization on every root query, mutation, subscription, and nested sensitive field—not just at the HTTP gateway.
4. **gRPC Boundaries**: Require TLS/mTLS for internal service-to-service gRPC, enforce message size limits, validate protobuf fields, and verify auth metadata via interceptors.
