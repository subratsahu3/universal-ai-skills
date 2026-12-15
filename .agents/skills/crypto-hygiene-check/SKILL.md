---
name: crypto-hygiene-check
description: "Audit cryptographic implementations for weak ciphers, broken hashes, predictable randomness, and key-reuse errors. Use whenever implementing encryption, signing, token generation, or integrity checks."
---

# Cryptographic Hygiene Audit

Use vetted modern primitives correctly—never roll custom encryption or keep legacy broken algorithms.

## Rules

1. **Modern Primitives Only**: Use AEAD ciphers (`AES-256-GCM` or `ChaCha20-Poly1305`) for encryption, `SHA-256`/`SHA-3` for integrity, and `Argon2id` for passwords. Ban `MD5`, `SHA-1`, `DES`, `RC4`, and `AES-ECB`.
2. **CSPRNG For Security Values**: Always generate tokens, salts, IVs/nonces, and keys using OS cryptographic randomness (`secrets`, `crypto.randomBytes`)—never `Math.random()` or `random`.
3. **Unique Nonces & Key Separation**: Never reuse a nonce/IV with the same key under GCM/ChaCha20, and use separate keys (via HKDF) for encryption vs MAC/signing.
4. **Constant-Time Comparisons**: Use `hmac.compare_digest` / `crypto.timingSafeEqual` for comparing signatures, API keys, and reset tokens.
