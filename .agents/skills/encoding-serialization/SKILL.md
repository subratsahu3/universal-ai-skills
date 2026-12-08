---
name: encoding-serialization
description: "Prevent UTF-8/BOM corruption, JSON serialization pitfalls, CSV escaping bugs, floating-point currency errors, and binary-vs-text mode bugs. Use when parsing, serializing, exporting, or transferring structured data."
---

# Encoding & Serialization Guard

Catch subtle data corruption before it silently breaks downstream consumers.

## Rules

1. **Explicit UTF-8 Everywhere**: Read and write text files with explicit UTF-8 (and handle optional UTF-8 BOM `utf-8-sig` when reading Windows/Excel exports). Never rely on platform default encoding.
2. **Binary vs Text Mode**: Open images, archives, PDFs, and hashes in binary mode (`rb`/`wb`, `Buffer`/`Uint8Array`)—never run text newline conversion on binary bytes.
3. **JSON Pitfalls**: Handle `NaN`/`Infinity`, `Date`/timezone formatting, BigInt/64-bit integer precision loss in JS, and trailing commas strictly.
4. **CSV & Delimited Data**: Always use a real CSV parser/writer (never `line.split(",")` or `join(",")`) so quoted fields, commas, quotes, and embedded newlines survive intact.
5. **Exact Arithmetic For Money/Quantities**: Never use binary `float` for financial amounts or exact decimal totals; use integer minor units (cents/paise) or `Decimal`.
