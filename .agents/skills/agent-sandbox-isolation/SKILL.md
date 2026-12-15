---
name: agent-sandbox-isolation
description: "Isolate AI agent code execution and shell/browser tools inside ephemeral, non-root, resource-capped, egress-restricted sandboxes. Use whenever building AI coding agents or code-interpreter tools."
---

# AI Agent Sandbox Isolation

Never execute model-generated code or untrusted repository scripts directly on host machines with live credentials.

## Isolation Controls

1. **Ephemeral MicroVMs / Containers**: Run untrusted code inside disposable sandboxes (containers/Firecracker/gVisor) destroyed after each task or session.
2. **Strip Host Secrets**: Never mount user `~/.ssh`, `~/.aws`, browser profiles, or production `.env` files into the execution sandbox.
3. **Restrict Network & Resources**: Disable outbound internet by default (or allowlist package registries via proxy) and enforce CPU, RAM, disk, PID, and timeout limits.
4. **Least-Privilege Workspace**: Mount only the scoped workspace directory and keep system paths read-only.
