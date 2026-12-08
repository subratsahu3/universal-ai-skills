---
name: safe-git-workflow
description: "Keep git history clean and prevent destructive repository mistakes or leaked secrets. Use whenever staging, committing, branching, reverting, or preparing code to push."
---

# Safe Git Workflow

Prevent accidental data loss, secret leaks, and messy commits.

## Non-Negotiable Rules

1. **Never Run Destructive Commands Unasked**: Do not run `git reset --hard`, `git clean -fd`, `git checkout -- .`, or `git push --force` unless the user explicitly asks for that exact action.
2. **Inspect Before Staging**: Always run `git status` and `git diff` first. Never blindly `git add -A` when untracked temp files, build outputs, `.env`, or credentials exist.
3. **Secret & Artifact Gate**: Before every commit, check staged diff (`git diff --cached`) for API keys, tokens, passwords, private keys, `.env` files, `node_modules`, `__pycache__`, or large binary dumps.
4. **Atomic, Scoped Commits**: Group related changes into small, clear commits (`type: concise summary`). Do not mix unrelated refactors into a bugfix commit.
5. **Safe Undo**: Prefer non-destructive recovery (`git restore <file>`, `git revert <sha>`, or creating a backup branch) over rewriting shared history.
6. **Push Only On Request**: Never push to a remote repository or force-push a shared branch without explicit user instruction.
