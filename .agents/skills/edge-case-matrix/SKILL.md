---
name: edge-case-matrix
description: "Systematically check boundary inputs, empty/null states, encoding, timezones, and partial-failure paths before finalizing logic. Use when implementing parsers, validators, data pipelines, APIs, or algorithms."
---

# Edge-Case Matrix

Catch the edge cases AI models routinely overlook on the first pass.

## Matrix Checklist

Verify how your code handles each relevant case:
1. **Empty / Missing**: `null`/`None`, `undefined`, `""`, `[]`, `{}`, missing file, 0-byte input.
2. **Numeric Bounds**: `0`, `-1`, `NaN`/`Infinity`, overflow, off-by-one (`<` vs `<=`), pagination last page.
3. **Strings & Paths**: Leading/trailing whitespace, Unicode/emoji, quotes/newlines, Windows `\` vs `/` paths, spaces in paths.
4. **Time & Locale**: Timezone offsets, UTC vs local, leap years, DST, case-insensitive filesystems (Windows/macOS) vs case-sensitive (Linux).
5. **Collections & Order**: Duplicate items, unsorted input, single-element array, concurrent modification while iterating.
6. **Partial Failures**: Network drop mid-stream, half-written file, non-zero subprocess exit, empty API response body.
