#!/usr/bin/env python3
"""Lip-sync a video to an audio track with fal.ai LatentSync.

Takes a VIDEO with a visible face (not a photo) + an audio file (voiceover)
and returns the same video with the mouth moving to match the audio.
This is the step that makes a talking character: first animate a photo into
a silent video (video/generate_video.py), then run this script with the
Arabic voiceover.

Setup:
    export FAL_KEY="your-fal-api-key"     # from https://fal.ai/dashboard/keys
    # NEVER put the key in this file or commit it. Use env vars only.

Examples:
    python lipsync.py --video mohamed-silent.mp4 --audio voiceover.wav --output talking.mp4 --dry-run
    python lipsync.py --video mohamed-silent.mp4 --audio voiceover.wav --output talking.mp4 --yes

Model (verified 2026-12-05):
    fal-ai/latentsync - LatentSync (ByteDance), video-to-video lip sync.
    Endpoint + inputs (video_url, audio_url, guidance_scale, seed, loop_mode):
        https://fal.ai/models/fal-ai/latentsync
    Price: fal.ai's provider page lists $0.20 for videos up to 40 seconds,
    then $0.005 per output second after that (checked May 2026); other
    catalogs list $0.005/s flat. The estimate below uses the $0.20-base
    formula - CONFIRM the current price on the fal.ai model page before
    budgeting a long video. Either way it is the cheapest verified lip-sync
    route (a 10-second clip costs about $0.20).

For a talking character FROM A PHOTO (no video yet), see LIPSYNC.md.
"""

import argparse
import os
import subprocess
import sys

import fal_client
import requests

ENDPOINT = "fal-ai/latentsync"


def video_duration_seconds(path: str) -> float | None:
    """Duration via ffprobe (system ffmpeg). Returns None if unavailable."""
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            capture_output=True, text=True, timeout=30,
        )
        return float(out.stdout.strip())
    except Exception:
        return None


def estimate_cost(seconds: float) -> float:
    # fal.ai provider page (May 2026 check): $0.20 up to 40s, then $0.005/s.
    if seconds <= 40:
        return 0.20
    return round(0.20 + 0.005 * (seconds - 40), 4)


def main() -> int:
    ap = argparse.ArgumentParser(description="Lip-sync a video to audio with LatentSync (fal.ai).")
    ap.add_argument("--video", required=True, help="Local video file (face visible, front-facing) or http(s) URL.")
    ap.add_argument("--audio", required=True, help="Local audio file (wav/mp3/m4a) or http(s) URL.")
    ap.add_argument("--output", default="output/talking.mp4", help="Output path (default output/talking.mp4).")
    ap.add_argument("--seconds", type=float, default=None, help="Video length in seconds (auto-detected with ffprobe if omitted).")
    ap.add_argument("--loop-mode", default="loop", choices=["loop", "pingpong"], help="What to do if audio is longer than video (default loop).")
    ap.add_argument("--dry-run", action="store_true", help="Print the estimated cost and exit (no key needed).")
    ap.add_argument("--yes", action="store_true", help="Skip the confirmation prompt.")
    args = ap.parse_args()

    seconds = args.seconds
    if seconds is None and not args.video.startswith(("http://", "https://")):
        seconds = video_duration_seconds(args.video)
    if seconds is None:
        print("ERROR: could not detect video length (ffprobe missing?) - pass --seconds N.", file=sys.stderr)
        return 2

    cost = estimate_cost(seconds)
    print(f"Video: {args.video}  ({seconds:.1f}s)")
    print(f"Audio: {args.audio}")
    print(f"ESTIMATED COST: about ${cost:.2f}  (LatentSync, fal.ai - verify current price on the model page)")
    if args.dry_run:
        print("(dry run - nothing was sent, no key needed)")
        return 0

    if not os.environ.get("FAL_KEY"):
        print("ERROR: FAL_KEY is not set. Run: export FAL_KEY=\"your-key\"  (get one at https://fal.ai/dashboard/keys)", file=sys.stderr)
        return 2

    if not args.yes:
        answer = input(f"Run lip-sync for about ${cost:.2f}? [y/N] ").strip().lower()
        if answer not in ("y", "yes"):
            print("Cancelled - nothing was spent.")
            return 0

    def to_url(path: str) -> str:
        if path.startswith(("http://", "https://")):
            return path
        print(f"Uploading: {path}")
        return fal_client.upload_file(path)

    print("Running LatentSync... (usually 1-3 minutes)")
    result = fal_client.subscribe(
        ENDPOINT,
        arguments={
            "video_url": to_url(args.video),
            "audio_url": to_url(args.audio),
            "guidance_scale": 1,
            "loop_mode": args.loop_mode,
        },
    )
    video_url = result.get("video", {}).get("url")
    if not video_url:
        print("ERROR: no video URL in result:", result, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    print(f"Downloading to {args.output} ...")
    resp = requests.get(video_url, timeout=600)
    resp.raise_for_status()
    with open(args.output, "wb") as f:
        f.write(resp.content)
    print(f"Done: {args.output}  (spent about ${cost:.2f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
