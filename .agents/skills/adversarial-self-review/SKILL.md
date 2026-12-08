---
name: adversarial-self-review
description: "Switch to a skeptical reviewer mindset to actively try to break your own changes before declaring completion. Use after implementing non-trivial logic, auth, parsers, state machines, or bug fixes."
---

# Adversarial Self-Review

Don't just verify the happy path—actively hunt for how your own code could fail.

## 60-Second Attack Checklist

1. **Try To Break Inputs**: What happens with empty input, malformed syntax, huge input, duplicate keys, or negative numbers?
2. **Try To Break State & Order**: What if step 2 fails after step 1 already wrote to disk/DB? What if two calls run concurrently?
3. **Check Every Branch**: Did you trace *both* the `if` and `else` paths, error returns, and early-exit paths?
4. **Check Off-By-One & Comparisons**: Inspect `<` vs `<=`, `0`-based vs `1`-based indexing, `==` vs `===`, and truthy/falsy traps (`0`, `""`, `"false"`).
5. **Check Security & Trust Boundaries**: Could an untrusted caller control a file path, SQL/command fragment, URL, or privileged action?
6. **Fix Findings Now**: Resolve any real defect uncovered and re-run verification before replying.
