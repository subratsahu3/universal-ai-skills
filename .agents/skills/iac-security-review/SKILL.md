---
name: iac-security-review
description: "Audit Infrastructure-as-Code templates (Terraform, Bicep, CloudFormation, Pulumi) for public exposures, unencrypted storage, and open security groups before apply. Use when writing or reviewing IaC changes."
---

# Infrastructure-as-Code Security Review

Catch cloud misconfigurations in code review before they reach live environments.

## Review Checklist

1. **Storage Privacy & Encryption**: Ensure object buckets/blobs block public access (`public_access_block`), enforce server-side encryption (KMS), and enable versioning/access logs.
2. **Network Exposure**: Flag `0.0.0.0/0` or `::/0` ingress rules on administrative ports (SSH/RDP/DBs); restrict ingress strictly to load balancers or private subnets.
3. **Database & Cache Defaults**: Require private VPC placement, TLS-in-transit, encrypted volumes, and automated backups on managed datastores.
4. **Automated Policy Checks**: Run IaC static scanners (e.g., Checkov, tfsec, Trivy) and `terraform plan` inspection in CI before merge.
