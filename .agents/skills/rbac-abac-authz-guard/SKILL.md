---
name: rbac-abac-authz-guard
description: "Enforce server-side authorization, tenant isolation, and resource ownership checks to prevent broken object-level access control. Use when building multi-tenant APIs, admin panels, or role-based features."
---

# Authorization & Tenant Isolation Guard

Authentication proves who a caller is; authorization proves what they are allowed to touch.

## Defensive Rules

1. **Deny By Default**: Require explicit permission checks on every route, resolver, and background action; fail closed when role or tenant context is missing.
2. **Object-Level Ownership**: Scope every database query by authenticated `tenant_id` or `owner_id` rather than looking up records solely by client-supplied ID.
3. **Protect Admin & Mass Assignment**: Separate admin routes cleanly and allowlist mutable fields on updates so callers cannot overwrite `role`, `is_admin`, or `plan` fields.
4. **Verify Cross-Layer Consistency**: Re-verify permissions inside server actions, background jobs, and file download handlers—not just in UI menus.
