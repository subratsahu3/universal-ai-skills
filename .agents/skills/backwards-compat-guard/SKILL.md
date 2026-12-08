---
name: backwards-compat-guard
description: "Prevent breaking existing callers, CLI flags, config schemas, public exports, or persisted user data when evolving software. Use when updating libraries, APIs, config files, storage formats, or shared utilities."
---

# Backwards-Compatibility Guard

Evolve code cleanly without silently breaking existing users or callers.

## Checks Before Changing Public Surfaces

1. **Identify Public Surfaces**: Exported functions/classes, REST/RPC endpoints, CLI flags/exit codes, config keys, and saved file/DB formats.
2. **Additive Over Breaking**:
   - Prefer adding optional parameters with safe defaults over changing required parameter order or removing fields.
   - Support reading old config/data formats while writing or migrating forward when feasible.
3. **Deprecation Path**: If a breaking change is truly required by the user, list every breaking change explicitly and update all callers, docs, and migration notes in the same PR/commit.
4. **Regression Check**: Run existing tests unchanged before adding new tests to confirm existing behavior remains intact unless intentionally modified.
