# Veo 3.1 via the Gemini API — model IDs, prices, and why it is NOT free

## The short answer

There is **no free tier for Veo in the Gemini API**. Every call is billed,
even the first one, and a free-tier key is rejected for video requests.
If you want Veo for free, use Google Flow (50 credits/day) — see
`../flow/FLOW.md` — or Google Vids / YouTube Shorts (below).

## Model IDs (Gemini API, verified Dec 2026)

| Tier | Model ID | Price (audio included) |
|---|---|---|
| Standard | `veo-3.1-generate-preview` | $0.40/s at 720p/1080p, $0.60/s at 4K |
| Fast | `veo-3.1-fast-generate-preview` | $0.10/s at 720p, $0.12/s at 1080p, $0.30/s at 4K |
| Lite | `veo-3.1-lite-generate-preview` | $0.05/s at 720p, $0.08/s at 1080p, no 4K |

- One 8-second 1080p clip: Lite $0.64, Fast $0.96, Standard $3.20.
- Clips are 4, 6 or 8 seconds; 1080p/4K require 8 s. Aspect 16:9 or 9:16.
- All three are **preview** endpoints. Google's deprecations page already
  named `gemini-omni-1.1-flash` as the replacement, so pin the exact ID and
  expect them to be retired — the replacement is Omni, not Veo.
- Google's own pricing page lists the Free Tier column as **"Not available"**
  for all three Veo 3.1 variants (quoted by three independent write-ups that
  checked the page in Oct–Nov 2026; the page itself renders the video section
  dynamically, so this file cites those checks).
- Gemini Omni Flash video via the API is also paid-only: Google's official
  rate-limits page lists the Free tier for `gemini-omni-1.2-flash` as
  "Not supported".

## No script for Veo in this toolkit — on purpose

Because Veo costs money on every API call, no `generate_video_veo.py` is
included. If you ever enable billing and want one, the call pattern is the
standard Gemini API video flow (async operation, poll until done):

```python
from google import genai
client = genai.Client(api_key="...")  # billing must be enabled
op = client.models.generate_videos(
    model="veo-3.1-lite-generate-preview",
    prompt="...",
    config={"aspect_ratio": "9:16", "resolution": "720p"},
)
while not op.done:
    time.sleep(10)
    op = client.operations.get(op)
op.result.generated_videos[0].video.save("clip.mp4")
```

Do NOT run this on a free-tier key — it will be rejected, and enabling
billing is a deliberate, paid decision. Verify the model IDs and prices on
https://ai.google.dev/gemini-api/docs/pricing before any paid use.

## Where Veo IS free (consumer surfaces, manual, no API)

| Route | Free allowance | Notes |
|---|---|---|
| **Google Flow** | 50 credits/day = ~5 Veo 3.1 Lite clips (8s, 720p) | Best free Veo. See `../flow/FLOW.md`. Fast, Quality and Omni 1.1 retire 7 Dec 2026 (per Flow's own UI). Peak hours 2–5 PM UTC may block free users. |
| **Google Vids** | A few AI clips/month for personal accounts (10/month at the Apr 2026 announcement; a Dec 2026 check says 3/month) | Browser editor, not an API. Current versions are powered by Omni, not Veo — verify in the app. |
| **YouTube Shorts** | Free Veo clips up to 10 s, in the YouTube app | Veo 3 Fast, in-app only. Not available in the EU area. |
| **Gemini app** | **None — video is locked on free accounts** | "To use this feature with a personal account, you must have a Google AI plan" (Gemini Apps Help, Nov 2026). Tested with a free account 20 Nov 2026: Create video showed a lock. Video in the app now runs on Gemini Omni, not Veo, and needs a plan. |

## Sources

- Google Gemini API pricing (Veo free tier "Not available"): https://ai.google.dev/gemini-api/docs/pricing
- Google Gemini API rate limits (Omni Flash free tier "Not supported"): https://ai.google.dev/gemini-api/docs/rate-limits
- Veo 3.1 API model IDs + prices + no free tier: https://www.layer3labs.io/guides/veo-3-pricing and https://kompozy.io/how-to/use-the-gemini-veo-3-1-api
- Gemini app video locked on free accounts (tested 20 Nov 2026): https://www.ai-toolbox.co/gemini-management-and-productivity/how-to-make-ai-videos-gemini-flow-2026
- Google Vids free allowance: http://itechguides.com/you-can-now-create-ai-videos-using-google-geminis-veo-3-for-free-but-not-in-the-free-gemini-app/
- YouTube Shorts free Veo + student plans: https://www.saastrials.com/guides/veo-3-free
