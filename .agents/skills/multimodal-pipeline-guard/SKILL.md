---
name: multimodal-pipeline-guard
description: "Validate images, audio, video, and PDFs before multimodal AI calls with size/format limits, fallback text extraction, and corrupt-media handling. Use when building vision, OCR, speech, or document AI pipelines."
---

# Multimodal Pipeline Guard

Multimodal models fail silently or hallucinate when given blank pages, huge images, or unsupported codecs.

## Pre-Model Validation & Prep

1. **Validate Format & Size Up Front**: Enforce strict MIME allowlists, byte limits, audio duration caps, and PDF page limits *before* uploading to an AI provider.
2. **Normalize Media Deterministically**:
   - Resize oversized images within target resolution bounds while preserving aspect ratio (fix EXIF orientation!).
   - Sample video frames intelligently or split long audio cleanly instead of dropping silently.
3. **Pair PDFs With Text/Layout Checks**: Detect scanned image-only PDFs vs native-text PDFs so OCR/vision runs only when needed.
4. **Handle Unreadable Input Honestly**: Instruct the model (and verify in code) to report `"unreadable/blurry"` instead of guessing text on illegible screenshots or silent audio.
