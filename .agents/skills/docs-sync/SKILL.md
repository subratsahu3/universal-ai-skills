---
name: docs-sync
description: "Keep README files, CLI usage examples, docstrings, and changelogs synchronized with actual code changes without documenting unimplemented features. Use after modifying public APIs, CLI flags, setup steps, or project structure."
---

# Documentation Sync

Prevent stale READMEs and hallucinated usage instructions.

## Rules

1. **Update Docs Alongside Code**: Whenever you add/rename a CLI flag, env var, config option, endpoint, or setup command, update `README.md`, docstrings, and examples in the same change.
2. **Verify Every Example**: Every command, flag, and file path shown in `README.md` must match the real implemented code and be tested or directly verified.
3. **Never Document Aspirational Features**: Document only what actually exists and works right now; mark planned items clearly under a Roadmap/TODO section if needed.
4. **Preserve Existing Docs**: Keep unrelated documentation intact unless explicitly asked to rewrite it.
