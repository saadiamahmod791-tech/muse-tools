# Seedance (ByteDance) — free routes, verified and unverified

Seedance is ByteDance's video model (the one behind Jimeng/Dreamina/Dola).
Mohamed asked about it specifically. This note separates what is verified
from what is only reported, because the free numbers for ByteDance's own
apps are **not published anywhere official**.

## 1. fal.ai — the verified route (script included)

Seedance runs on fal.ai behind one `FAL_KEY`, same credit pool as Kling.
Use `../video/generate_video.py --model seedance-1-pro` (or `seedance-2.5`).

| Model | fal.ai endpoint ID | Price |
|---|---|---|
| Seedance 1.0 Pro | `fal-ai/bytedance/seedance/v1/pro/image-to-video` | ~$0.74 per 1080p 5s clip ($3.00 / 1M tokens); 720p 5s ≈ $0.32 |
| Seedance 2.5 | `bytedance/seedance-2.5/image-to-video` | $0.473/s at 720p, $1.164/s at 1080p (fal.ai's own quotes, Nov 2026) |
| Seedance 2.0 | `bytedance/seedance-2.0/image-to-video` | ~$0.30/s at 720p (third-party refs only) |

- 1.0 Pro endpoint + input schema + price: verified on fal.ai's own docs
  page (https://fal.ai/docs/model-api-reference/video-generation-api/bytedance-seedance-v1-pro-image-to-video).
  It has a real `camera_fixed` switch — ideal for the cartoon scene where
  the camera must not move. Durations 2–12 s, resolutions 480p/720p/1080p.
- 2.5 endpoint ID: from fal.ai's own guide
  (https://fal.ai/learn/tools/seedance-2-5-workflows); its input schema was
  NOT re-verified on the docs page — the script warns you and falls back
  to 1.0 Pro if it errors. 2.5 renders 4–30 s and takes up to 50 references.
- Seedance 1.0 **Lite is DEPRECATED** on fal.ai (redirects to Pro Fast,
  price changes) — deliberately NOT in the script.
- fal.ai is the most expensive Seedance reseller (about 2× ByteDance's own
  BytePlus rate). It is in this toolkit because it is the only route with a
  verified endpoint + a free signup credit, not because it is cheapest.

### Free money on fal.ai

Same as for Kling: the one-time signup credit (amount not published by
fal.ai; reports $5–$20, usually ~$10) works on Seedance too. At 720p/5s
that is roughly **30 Seedance 1.0 Pro clips** or **~20 Seedance 2.5 clips**
from one signup credit. After that, everything is pay-per-use. There is
no permanent free tier and no daily refresh.

## 2. ByteDance's own apps — daily free credits, but read the caveats

| App | What it is | Reported free allowance | Caveats |
|---|---|---|---|
| **Dreamina** (dreamina.capcut.com) | International version of Jimeng | ~120 free credits/day (reported) | Seedance 2.5 costs ~37 credits/sec at 720p, so one free day does NOT cover a full 2.5 clip. Draft on cheaper models first. |
| **Jimeng** (jimeng.jianying.com) | Chinese original, Seedance launched here first | ~80–100 daily login credits + signup gift up to 135 (reported) | **China-only**: Douyin login + real-name verification. Free clips are **watermarked**. |
| **Dola** (dola.com) | ByteDance's free global assistant app | Free daily points; ~1 free 10s Seedance 2.5 clip/day (reported) | Not available in the US, Canada or India. |
| **Doubao** (China) | ByteDance's Chinese AI app | ~5 free generations/day (reported) | Free tier is **watermarked**. China-only. |

**Verification status: NONE of these numbers is published by ByteDance.**
A free-tier dataset that tracks them (Hugging Face, Oct 2026) marks the
Jimeng figure explicitly as "not a published figure; range as reported"
and "no official statement". Treat every number above as a user report,
not a promise — check inside the app on the day you use it.

**Two deal-breakers for Mohamed's work:**

1. **Watermark.** Free clips from Jimeng/Doubao carry a visible watermark.
   He already cancelled Gyre 24/7 streaming for exactly this reason — a
   watermarked video harms his channels. Do not use watermarked free
   clips for publishing.
2. **Availability in Egypt is not verified.** Jimeng is China-only;
   Dreamina/Dola availability in Egypt is unconfirmed. Do not build a
   workflow on them until the app itself opens and works from his account.

## 3. Replicate — same model, no free tier

Seedance 2.5 is on Replicate at ByteDance's own rate (~$0.231/s at 720p),
about half of fal.ai's price — but Replicate has **no standing free tier**
(new accounts only get a limited try-for-free run of `minimax/video-01`).
Useful to know for paid use; not a free route.

## 4. What to actually use (free, in order)

1. **Google Flow** — 50 free Veo credits/day, no watermark, no card. The
   only daily-refreshing free video in this toolkit.
2. **fal.ai signup credit** — one-time ~$10, spend it on Seedance 1.0 Pro
   at 720p ($0.32 per 5s clip) for the cartoon scene / talking character
   tests.
3. **Dreamina/Dola** — only to test whether the apps open from Egypt and
   what the real daily allowance is; never publish a watermarked clip.

## Sources

- fal.ai Seedance 1.0 Pro docs (endpoint, schema, price): https://fal.ai/docs/model-api-reference/video-generation-api/bytedance-seedance-v1-pro-image-to-video
- fal.ai Seedance 1.0 Lite docs (deprecated): https://fal.ai/docs/model-api-reference/video-generation-api/bytedance-seedance-v1-lite
- fal.ai Seedance 2.5 workflows guide (endpoints, token billing): https://fal.ai/learn/tools/seedance-2-5-workflows
- Seedance 2.5 platform price comparison (fal.ai most expensive, Nov–Dec 2026): https://theseguysknow.io/seedance-pricing/ and https://quackframe.com/articles/seedance-2-5-price
- Free-tier observations dataset (Jimeng/Doubao figures marked unverified): https://huggingface.co/datasets/videofreetier/seedance-2-5-free-tier-data
- Dreamina/Jimeng explained (120 credits/day reported, 2.5 costs 37/sec): https://ylem.si/products/dreamina/
- Jimeng daily credits / watermark / China-only: https://saaspirate.com/best-free-seedance-2-platforms/
