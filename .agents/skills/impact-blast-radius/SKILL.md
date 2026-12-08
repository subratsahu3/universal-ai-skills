---
name: impact-blast-radius
description: "Map all callers, dependents, configs, and tests affected by a change before modifying shared code or signatures. Use before renaming symbols, changing function parameters, editing shared types, or altering core modules."
---

# Impact & Blast Radius Mapping

Never edit a shared symbol blindly and break five distant files.

## Procedure

1. **Find Every Reference First**:
   - Search across the entire repo (source, tests, scripts, configs, docs) for the symbol, route, filename, or env var you plan to change.
2. **Classify Dependents**:
   - Direct callers / importers
   - Dynamic callers (reflection, string dispatch, route tables, CLI aliases, config keys)
   - Tests, mocks, and fixtures
3. **Plan Atomic Coverage**:
   - Update all affected call sites and tests in the same change, or introduce a temporary backwards-compatible wrapper if callers must migrate incrementally.
4. **Verify Globally**: Run the project-wide typecheck/test suite after editing—not only the single module you started in.
