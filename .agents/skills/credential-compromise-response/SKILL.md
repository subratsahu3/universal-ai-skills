---
name: credential-compromise-response
description: "Execute rapid rotation, session revocation, blast-radius auditing, and access verification when an API key, password, or token is leaked. Use immediately after any suspected credential exposure."
---

# Credential Compromise Response

Act decisively within minutes when any secret or user credential may have been exposed.

## Playbook

1. **Revoke & Rotate Immediately**: Invalidate the exposed key/token/password first—do not wait to finish auditing before rotating.
2. **Invalidate Downstream Sessions**: Force logout / revoke refresh tokens and re-issue dependent signing keys if session secrets were touched.
3. **Audit Usage Window**: Query IAM/API/audit logs for every action performed by the exposed credential since creation or suspected leak time.
4. **Fix Root Cause**: Remove the leak vector (code, logs, CI artifact, public repo, insecure storage) and add automated scanning to prevent recurrence.
