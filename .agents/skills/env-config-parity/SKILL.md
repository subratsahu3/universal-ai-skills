---
name: env-config-parity
description: "Keep environment variables, config schemas, defaults, and .env.example synchronized without hardcoding secrets or machine-specific paths. Use when adding settings, deploying services, or debugging startup config errors."
---

# Environment & Config Parity

Eliminate "works on my machine" config bugs and missing-env crashes.

## Checklist

1. **Single Config Loader**: Validate all required environment variables at startup (fail fast with clear variable names, never crash deep in a request handler).
2. **Keep `.env.example` In Sync**: Whenever code reads a new `ENV_VAR`, document it in `.env.example` (with safe placeholder values, never real secrets) and `README.md`.
3. **No Hardcoded Local Paths Or Secrets**: Never commit personal paths (`C:\Users\...`), localhost-only URLs without overrides, or fallback production secrets.
4. **Type & Parse Env Vars Explicitly**: Environment variables are always strings (`"false"` is truthy in JS/Python if not parsed explicitly!). Parse booleans, numbers, and lists carefully.
5. **Check Port & Service Collisions**: Make ports and data directories configurable via env/flags with sensible defaults.
