---
name: rag-tenant-acl-isolation
description: "Enforce document-level access control lists and tenant boundaries inside vector and lexical retrieval before chunks enter LLM prompts. Use when building enterprise or multi-tenant RAG systems."
---

# RAG Tenant & Document ACL Isolation

An LLM cannot reliably enforce permissions inside prompt text—enforce ACLs in the retrieval query itself.

## Defensive Rules

1. **Mandatory Filter Injection**: Always inject verified `tenant_id` and caller `principal_ids`/group ACL filters into vector, BM25, and reranker queries from server auth context—never let the LLM supply `tenant_id`.
2. **Fail Closed On Missing Context**: Reject or return empty results if caller identity/ACL claims are missing or malformed.
3. **Sync Permission Revocations**: Update or remove indexed document ACL metadata promptly whenever folder/doc sharing permissions change.
4. **No Cross-Tenant Caches**: Key semantic/response caches by `(tenant_id, acl_hash, query)` so one user's cached answer can never serve another tenant.
