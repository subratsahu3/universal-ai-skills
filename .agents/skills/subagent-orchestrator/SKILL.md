---
name: subagent-orchestrator
description: "Delegate work to subagents or parallel workers cleanly with non-overlapping file ownership, exact context, and independent verification of outputs. Use when splitting multi-part research, implementation, or review across multiple agents."
---

# Subagent & Multi-Agent Orchestrator

Parallel agents save time only when scopes are clean and outputs are verified.

## Delegation Rules

1. **Assign Clear Non-Overlapping Ownership**: Never let two write-capable subagents edit the same files concurrently; give each worker isolated files or an isolated branch/workspace.
2. **Provide Complete Context In The Brief**: A fresh subagent cannot see your prior thoughts—include exact file paths, constraints, what to leave untouched, and what "done" + returned output should look like.
3. **Don't Over-Delegate Trivial Work**: Handle 1–2 file reads or small edits directly instead of spawning heavyweight subagents.
4. **Verify Subagent Claims**: Treat subagent summaries as pointers, not guaranteed truth—inspect changed files and run integration/test checks yourself after merging their work.
