---
name: decision-log
description: "Record key architectural decisions and rejected alternatives in .agents/DECISIONS.md so future turns or AI models do not accidentally undo deliberate choices. Use when making non-obvious tradeoffs, schema designs, or workflow choices."
---

# Architectural Decision Log

Stop future sessions from flip-flopping on design choices or re-introducing rejected approaches.

## When To Log

- Choosing one library, protocol, data format, or architecture over viable alternatives.
- Adding a non-obvious constraint or workaround for an OS/platform/API limitation.

## Entry Format (`.agents/DECISIONS.md`)

Keep each entry under 10 lines:
```markdown
## YYYY-MM-DD — <Short Decision Title>
- **Choice**: What was selected and where it lives (`path/to/file`).
- **Why**: The concrete constraint or tradeoff that drove the choice.
- **Rejected**: Alternative(s) considered and why they failed or were skipped.
- **Revisit If**: Condition under which this decision should be reconsidered.
```

## Rule

Before proposing a rewrite of existing architecture, check `.agents/DECISIONS.md` if present so you respect past constraints.
