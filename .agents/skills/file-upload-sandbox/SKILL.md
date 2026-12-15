---
name: file-upload-sandbox
description: "Harden file upload, import, and download pipelines against path traversal, malicious file types, and storage exhaustion. Use when handling user-uploaded files, archives, or document exports."
---

# Secure File Upload & Download Handling

Isolate untrusted uploaded files from execution paths and local filesystem boundaries.

## Controls

1. **Validate Content, Not Just Extensions**: Check file size limits before buffering, verify magic bytes/MIME types, and reject unexpected archive/executable formats.
2. **Generate Safe Storage Keys**: Never use user-supplied filenames directly on disk; assign UUID/hash keys and store metadata separately.
3. **Canonicalize Download Paths**: Resolve paths against a strict base directory and verify the resolved prefix before reading or serving files.
4. **Serve Safely**: Store uploads outside web/execution roots (object storage with private ACLs), serve with `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`.
5. **Archive Safety**: Enforce uncompressed size and entry-count caps before extracting `.zip`/`.tar` files to prevent resource exhaustion.
