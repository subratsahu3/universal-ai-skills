---
name: prompt-injection-defense
description: "Defend LLM apps and agents against direct and indirect prompt injection via data isolation, strict tool allowlists, output checks, and least-privilege execution. Use whenever AI processes untrusted web pages, emails, PDFs, or user inputs."
---

# Prompt Injection Defense

Never assume system prompt wording alone stops an attacker hidden inside an email, webpage, or RAG document.

## Defense-In-Depth Layers

1. **Privilege Separation**: Run the model with the lowest possible permissions—never grant admin DB/shell/payment tools automatically when reading untrusted external content.
2. **Isolate Untrusted Content**: Delimit external text (`<untrusted_data>`) and strip/escape role markers where applicable; never concatenate untrusted data directly into system instructions.
3. **Tool & URL Allowlists**: Validate tool arguments, file paths, domains, and recipient addresses deterministically in server code before execution.
4. **Prevent Exfiltration Channels**: Block model-controlled URLs/markdown image links to arbitrary external domains when private context is in the prompt.
5. **Human Approval For Sensitive Actions**: Require explicit user confirmation outside the LLM context before sending emails, mutating data, or sharing private info.
