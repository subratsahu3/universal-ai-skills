---
name: kubernetes-pod-security
description: "Harden Kubernetes pods, namespaces, network policies, and RBAC against privilege escalation and lateral movement. Use when writing Kubernetes manifests or Helm charts."
---

# Kubernetes Pod & Cluster Hardening

Enforce strong isolation defaults across workloads, namespaces, and cluster control planes.

## Manifest Checklist

1. **Pod Security Context**: Enforce `runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, `capabilities: { drop: ["ALL"] }`, and `seccompProfile: RuntimeDefault`.
2. **Avoid Dangerous Mounts**: Never mount the Docker/containerd socket, host `/` paths, or `hostNetwork: true` in application pods.
3. **Default-Deny NetworkPolicies**: Define namespace `NetworkPolicy` defaults blocking pod-to-pod and egress traffic except explicitly required services.
4. **RBAC & Resource Quotas**: Scope `Role`/`ClusterRole` strictly without wildcard `*` verbs, disable auto-mounting `ServiceAccount` tokens when unused, and set CPU/memory limits.
