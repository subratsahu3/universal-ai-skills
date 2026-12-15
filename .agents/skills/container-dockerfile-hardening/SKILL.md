---
name: container-dockerfile-hardening
description: "Harden Dockerfiles and container images with minimal pinned base images, non-root users, multi-stage builds, and vulnerability scanning. Use when creating or reviewing Dockerfiles and Compose configs."
---

# Container & Dockerfile Hardening

Shrink container attack surfaces and keep build secrets out of final image layers.

## Hardening Rules

1. **Minimal Pinned Base Images**: Pin base images by digest (`@sha256:...`) and prefer slim/distroless images without shells or compilers in production.
2. **Multi-Stage Builds**: Compile dependencies in a builder stage and copy only runtime artifacts into the final image—use BuildKit `--mount=type=secret` so build tokens never persist in layers.
3. **Run As Non-Root**: Create and switch to an unprivileged `USER` (`appuser`) and set strict file ownership.
4. **Drop Runtime Privileges**: Avoid `--privileged`, mount root filesystems read-only where possible, drop unneeded Linux capabilities (`--cap-drop=ALL`), and scan images before push.
