#!/usr/bin/env python3
"""Programmatic montage with MoviePy (free, CPU-only, no keys, no spending).

Cut / join clips, add crossfades, overlay Arabic captions rendered with
Pillow+raqm (never let an AI model render Arabic text), mix audio, and
export vertical 1080x1920 video for Facebook / Instagram / TikTok Reels.

Requires: moviepy, pillow (see ../requirements.txt) and an ffmpeg binary
(system ffmpeg is used when present, otherwise MoviePy's bundled one).

Arabic fonts: pass --font with a path to a real Arabic TTF/OTF, e.g.
    Amiri-Bold.ttf  (duas)  |  Cairo Bold  (plain text)  |  El Messiri Bold (titles)
The caption renderer uses Pillow with raqm, so letters join correctly.
Draw RAW Arabic text - never use arabic_reshaper or python-bidi here.

Examples:
    # Cut 10-25s out of a clip
    python edit_video.py cut --in long.mp4 --start 10 --end 25 --out cut.mp4

    # Join clips with a 0.5s crossfade, vertical 1080x1920 output
    python edit_video.py join --clips a.mp4 b.mp4 c.mp4 --crossfade 0.5 --out joined.mp4

    # Burn an Arabic caption onto a clip (shows 2s -> 6s)
    python edit_video.py caption --in clip.mp4 --text "اللهم إنك عفو تحب العفو فاعف عني" --font Amiri-Bold.ttf --size 64 --start 2 --end 6 --out captioned.mp4

    # Mix a voiceover over a silent clip (voice at 100%, fade out last 1s)
    python edit_video.py audio --in silent.mp4 --audio voiceover.wav --out final.mp4

    # Convert any clip to vertical 1080x1920 (cover-crop, no black bars)
    python edit_video.py vertical --in clip.mp4 --out vertical.mp4
"""

import argparse
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont, features

VIDEO_SIZE = (1080, 1920)


def _moviepy():
    import moviepy as mp
    return mp


def load_clip(path):
    from moviepy import VideoFileClip
    return VideoFileClip(path)


def render_caption_png(text, font_path, font_size, out_path, fill=(255, 255, 255),
                       stroke_width=4, stroke_fill=(0, 0, 0), max_width=1000,
                       padding=24):
    """Render Arabic text to a transparent PNG with Pillow+raqm.

    Returns (width, height). Raises if the font cannot be loaded.
    """
    if not features.check("raqm"):
        raise RuntimeError("Pillow was built without raqm - Arabic shaping will be wrong.")
    font = ImageFont.truetype(font_path, font_size)
    probe = Image.new("RGBA", (10, 10))
    d = ImageDraw.Draw(probe)
    # Wrap by words so long duas stay inside max_width.
    words, lines, current = text.split(), [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if d.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    ascent, descent = font.getmetrics()
    line_height = ascent + descent + 8
    width = max(d.textlength(line, font=font) for line in lines)
    height = line_height * len(lines)
    img = Image.new("RGBA", (int(width) + padding * 2, int(height) + padding * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    y = padding
    for line in lines:
        d.text((padding, y), line, font=font, fill=fill + (255,),
               stroke_width=stroke_width, stroke_fill=stroke_fill + (255,))
        y += line_height
    img.save(out_path)
    return img.size


def verticalize(clip, size=VIDEO_SIZE):
    """Cover-crop + resize a clip to vertical size (no black bars)."""
    from moviepy import vfx
    target_w, target_h = size
    w, h = clip.size
    scale = max(target_w / w, target_h / h)
    clip = clip.resized((round(w * scale), round(h * scale)))
    return clip.cropped(x_center=clip.w / 2, y_center=clip.h / 2,
                        width=target_w, height=target_h)


def write(clip, out_path, fps=30):
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    clip.write_videofile(out_path, codec="libx264", audio_codec="aac",
                         fps=fps, preset="medium", logger=None)
    print(f"Done: {out_path}")


def cmd_cut(args):
    clip = load_clip(args.input)
    sub = clip.subclipped(args.start, args.end)
    write(sub, args.out, fps=args.fps)
    clip.close()
    return 0


def cmd_join(args):
    from moviepy import concatenate_videoclips, vfx
    clips = []
    for path in args.clips:
        c = verticalize(load_clip(path)) if args.vertical else load_clip(path)
        if args.crossfade > 0:
            c = c.with_effects([vfx.CrossFadeIn(args.crossfade)])
        clips.append(c)
    joined = concatenate_videoclips(clips, method="compose")
    write(joined, args.out, fps=args.fps)
    return 0


def cmd_caption(args):
    from moviepy import CompositeVideoClip, ImageClip
    clip = load_clip(args.input)
    png = os.path.join(os.path.dirname(os.path.abspath(args.out)), "_caption.png")
    w, h = render_caption_png(args.text, args.font, args.size, png,
                              fill=tuple(args.color), stroke_width=args.stroke)
    cap = (ImageClip(png)
           .with_duration(args.end - args.start)
           .with_start(args.start)
           .with_position(("center", args.y if args.y is not None else clip.h - h - 120)))
    out = CompositeVideoClip([clip, cap])
    write(out, args.out, fps=args.fps)
    return 0


def cmd_audio(args):
    from moviepy import AudioFileClip
    from moviepy.audio import fx as afx
    clip = load_clip(args.input)
    audio = AudioFileClip(args.audio)
    if args.fade_out > 0:
        audio = audio.with_effects([afx.AudioFadeOut(args.fade_out)])
    out = clip.with_audio(audio.with_volume_scaled(args.volume))
    write(out, args.out, fps=args.fps)
    return 0


def cmd_vertical(args):
    clip = load_clip(args.input)
    write(verticalize(clip), args.out, fps=args.fps)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Montage tool: cut/join/caption/audio/vertical (MoviePy, free).")
    sub = ap.add_subparsers(dest="command", required=True)

    p = sub.add_parser("cut", help="Cut a time range out of a clip.")
    p.add_argument("--in", dest="input", required=True)
    p.add_argument("--start", type=float, required=True)
    p.add_argument("--end", type=float, required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--fps", type=int, default=30)

    p = sub.add_parser("join", help="Join clips with optional crossfade.")
    p.add_argument("--clips", nargs="+", required=True)
    p.add_argument("--crossfade", type=float, default=0.0)
    p.add_argument("--vertical", action="store_true", help="Convert every clip to 1080x1920 first.")
    p.add_argument("--out", required=True)
    p.add_argument("--fps", type=int, default=30)

    p = sub.add_parser("caption", help="Burn an Arabic caption onto a clip (Pillow+raqm).")
    p.add_argument("--in", dest="input", required=True)
    p.add_argument("--text", required=True, help="Arabic text, exactly as it must appear.")
    p.add_argument("--font", required=True, help="Path to an Arabic TTF/OTF font (e.g. Amiri-Bold.ttf).")
    p.add_argument("--size", type=int, default=64)
    p.add_argument("--color", type=int, nargs=3, default=[255, 255, 255], help="RGB text color, e.g. 255 233 168 for gold.")
    p.add_argument("--stroke", type=int, default=4, help="Dark outline width (readability).")
    p.add_argument("--start", type=float, default=0)
    p.add_argument("--end", type=float, required=True)
    p.add_argument("--y", type=int, default=None, help="Top position in px (default: near the bottom).")
    p.add_argument("--out", required=True)
    p.add_argument("--fps", type=int, default=30)

    p = sub.add_parser("audio", help="Mix an audio track over a clip.")
    p.add_argument("--in", dest="input", required=True)
    p.add_argument("--audio", required=True)
    p.add_argument("--volume", type=float, default=1.0)
    p.add_argument("--fade-out", type=float, default=0.0, help="Fade-out seconds at the end.")
    p.add_argument("--out", required=True)
    p.add_argument("--fps", type=int, default=30)

    p = sub.add_parser("vertical", help="Convert a clip to vertical 1080x1920.")
    p.add_argument("--in", dest="input", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--fps", type=int, default=30)

    args = ap.parse_args()
    funcs = {"cut": cmd_cut, "join": cmd_join, "caption": cmd_caption,
             "audio": cmd_audio, "vertical": cmd_vertical}
    return funcs[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
