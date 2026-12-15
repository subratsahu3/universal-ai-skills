---
name: sbom-provenance-audit
description: "Generate Software Bills of Materials (SBOM), verify dependency checksums/provenance, and defend against dependency confusion attacks. Use when managing software supply chains or release pipelines."
---

# SBOM & Supply-Chain Integrity

Know every third-party component inside your builds and ensure packages come from trusted registries.

## Controls

1. **Reproducible Lockfiles**: Commit lockfiles (`package-lock.json`, `uv.lock`, `Cargo.lock`, `go.sum`) and use deterministic frozen installs (`npm ci`, `uv sync --frozen`) in CI.
2. **Prevent Dependency Confusion**: Scope private internal packages under verified organization namespaces and configure explicit registry routing so public registries cannot shadow private names.
3. **Generate & Retain SBOMs**: Produce CycloneDX or SPDX SBOM artifacts on releases so vulnerable transitive libraries can be inventoried rapidly when new advisories drop.
4. **Vet New Dependencies**: Review maintainer activity, license, minimal permissions/install scripts, and checksum integrity before adopting new packages.
