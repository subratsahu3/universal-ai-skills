---
name: api-contract-sync
description: "Keep schemas, API routes, CLI flags, environment variables, and types aligned across producer and consumer code. Use whenever modifying backend endpoints, frontend API calls, database schemas, configs, or shared interfaces."
---

# End-to-End Contract Sync

Prevent the most common multi-file AI bug: updating one side of an interface while breaking the other.

## Procedure

1. **Map Both Sides Before Editing**:
   - Find every producer and consumer of the interface you are changing:
     - Backend route/handler ↔ Frontend fetch/client/hook
     - DB migration/model ↔ ORM types / serializers / validators
     - CLI parser flags ↔ README / help text / wrapper scripts
     - `.env.example` / config schema ↔ runtime `process.env` / `os.environ` reads
2. **Verify Exact Field Names & Types**:
   - Check casing (`snake_case` vs `camelCase`), optionality (`null` vs `undefined` vs omitted), HTTP status codes, and error payload shapes on both sides.
3. **Update Atomically**:
   - When a contract changes, update schema/validation, server handler, client caller, mocks/fixtures, and tests in the same change.
   - Prefer shared type definitions or schema generators (OpenAPI, Zod, Pydantic, JSON Schema, Protobuf) over duplicated manual interfaces.
4. **Verify With A Cross-Boundary Check**:
   - Run typecheck/build across **all** affected packages (not just backend or frontend alone) and execute at least one integration/contract test or real request-response smoke test.
