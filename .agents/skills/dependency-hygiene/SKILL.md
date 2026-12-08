---
name: dependency-hygiene
description: "Prevent hallucinated package names, unnecessary dependencies, version conflicts, and unpinned installs. Use before adding libraries, editing package manifests, or troubleshooting build/install failures."
---

# Dependency & Package Hygiene

Stop inventing package names or bloating projects with redundant dependencies.

## Rules

1. **Check What Is Already Installed**: Read `package.json`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, or `go.mod` before adding anything. Reuse existing libraries first.
2. **Verify Exact Package Names & Versions**:
   - Never guess a package name or API from memory (typosquatting and deprecated packages are common).
   - Verify the package exists in the registry or lockfile and check its installed version/docs before writing imports.
3. **Prefer Standard Library For Trivial Needs**: Do not install a new dependency for 10 lines of standard-library code (e.g., JSON, regex, path handling, HTTP basics).
4. **Clean Lockfiles & Reproducibility**:
   - Never manually hand-edit lockfiles (`package-lock.json`, `poetry.lock`, `uv.lock`, `Cargo.lock`).
   - Run the project's install/check command after dependency changes to verify resolution succeeds with no peer/version conflicts.
