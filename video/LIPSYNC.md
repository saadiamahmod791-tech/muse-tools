# Lip-sync / talking character — verified routes and options

## What works today (verified 2026-12-05)

**Two-step talking character (recommended, cheapest):**
1. Animate the photo into a short SILENT video with `video/generate_video.py`
   (Kling image-to-video, `--no-audio`). The face must be front-facing.
2. Lip-sync that video to the Arabic voiceover with `video/lipsync.py`
   (LatentSync on fal.ai, `fal-ai/latentsync`, about $0.20 for a clip up to
   40 seconds). This keeps the real face and only moves the mouth.

## Photo → talking video in one step (NOT yet verified — check before paying)

These models take a photo + audio and return a speaking clip directly.
Prices below come from third-party catalogs (NodeTool, Nov 2026), NOT from
fal.ai's own pages. Their fal.ai endpoint IDs were NOT verified for this
toolkit — open the fal.ai model page and confirm the endpoint ID and price
before using any of them:

| Model | Reported price | Notes |
|---|---|---|
| Kling AI Avatar v2 Pro | ~$0.115/s | Photo + audio, expressive head movement |
| ByteDance OmniHuman 1.5 | ~$0.16/s | Photo + audio, full upper-body gestures |
| HeyGen Avatar 4 | ~$0.10/s | Photo + audio |

Why the two-step route is the default here: every endpoint in it was verified
against fal.ai's own docs, and it costs less than $1 for a 10-second clip.

## What lip-sync cannot do

- It cannot fix a bad first frame: if the photo's face is turned away, small,
  or blurry, the result will look wrong. Use a clear front-facing portrait.
- It cannot make the character walk around or use hand gestures — for that
  you need a full reference-to-video model (MiniMax H3 / Kling reference
  models), which cost $0.05–$0.13/s and were not built into this toolkit.
- It cannot speak Arabic by itself: the voice comes from YOUR audio file.
  Record the voiceover (or generate it with a TTS tool) and pass it in.
