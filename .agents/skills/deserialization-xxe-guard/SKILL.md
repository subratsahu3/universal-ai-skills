---
name: deserialization-xxe-guard
description: "Eliminate unsafe object deserialization and XML external entity processing across parsers and caches. Use when parsing XML, YAML, binary payloads, or serialized session/cache objects."
---

# Deserialization & Parser Hardening

Prevent untrusted structured data from triggering arbitrary code execution or file disclosure in parsers.

## Rules

1. **Use Safe Data Formats**: Prefer JSON or schema-validated formats (Protobuf, MessagePack) over language-native binary serializers (`pickle`, Java `ObjectInputStream`, PHP `unserialize`).
2. **Safe YAML Loading**: Always use `yaml.safe_load` / safe schema parsers—never unrestricted YAML constructors.
3. **Harden XML Parsers**: Disable DTDs, external entities (`XXE`), and XInclude in all XML/SVG/SOAP parsers (`defusedxml` in Python, secure parser features in Java/.NET/Node).
4. **Sign Integrity If Needed**: If serialized state must cross a trust boundary, protect it with authenticated encryption or HMAC verification before parsing.
