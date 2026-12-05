# Google Flow — free video, manual tool (no API)

Google Flow is Google's web app for AI video (labs.google/flow). It has NO
public API, so nothing in this toolkit can call it — you use it in the
browser, by hand. It is still the best FREE video option in this toolkit,
because its free allowance refreshes every day.

## Free allowance (verified Dec 2026 from Google's own Flow help pages,
## via three independent write-ups that all cite them)

- **50 free credits per day, every account, no subscription, no card.**
  Unused credits never roll over. The next 50 arrive the day after your
  first generation (not at midnight).
- **Veo 3.1 Lite: 10 credits** per 4, 6 or 8-second clip at 720p → **5 clips
  a day**. This is the free workhorse.
- **Gemini Omni Flash 1.2: 1 credit/second at 360p, 3/second at 720p**,
  clips up to 10 seconds (a 10s 720p clip = 30 credits).
- **Veo 3.1 Fast (20 credits) retired on 5 December 2026. Veo 3.1 Quality
  costs 100 credits — out of reach on the free 50.**
- **Peak hours (~2–5 PM UTC): free accounts may be blocked from video
  generation entirely.** Generate in the morning (Cairo time) instead.
- No video extension or upscaling on the free tier; clips stay 720p.

## Free images inside Flow (no Google AI plan)

- Nano Banana Pro: up to **20 images/day**
- Nano Banana 2.1 + Nano Banana 2 Lite: up to **400 images/day, combined**

## How to use it for Mohamed's videos

1. Open Flow, start from a still image (Frames to Video) or a text prompt.
2. Keep clips short (4–8 s) — that is all Lite gives you, and it matches
   the way Reels are built here (short scenes joined in montage).
3. Generate SILENT. Veo's audio is English-first and cannot do Arabic
   dialogue well; add the Arabic voiceover with `montage/edit_video.py`.
4. Never ask Veo/Flow to render Arabic text — it garbles it. Add Arabic
   captions afterwards with Pillow+raqm (same script).
5. Download each clip, then join + caption + mix audio locally (free, CPU).

## What Flow cannot do

- No API, no automation, no batch runs — one clip at a time, by hand.
- No 1080p/4K, no extension, no upscaling without a paid Google AI plan.
- No free tier for Veo through the Gemini API or Google Cloud — the API
  route is paid-only. Flow's daily 50 credits are the only free Veo.
