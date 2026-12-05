#!/usr/bin/env python3
"""Image-to-video / text-to-video with fal.ai (Kling + Seedance models).

Runs on fal.ai's servers - no GPU needed on this machine.
Costs money per second (pay-per-use). The script ALWAYS prints the
estimated cost first and only runs when you confirm with --yes
(or answer "y" at the prompt). Use --dry-run to see the cost only.

Setup:
    export FAL_KEY="your-fal-api-key"     # from https://fal.ai/dashboard/keys
    # NEVER put the key in this file or commit it. Use env vars only.

Examples:
    # Animate a still photo, 5s, vertical 9:16, silent (add Arabic voice later)
    python generate_video.py --image scene7.png --prompt "The mother turns her head slowly and speaks, warm living room, fixed camera, no camera movement" --duration 5 --aspect 9:16 --no-audio

    # Seedance 1.0 Pro, fixed camera (best for the cartoon scene - the camera
    # literally does not move), 720p, 5s - about $0.27
    python generate_video.py --image scene7.png --prompt "The mother turns her head slowly and speaks, warm living room" --model seedance-1-pro --duration 5 --aspect 9:16 --resolution 720p --fixed-camera

    # Same, but ask for the price only
    python generate_video.py --image scene7.png --prompt "..." --model seedance-1-pro --duration 5 --aspect 9:16 --resolution 720p --dry-run

    # Text-to-video (no start image)
    python generate_video.py --prompt "Golden particles float over a dark library, cinematic" --duration 5 --aspect 9:16 --model kling-2.6-pro --no-audio

Models (verified 2026-12-05):
    kling-2.6-pro (default)
        image-to-video: fal-ai/kling-video/v2.6/pro/image-to-video
        text-to-video:  fal-ai/kling-video/v2.6/pro/text-to-video
        $0.07/s silent, $0.14/s with audio. Durations 5 or 10 s.
        Source: https://fal.ai/docs/model-api-reference/video-generation-api/kling-video-v2.6-pro
        NOTE: native audio speaks English/Chinese only; other languages are
        auto-translated to English. For ARABIC dialogue, generate SILENT
        (--no-audio) and add the Arabic voiceover with montage/edit_video.py.
    kling-v3-pro
        image-to-video: fal-ai/kling-video/v3/pro/image-to-video
        $0.112/s silent, $0.168/s with audio. Durations 5 or 10 s.
        Source: endpoint ID + prices from https://fal.ai/learn/devs/kling-4-0-vs-kling-3-0
        (input schema not re-verified on the docs page - if it errors, use 2.6-pro).
    seedance-1-pro  (ByteDance Seedance 1.0 Pro - VERIFIED on fal.ai's own docs)
        image-to-video: fal-ai/bytedance/seedance/v1/pro/image-to-video
        text-to-video:  fal-ai/bytedance/seedance/v1/pro/text-to-video
        (text endpoint follows fal.ai's documented Lite pattern; not
        re-verified on the Pro docs page - image-to-video is the verified one)
        Billed per video token: $2.50 per 1M tokens (verified live Dec 5, 2026).
        tokens = width x height x 24fps x seconds / 1024
        => 720p 5s = ~$0.27, 720p 10s = ~$0.54, 1080p 5s = ~$0.61, 1080p 10s = ~$1.22
        Durations 2-12 s. Has a real --fixed-camera switch (Scene 7 needs it).
        Native audio is baked in (no silent switch) - replace the audio track
        in montage/edit_video.py when you need clean Arabic voiceover.
        Source: https://fal.ai/docs/model-api-reference/video-generation-api/bytedance-seedance-v1-pro-image-to-video
        NOTE: Seedance 1.0 Lite (fal-ai/bytedance/seedance/v1/lite/...)
        is DEPRECATED on fal.ai and redirects to Pro Fast - NOT in this script.
    seedance-2.5  (ByteDance's current flagship)
        image-to-video: bytedance/seedance-2.5/image-to-video
        (endpoint ID from fal.ai's own guide https://fal.ai/learn/tools/seedance-2-5-workflows;
        input schema ASSUMED same as 1.0 Pro - if it errors, use seedance-1-pro)
        $0.473/s at 720p, $1.164/s at 1080p (fal.ai's own quotes, Nov 2026).
        Durations 4-30 s. Also has reference-to-video (up to 50 references).
    Kling 4.0 is NOT included: fal.ai says its API access is "coming soon".

FREE ROUTES for these models: there is NO free money on fal.ai anymore -
verified Dec 5, 2026: a new account has $0.00 balance and no signup credit;
the API refuses with 403 'Exhausted balance' until you top up ($10 minimum).
The website's 2 free video generations/day cover selected models only
(Grok Imagine) - NOT Seedance/Kling. See ../README.md and
../seedance/SEEDANCE.md for the full free-routes picture (Flow, Grok
Imagine, Vids, YouTube Shorts, Dreamina/Jimeng/Dola).

Arabic text rule: NEVER ask a video model to render Arabic text - it garbles
it. Generate the video without text, then add Arabic captions with
Pillow+raqm in montage/edit_video.py.
"""

import argparse
import os
import sys

import fal_client
import requests

# Pixels per resolution (landscape; vertical swaps w/h, same token count).
RESOLUTION_PIXELS = {
    "480p": (854, 480),
    "720p": (1280, 720),
    "1080p": (1920, 1080),
}

MODELS = {
    "kling-2.6-pro": {
        "label": "Kling 2.6 Pro",
        "image_to_video": "fal-ai/kling-video/v2.6/pro/image-to-video",
        "text_to_video": "fal-ai/kling-video/v2.6/pro/text-to-video",
        "pricing": "per_second",
        "rate_no_audio": 0.07,
        "rate_audio": 0.14,
        "durations": [5, 10],
        "aspects": ["16:9", "9:16", "1:1"],
    },
    "kling-v3-pro": {
        "label": "Kling 3.0 Pro",
        "image_to_video": "fal-ai/kling-video/v3/pro/image-to-video",
        "text_to_video": None,
        "pricing": "per_second",
        "rate_no_audio": 0.112,
        "rate_audio": 0.168,
        "durations": [5, 10],
        "aspects": ["16:9", "9:16", "1:1"],
    },
    "seedance-1-pro": {
        "label": "Seedance 1.0 Pro (ByteDance)",
        "image_to_video": "fal-ai/bytedance/seedance/v1/pro/image-to-video",
        "text_to_video": "fal-ai/bytedance/seedance/v1/pro/text-to-video",
        "pricing": "tokens",
        "price_per_million_tokens": 2.50,
        "durations": list(range(2, 13)),
        "aspects": ["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"],
    },
    "seedance-2.5": {
        "label": "Seedance 2.5 (ByteDance) - schema assumed, see docstring",
        "image_to_video": "bytedance/seedance-2.5/image-to-video",
        "text_to_video": "bytedance/seedance-2.5/text-to-video",
        "pricing": "per_second",
        "rate_no_audio": 0.473,   # 720p fal.ai quote; 1080p is $1.164/s
        "rate_audio": 0.473,      # Seedance bakes audio in; same rate either way
        "rate_1080p": 1.164,
        "durations": list(range(4, 31)),
        "aspects": ["16:9", "9:16", "1:1"],
    },
}


def estimate(model: dict, duration: int, audio: bool, resolution: str) -> float:
    if model["pricing"] == "tokens":
        w, h = RESOLUTION_PIXELS[resolution]
        tokens = w * h * 24 * duration / 1024
        return round(tokens / 1_000_000 * model["price_per_million_tokens"], 4)
    rate = model["rate_audio"] if audio else model["rate_no_audio"]
    if model.get("rate_1080p") and resolution == "1080p":
        rate = model["rate_1080p"]
    return round(duration * rate, 4)


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate video with fal.ai (Kling / Seedance).")
    ap.add_argument("--image", help="Local image path or http(s) URL (start frame). Omit for text-to-video.")
    ap.add_argument("--prompt", required=True, help="Motion/scene prompt in English. Describe movement, camera (fixed!), mood. No Arabic text.")
    ap.add_argument("--duration", type=int, default=5, help="Clip length in seconds (Kling 5/10; Seedance 1.0 Pro 2-12; Seedance 2.5 4-30).")
    ap.add_argument("--aspect", default="9:16", choices=["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"], help="Aspect ratio (default 9:16 vertical).")
    ap.add_argument("--resolution", default="720p", choices=["480p", "720p", "1080p"], help="Resolution (Seedance only; Kling ignores it). Default 720p.")
    ap.add_argument("--fixed-camera", action="store_true", help="Lock the camera (Seedance only - ideal for the cartoon scene).")
    ap.add_argument("--model", default="kling-2.6-pro", choices=list(MODELS), help="Model (default kling-2.6-pro).")
    ap.add_argument("--no-audio", action="store_true", help="Generate silent (Kling only; Seedance always bakes in its own sound).")
    ap.add_argument("--output", default="output", help="Output directory (default ./output).")
    ap.add_argument("--name", default="clip", help="Output file name without extension (default 'clip').")
    ap.add_argument("--dry-run", action="store_true", help="Print the estimated cost and exit (no key needed).")
    ap.add_argument("--yes", action="store_true", help="Skip the confirmation prompt.")
    args = ap.parse_args()

    model = MODELS[args.model]
    if args.duration not in model["durations"]:
        print(f"ERROR: --duration {args.duration} is not allowed for {model['label']}. "
              f"Allowed: {model['durations'][0]}-{model['durations'][-1]}s.", file=sys.stderr)
        return 2
    if args.aspect not in model["aspects"]:
        print(f"ERROR: --aspect {args.aspect} is not allowed for {model['label']}. "
              f"Allowed: {', '.join(model['aspects'])}.", file=sys.stderr)
        return 2

    audio = not args.no_audio
    cost = estimate(model, args.duration, audio, args.resolution)

    endpoint = model["image_to_video"] if args.image else model["text_to_video"]
    if endpoint is None:
        print(f"ERROR: model '{args.model}' has no verified text-to-video endpoint. Use kling-2.6-pro.", file=sys.stderr)
        return 2

    print(f"Model:    {model['label']}  ({endpoint})")
    print(f"Duration: {args.duration}s   Aspect: {args.aspect}   Resolution: {args.resolution}   Audio: {'on' if audio else 'off (silent)'}")
    if args.fixed_camera:
        print("Camera:   FIXED")
    print(f"ESTIMATED COST: ${cost:.2f}")
    if args.model == "seedance-2.5":
        print("NOTE: Seedance 2.5's input schema was not re-verified on fal.ai's docs page.")
        print("      If this call errors, fall back to --model seedance-1-pro.")
    if args.dry_run:
        print("(dry run - nothing was sent, no key needed)")
        return 0

    if not os.environ.get("FAL_KEY"):
        print("ERROR: FAL_KEY is not set. Run: export FAL_KEY=\"your-key\"  (get one at https://fal.ai/dashboard/keys)", file=sys.stderr)
        return 2

    if not args.yes:
        answer = input(f"Generate this clip for about ${cost:.2f}? [y/N] ").strip().lower()
        if answer not in ("y", "yes"):
            print("Cancelled - nothing was spent.")
            return 0

    is_seedance = args.model.startswith("seedance")
    if is_seedance:
        arguments = {
            "prompt": args.prompt,
            "duration": str(args.duration),
            "aspect_ratio": args.aspect,
            "resolution": args.resolution,
            "camera_fixed": bool(args.fixed_camera),
        }
    else:
        arguments = {
            "prompt": args.prompt,
            "duration": str(args.duration),
            "aspect_ratio": args.aspect,
            "negative_prompt": "blur, distort, and low quality",
            "generate_audio": audio,
        }
    if args.image:
        if args.image.startswith(("http://", "https://")):
            arguments["image_url"] = args.image
        else:
            print(f"Uploading start image: {args.image}")
            arguments["image_url"] = fal_client.upload_file(args.image)

    print("Generating... (this usually takes 1-3 minutes)")
    result = fal_client.subscribe(endpoint, arguments=arguments)
    video_url = result.get("video", {}).get("url")
    if not video_url:
        print("ERROR: no video URL in result:", result, file=sys.stderr)
        return 1

    os.makedirs(args.output, exist_ok=True)
    out_path = os.path.join(args.output, f"{args.name}.mp4")
    print(f"Downloading to {out_path} ...")
    resp = requests.get(video_url, timeout=300)
    resp.raise_for_status()
    with open(out_path, "wb") as f:
        f.write(resp.content)
    print(f"Done: {out_path}  (spent about ${cost:.2f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
