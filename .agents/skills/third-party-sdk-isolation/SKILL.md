---
name: third-party-sdk-isolation
description: "Sandbox third-party scripts, browser widgets, webhooks, and plugins using Subresource Integrity, iframe sandboxes, and least-privilege scopes. Use when embedding external SDKs or partner integrations."
---

# Third-Party SDK & Plugin Isolation

Limit what external scripts, plugins, or vendor SDKs can read or execute inside your application.

## Defensive Controls

1. **Subresource Integrity (SRI)**: Add cryptographic `integrity="sha384-..."` and `crossorigin="anonymous"` attributes to external CDN scripts and stylesheets.
2. **Iframe & Worker Sandboxing**: Render untrusted embeds or user content inside sandboxed iframes (`sandbox="..."`) on isolated origins with strict CSP.
3. **Minimal API Scopes**: Give vendor/analytics SDKs separate restricted keys and avoid loading unessential third-party scripts on sensitive auth, billing, or admin pages.
4. **Verify Runtime Telemetry**: Monitor unexpected third-party network destinations via CSP `report-to` / `connect-src` allowlists.
