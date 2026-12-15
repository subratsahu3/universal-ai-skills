---
name: artifact-signing-verify
description: "Sign build artifacts, release archives, and container images and verify cryptographic checksums and provenance before deployment. Use when shipping releases or consuming external binaries."
---

# Artifact Signing & Provenance Verification

Ensure what runs in production is bit-for-bit identical to what your verified CI pipeline built.

## Practices

1. **Publish Cryptographic Digests**: Generate and publish `SHA256SUMS.txt` alongside every release tarball, installer, or binary.
2. **Sign Releases & Images**: Use keyless/OIDC signing (e.g., Sigstore Cosign, SLSA provenance attestations, or GPG) for container images and release artifacts.
3. **Verify Before Execution**: Verify SHA-256 checksums and signatures in deployment pipelines and install scripts before extracting or executing downloaded artifacts.
4. **Never Pipe Unverified Remote Scripts**: Avoid `curl ... | sh` in automation; download pinned versioned artifacts, verify their hash, then execute.
