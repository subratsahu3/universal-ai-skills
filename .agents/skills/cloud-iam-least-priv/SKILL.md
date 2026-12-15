---
name: cloud-iam-least-priv
description: "Audit cloud IAM roles, policies, and service accounts for wildcard permissions, unused access, and missing MFA/conditions. Use when configuring AWS, GCP, Azure, or Cloudflare IAM."
---

# Cloud IAM Least-Privilege Audit

Prevent over-privileged cloud roles from turning a minor service bug into full-account exposure.

## Audit Checklist

1. **Eliminate Wildcards**: Replace `"Action": "*"` and `"Resource": "*"` with explicit actions and scoped resource ARNs/IDs.
2. **Separate Human & Workload Identities**: Require SSO + MFA for human operators; use dedicated workload identities per service with no shared admin keys.
3. **Enforce Guardrail Conditions**: Restrict sensitive IAM policies by condition keys (source VPC/IP, organization ID, MFA present, encryption required).
4. **Prune Unused Permissions**: Review IAM access advisor / activity logs regularly and remove stale users, keys, and unused role attachments.
