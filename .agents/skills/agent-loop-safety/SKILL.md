---
name: agent-loop-safety
description: "Prevent runaway autonomous agent loops, infinite tool retries, and budget blowups with step limits, cycle detection, and hard stop conditions. Use whenever implementing ReAct loops, background agents, or multi-step tool runners."
---

# Agent Loop Safety & Budgets

An unguarded agent loop can burn API credits or repeat a broken action 100 times in seconds.

## Mandatory Guardrails

1. **Hard Resource Caps**: Enforce per-run limits on max iterations/steps, max wall-clock duration, and max cumulative tokens/spend.
2. **Repeat & Cycle Detection**: Hash recent `(tool_name, normalized_args)` calls; if the agent repeats the same failing or identical call 2–3 times, inject a stop/re-plan signal or terminate cleanly.
3. **Explicit Terminal States**: Distinguish `completed`, `needs_user_input`, `blocked`, and `budget_exhausted`—never silently return a partial guess as success.
4. **No Recursive Self-Spawn Without Depth Limit**: Cap subagent depth and fan-out concurrency so agents cannot fork-bomb workers.
5. **Always Emit Final Trace Summary**: Record step count, tools invoked, stop reason, and token spend on exit.
