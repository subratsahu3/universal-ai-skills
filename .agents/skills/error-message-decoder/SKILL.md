---
name: error-message-decoder
description: "Parse stacked, wrapped, or noisy errors accurately to find the true root cause instead of reacting to secondary cascade failures. Use whenever a compiler, test runner, bundler, or runtime produces multi-frame tracebacks or cascading errors."
---

# Error Message Decoder

AI models often fix the last or loudest error instead of the first real cause. Read errors in the right order.

## Decoding Order

1. **Find The Earliest / Innermost Cause**:
   - **Compilers (TS/Rust/C++/Go)**: Fix the **first** syntax/import/type error; later errors are usually parser cascades.
   - **Python**: Read the **bottom** exception message AND the **caused by / during handling** chain (`__cause__` / `__context__`) to find the original failure.
   - **Node / Java / C#**: Look for `Caused by:` / `AggregateException` inner errors, not just the top wrapper.
2. **Check Exit Code & Stream**: Separate `stdout` from `stderr`, and check whether a wrapper script masked a sub-command's non-zero exit code.
3. **Locate Exact File, Line & Input**: Jump to the first frame inside **project source code** (skip framework/runtime internals first) and inspect the actual data at that line.
