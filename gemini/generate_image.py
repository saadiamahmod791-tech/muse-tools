#!/usr/bin/env python3
"""Generate / edit images with Google's Nano Banana models (Gemini API).

Uses YOUR OWN free API key from Google AI Studio - no card required for
the free tier. No key is stored in this file.

Setup:
    1. Go to https://aistudio.google.com/app/apikey and create an API key
       (sign in with your Google account, click "Create API key").
    2. export GEMINI_API_KEY="your-key"

Examples:
    # Mosque background for a dua image (text is added later with Pillow!)
    python generate_image.py --prompt "Ultra-realistic photo of the Prophet's Mosque courtyard at dawn, green dome, marble floor, soft golden light, no people, no text" --out backgrounds/nabawi-dawn.png

    # Edit an existing image
    python generate_image.py --prompt "Change the sky to a dramatic sunset, keep everything else" --ref photo.png --out backgrounds/nabawi-sunset.png

    # Price check only
    python generate_image.py --prompt "..." --dry-run

Models (official Google docs, https://ai.google.dev/gemini-api/docs/image-generation):
    gemini-nano-banana-2.1        (default) current workhorse, 1K/2K/4K, editing
    gemini-3.1-flash-lite-image  Nano Banana 2 Lite - fastest/cheapest
    gemini-3-pro-image           Nano Banana Pro - best quality/text, PAID ONLY via API

Free tier (as read 2026-12-05 - Google changes these numbers, check your own
quota at https://aistudio.google.com/rate-limit):
    - A free API key exists and text models are free up to 15 req/min and
      1,500 req/day. For IMAGE models Google does NOT publish one fixed free
      daily number; your quota is shown per-project in AI Studio, and
      third-party reports range from ~50 to ~500-1,000 images/day.
    - Nano Banana Pro (gemini-3-pro-image) has NO free tier via the API.
    - All generated images carry an invisible SynthID watermark.
    - Free-tier prompts/outputs may be used by Google to improve its models.

Arabic text rule: NEVER ask the image model to write Arabic text - it garbles
it. Generate backgrounds WITHOUT text, then add Arabic text with Pillow+raqm
(see montage/edit_video.py's render_caption_png, or the Pillow scripts in
this repo's examples). The model may still render small English words well;
Arabic calligraphy is a different story - do not trust it.
"""

import argparse
import base64
import os
import sys


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate images with Nano Banana (Gemini API).")
    ap.add_argument("--prompt", required=True, help="Image prompt in English. Describe the scene, light, style. Say 'no text, no people' when needed.")
    ap.add_argument("--ref", action="append", default=[], help="Reference image(s) to edit (can repeat).")
    ap.add_argument("--model", default="gemini-nano-banana-2.1",
                    choices=["gemini-nano-banana-2.1", "gemini-3.1-flash-lite-image", "gemini-3-pro-image"],
                    help="Model (default gemini-nano-banana-2.1).")
    ap.add_argument("--out", default="output/generated.png", help="Output PNG path (default output/generated.png).")
    ap.add_argument("--dry-run", action="store_true", help="Print what would be called and exit (no key needed).")
    args = ap.parse_args()

    print(f"Model:  {args.model}")
    print(f"Prompt: {args.prompt[:120]}{'...' if len(args.prompt) > 120 else ''}")
    if args.ref:
        print(f"Reference images: {', '.join(args.ref)}")
    print(f"Output: {args.out}")
    if args.model == "gemini-3-pro-image":
        print("NOTE: Nano Banana Pro has NO free tier via the API - this call will be billed.")
    if args.dry_run:
        print("(dry run - nothing was sent, no key needed)")
        return 0

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY is not set.", file=sys.stderr)
        print("Get a free key at https://aistudio.google.com/app/apikey then run:", file=sys.stderr)
        print('  export GEMINI_API_KEY="your-key"', file=sys.stderr)
        return 2

    from google import genai

    client = genai.Client(api_key=api_key)

    inputs: list = [{"type": "text", "text": args.prompt}]
    for ref_path in args.ref:
        with open(ref_path, "rb") as f:
            data = base64.b64encode(f.read()).decode("utf-8")
        ext = os.path.splitext(ref_path)[1].lower().lstrip(".") or "png"
        mime = f"image/{'jpeg' if ext in ('jpg', 'jpeg') else ext}"
        inputs.append({"type": "image", "data": data, "mime_type": mime})

    print("Generating... (usually 10-30 seconds)")
    try:
        interaction = client.interactions.create(model=args.model, input=inputs)
    except Exception as exc:  # noqa: BLE001 - show the API's own message
        print(f"ERROR from Gemini API: {exc}", file=sys.stderr)
        print("If this is a quota error (429), check your free-tier quota at https://aistudio.google.com/rate-limit", file=sys.stderr)
        return 1

    image = getattr(interaction, "output_image", None)
    if image is None or not getattr(image, "data", None):
        print("ERROR: the API returned no image.", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "wb") as f:
        f.write(base64.b64decode(image.data))
    print(f"Done: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
