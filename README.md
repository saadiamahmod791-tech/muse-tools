# عدة أدوات الفيديو والصور والمونتاج — مجانية فقط

عدة بداية لمحمد: توليد فيديو وصور ومونتاج لقناة يوتيوب وصفحات فيسبوك
الإسلامية، بأدوات مجانية رسمية فقط — بدون اشتراكات وبدون مفاتيح مسروقة.

> **القاعدة الذهبية للنص العربي:** لا تطلب من أي نموذج ذكاء اصطناعي كتابة
> نص عربي أبدًا — كل النماذج تُشوّه الحروف العربية. ولّد الفيديو/الصورة
> **بدون نص**، ثم أضف النص العربي بعدها بـ Pillow مع raqm (موجود في
> `montage/edit_video.py`).

> **قاعدة المجاني فقط:** كل شيء هنا يعمل بمفاتيحك أنت، من حساباتك أنت،
> وبخطط مجانية رسمية. لا توجد مفاتيح مشتركة أو مسربة في هذه العدة، ولا
> نستخدمها أبدًا (انظر قسم "لماذا لا نستخدم مفاتيح مشتركة" بالأسفل).

---

## ١. الخيارات المجانية — الملخص

| الشيء | أين | المجاني يعطي | حدوده |
|---|---|---|---|
| صور Nano Banana (خلفيات) | مفتاح Gemini API مجاني من Google AI Studio | مفتاح مجاني بدون بطاقة؛ حصة الصور تظهر في صفحة الحصص بـ AI Studio (تقارير متضاربة ٥٠–١٠٠٠ صورة/يوم لأن جوجل تغيّرها) | Nano Banana Pro مدفوع فقط عبر الـAPI. كل الصور تحمل علامة SynthID غير مرئية |
| فيديو Veo (قصير) | Google Flow (موقع، يدويًا) | **٥٠ كريدت كل يوم** = ٥ مقاطع Veo 3.1 Lite (٨ ثوانٍ، 720p) | لا API، لا ترحيل للكريدت، وقد يُحجب وقت الذروة (٢–٥ عصرًا بتوقيت UTC). Fast انتهى ٥ ديسمبر ٢٠٢٦ |
| فيديو Veo عبر API | مفتاح Gemini API | **لا يوجد مجاني إطلاقًا** — كل الموديلات مدفوعة، والمفتاح المجاني يُرفَض | Lite ٠٫٠٥ دولار/ثانية، Fast ٠٫١٠، Standard ٠٫٤٠ (انظر `gemini/VEO.md`) |
| فيديو Seedance | fal.ai (رصيد التسجيل لمرة واحدة) | رصيد تسجيل (~١٠ دولار غالبًا) = ~٣٠ مقطع Seedance 1.0 Pro بـ720p/٥ ثوانٍ | بعدها مدفوع. لا خطة مجانية دائمة (انظر `seedance/SEEDANCE.md`) |
| فيديو Seedance | تطبيقات بايت دانس (Dreamina / Jimeng / Dola) | كريدت يومي مجاني حسب التقارير (Dreamina ~١٢٠/يوم) | الأرقام غير منشورة رسميًا، والمقاطع المجانية عليها **علامة مائية**، والتوفر في مصر غير مؤكد — لا تنشر منها |
| فيديو Kling + مزامنة شفاه | fal.ai (مدفوع لكل استخدام) | رصيد تسجيل لمرة واحدة (المبلغ غير منشور رسميًا؛ تقارير ٥–٢٠ دولار، غالبًا ١٠) | بعدها كل شيء مدفوع. لا توجد خطة مجانية دائمة |
| صور Runway | Runway (متصل بالفعل) | ٤٨٠ كريدت متبقية في الخطة المجانية — صور فقط | الفيديو مقفول بالخطة المدفوعة |
| مونتاج (قص/دمج/نص/صوت) | ffmpeg + MoviePy على جهازك | مجاني للأبد، بدون مفاتيح | يحتاج وقت معالجة على CPU فقط |

## ٢. الأدوات في هذه العدة

| الأداة | ماذا تفعل | التكلفة |
|---|---|---|
| `video/generate_video.py` | تحويل صورة إلى فيديو / نص إلى فيديو عبر fal.ai (Kling 2.6 Pro افتراضيًا، ٥ أو ١٠ ثوانٍ، 9:16) — يطبع السعر قبل التشغيل. يدعم أيضًا Seedance 1.0 Pro و2.5 (مع `--fixed-camera` لتثبيت الكاميرا) | Kling: ٠٫٠٧ دولار/ثانية صامت، ٠٫١٤ بالصوت (٥ ثوانٍ بالصوت = ٠٫٧٠ دولار). Seedance 1.0 Pro: 720p/٥ ثوانٍ ≈ ٠٫٣٢ دولار |
| `gemini/VEO.md` | ملاحظة: موديلات Veo 3.1 في الـAPI وأسعارها، ولماذا لا يوجد مجاني، وأين Veo مجاني فعلًا (Flow / Vids / Shorts) | — |
| `seedance/SEEDANCE.md` | ملاحظة: كل الطرق المجانية لـSeedance — fal.ai الموثّق وتطبيقات بايت دانس غير المؤكدة والعلامة المائية | — |
| `video/lipsync.py` | مزامنة شفاه فيديو مع تعليق صوتي عربي (LatentSync) | حوالي ٠٫٢٠ دولار للمقطع حتى ٤٠ ثانية |
| `video/LIPSYNC.md` | شرح مسار الشخصية المتكلمة + بدائل الصورة-إلى-كلام | — |
| `gemini/generate_image.py` | توليد/تعديل صور Nano Banana بمفتاح Gemini المجاني | مجاني ضمن الحصة؛ Pro مدفوع فقط |
| `montage/edit_video.py` | قص، دمج مع تلاشي، نص عربي (Pillow+raqm)، مزج صوت، تحويل إلى 1080×1920 | مجاني |
| `flow/FLOW.md` | دليل Google Flow اليدوي (٥٠ كريدت/يوم) | مجاني |
| `requirements.txt` | `fal-client`, `google-genai`, `moviepy`, `pillow`, `requests` | — |

## ٣. التثبيت

```bash
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

يحتاج `montage/edit_video.py` إلى ffmpeg (مثبت على الجهاز هنا). ملفات
الفيديو/الصوت الناتجة تذهب إلى `output/` (مستثناة من git).

## ٤. المفاتيح — في متغيرات بيئة فقط، أبدًا في الكود

```bash
export FAL_KEY="..."        # من https://fal.ai/dashboard/keys
export GEMINI_API_KEY="..." # من https://aistudio.google.com/app/apikey
```

- مفتاح Gemini: افتح الرابط، سجّل دخول بحساب جوجل، اضغط "Create API key".
  مجاني وبدون بطاقة. **لا تعطِ مفتاحك لأي شخص ولا تضعه في أي ريبو.**
- مفتاح fal.ai: من لوحة التحكم بعد التسجيل. يُخصم من رصيدك فقط عند نجاح
  التوليد؛ الطلبات الفاشلة لا تُحسب.

## ٥. التكاليف المؤكدة (تم التحقق ٥ ديسمبر ٢٠٢٦)

- Kling 2.6 Pro عبر fal.ai: ٠٫٠٧ دولار/ثانية بدون صوت، ٠٫١٤ بالصوت.
  ملاحظة: الصوت المدمج إنجليزي/صيني فقط — الحوار العربي يُسجَّل ويُضاف
  في المونتاج.
- Kling 3.0 Pro عبر fal.ai: ٠٫١١٢ بدون صوت، ٠٫١٦٨ بالصوت (1080p).
- LatentSync عبر fal.ai: حوالي ٠٫٢٠ دولار حتى ٤٠ ثانية (تحقق من صفحة
  النموذج قبل ميزانية طويلة).
- Replicate (بديل): نفس نماذج Kling بسعر يقارب ضعف fal.ai، وبدون خطة
  مجانية دائمة (مجموعة "try-for-free" محدودة فقط).

## ٦. لماذا لا نستخدم مفاتيح مشتركة / ريبو فيه "توكنات كتير"

انتشرت ريبو فيها مفاتيح API جاهزة لأدوات مدفوعة (مثل Gemini) — **لا
نستخدمها أبدًا**، للأسباب التالية:

1. **تُلغى فجأة:** صاحب المفتاح أو الشركة يلغيه في أي وقت، فيقف شغلك
   في منتصف مشروع بدون إنذار.
2. **حساباتك في خطر:** استخدام مفتاح مشترك قد يؤدي لحظر حسابك أنت
   عند جوجل/fal.ai، لأن الاستخدام يبدو مسروقًا.
3. **خصوصيتك مكشوفة:** صاحب المفتاح يستطيع رؤية كل ما ترسله: صورك،
   صوتك، نصوصك، ومحتواك — والمفتاح المشترك قد يُباع أو يُسرَّب.
4. **برمجيات خبيثة:** ريبو المفاتيح المسربة غالبًا ما تحتوي أكوادًا
   تسرق بيانات جهازك.
5. **لا دعم ولا ثبات:** لا أحد يصلحها عندما تتعطل.

البديل الشرعي يعطي نفس الشيء تقريبًا وبدون أي من هذا: مفتاح Gemini
الخاص بك مجاني (دقيقتان للإنشاء)، وFlow يعطي ٥٠ كريدت فيديو كل يوم،
وfal.ai يعطي رصيد تسجيل للتجربة. كلها من حساباتك أنت، وتحت سيطرتك.

## ٧. Veo وSeedance وGemini — الطرق المجانية بالتفصيل (أضيف ٥ ديسمبر ٢٠٢٦)

محمد سأل عن هذه الأدوات الثلاثة تحديدًا. الخلاصة: **الفيديو المجاني
الحقيقي موجود في Flow فقط** — أما Gemini API فلا فيديو مجاني فيه إطلاقًا،
وSeedance المجاني الحقيقي هو رصيد تسجيل fal.ai لمرة واحدة.

### Veo — أين هو مجاني فعلًا؟

| الطريق | مجاني؟ | التفاصيل |
|---|---|---|
| **Google Flow** | ✅ ٥٠ كريدت/يوم | ~٥ مقاطع Veo 3.1 Lite (٨ ثوانٍ، 720p) كل يوم. بلا بطاقة، بلا اشتراك. (انظر `flow/FLOW.md`) |
| **Google Vids** | ✅ بضع مقاطع/شهر | حساب شخصي: ١٠ مقاطع/شهر عند الإعلان (أبريل ٢٠٢٦)؛ فحص ديسمبر ٢٠٢٦ يقول ٣/شهر، وبنموذج Omni بدل Veo. محرر متصفح، لا API |
| **YouTube Shorts** | ✅ حتى ١٠ ثوانٍ | Veo 3 Fast مجاني داخل تطبيق يوتيوب. غير متاح في الاتحاد الأوروبي |
| **تطبيق Gemini** | ❌ مقفول | إنشاء الفيديو يظهر بقفل للحساب المجاني — يحتاج خطة Google AI. الفيديو في التطبيق يعمل الآن بـGemini Omni وليس Veo |
| **Gemini API / AI Studio** | ❌ مدفوع فقط | صفحة أسعار جوجل تكتب "Not available" في عمود المجاني لكل موديلات Veo 3.1 الثلاثة. المفتاح المجاني يُرفَض لطلبات الفيديو |

موديلات Veo في الـAPI (للمعرفة فقط، مدفوعة): Lite ‏`veo-3.1-lite-generate-preview`‏
٠٫٠٥ دولار/ثانية (720p)؛ Fast ‏`veo-3.1-fast-generate-preview`‏ ٠٫١٠؛
Standard ‏`veo-3.1-generate-preview`‏ ٠٫٤٠. كلها نماذج Preview قد تُسحَب،
وبديلها المعلن هو Gemini Omni. التفاصيل في `gemini/VEO.md`.

### Seedance — أين هو مجاني فعلًا؟

| الطريق | مجاني؟ | التفاصيل |
|---|---|---|
| **fal.ai (رصيد التسجيل)** | ✅ لمرة واحدة | ~١٠ دولار عند التسجيل تشتري ~٣٠ مقطع Seedance 1.0 Pro بـ720p/٥ ثوانٍ (٠٫٣٢ دولار للمقطع). السكربت: `video/generate_video.py --model seedance-1-pro`. لا خطة مجانية دائمة |
| **Dreamina** | ⚠️ تقارير فقط | ~١٢٠ كريدت مجاني/يوم حسب التقارير؛ مقطع 2.5 يكلف ~٣٧ كريدت/ثانية فلا يكفي اليوم الواحد لمقطع كامل |
| **Jimeng / Doubao** | ⚠️ تقارير فقط | كريدت دخول يومي (~٨٠–١٠٠) أو ~٥ توليدات/يوم حسب التقارير — لكنها **صينية فقط** والمقاطع المجانية **عليها علامة مائية** |
| **Dola** | ⚠️ تقارير فقط | تطبيق بايت دانس العالمي المجاني؛ ~مقطع ١٠ ثوانٍ/يوم حسب التقارير. غير متاح في أمريكا/كندا/الهند |

لا يوجد رقم رسمي منشور لأي من تطبيقات بايت دانس — كلها تقارير مستخدمين.
والعلامة المائية سبب كافٍ لعدم النشر منها (نفس سبب إلغاء Gyre).
والتوفر في مصر غير مؤكد. التفاصيل في `seedance/SEEDANCE.md`.

### Gemini — ماذا يعطي المفتاح المجاني؟

- **مجاني:** النصوص (Gemini Flash: ١٥ طلب/دقيقة، ١٥٠٠/يوم) + صور
  Nano Banana (الحصة تظهر في AI Studio؛ Pro مدفوع فقط).
- **ليس مجانيًا:** أي توليد فيديو عبر الـAPI — لا Veo ولا Gemini Omni
  (صفحة حدود جوجل الرسمية تكتب Free = ‏"Not supported"‏ لـOmni Flash).
  الفيديو المجاني من جوجل موجود في Flow وVids وShorts فقط، وليس في الـAPI.

## ٨. المصادر (كل ما تم التحقق منه)

- fal.ai Kling 2.6 Pro API docs: https://fal.ai/docs/model-api-reference/video-generation-api/kling-video-v2.6-pro
- fal.ai Kling 4.0 vs 3.0 (endpoint IDs + prices): https://fal.ai/learn/devs/kling-4-0-vs-kling-3-0
- fal.ai Kling API guide: https://fal.ai/learn/tools/kling-api
- fal.ai LatentSync API: https://fal.ai/models/fal-ai/latentsync
- fal.ai pricing: https://fal.ai/pricing
- Google Gemini image generation docs: https://ai.google.dev/gemini-api/docs/image-generation
- Google Gemini rate limits: https://ai.google.dev/gemini-api/docs/rate-limits
- Google Flow credits (via Flow help pages, as cited Dec 2026): https://aitecharchive.com/articles/google-flow-50-free-credits-veo-3-1-guide-2026
- Replicate vs fal price comparison: https://www.8frame.co/blog/kling-v3-price-comparison-2026
- Nano Banana free-tier status (checked against Google's pages Oct 2026): https://taku.ai/blog/is-nano-banana-free
- fal.ai Seedance 1.0 Pro docs (endpoint, schema, price): https://fal.ai/docs/model-api-reference/video-generation-api/bytedance-seedance-v1-pro-image-to-video
- fal.ai Seedance 1.0 Lite docs (deprecated): https://fal.ai/docs/model-api-reference/video-generation-api/bytedance-seedance-v1-lite
- fal.ai Seedance 2.5 workflows guide (endpoints, token billing): https://fal.ai/learn/tools/seedance-2-5-workflows
- Veo 3.1 API model IDs + prices + no free tier: https://www.layer3labs.io/guides/veo-3-pricing and https://kompozy.io/how-to/use-the-gemini-veo-3-1-api
- Gemini app video locked on free accounts (tested 20 Nov 2026): https://www.ai-toolbox.co/gemini-management-and-productivity/how-to-make-ai-videos-gemini-flow-2026
- Google Vids free allowance: http://itechguides.com/you-can-now-create-ai-videos-using-google-geminis-veo-3-for-free-but-not-in-the-free-gemini-app/
- YouTube Shorts free Veo + Flow credits (checked 29 Nov 2026): https://www.saastrials.com/guides/veo-3-free
- Seedance 2.5 platform prices (fal.ai most expensive, Nov–Dec 2026): https://theseguysknow.io/seedance-pricing/ and https://quackframe.com/articles/seedance-2-5-price
- Free-tier observations dataset (Jimeng/Doubao figures marked unverified): https://huggingface.co/datasets/videofreetier/seedance-2-5-free-tier-data
- Dreamina/Jimeng explained (120 credits/day reported, 2.5 costs 37/sec): https://ylem.si/products/dreamina/
- Jimeng daily credits / watermark / China-only: https://saaspirate.com/best-free-seedance-2-platforms/

---

# Video / Image / Montage Toolkit — free only

Starter kit for Mohamed: video, image and montage tools for an Arabic
Islamic YouTube/Facebook channel, using official free tiers only — no
subscriptions, no shared or leaked keys.

> **Golden rule for Arabic text:** never ask any AI model to render Arabic
> text — every model garbles it. Generate video/images **without text**,
> then add Arabic text afterwards with Pillow+raqm (see
> `montage/edit_video.py`).

> **Free-only rule:** everything here runs on your own keys, your own
> accounts, official free tiers. No shared or leaked keys anywhere in this
> kit, ever (see "Why we don't use shared keys" below).

## Free options — summary

| What | Where | Free gives | Limits |
|---|---|---|---|
| Nano Banana images (backgrounds) | Free Gemini API key from Google AI Studio | Free key, no card; image quota shown in AI Studio (reports vary 50–1,000/day, Google changes it) | Nano Banana Pro is paid-only via API. Images carry an invisible SynthID mark |
| Veo video (short) | Google Flow (website, manual) | **50 credits/day** = 5 Veo 3.1 Lite clips (8s, 720p) | No API, no rollover, may be blocked at peak hours (2–5 PM UTC). Fast retired Dec 5, 2026 |
| Veo via API | Gemini API key | **No free tier at all** — all models paid, free keys rejected | Lite $0.05/s, Fast $0.10/s, Standard $0.40/s (see `gemini/VEO.md`) |
| Seedance video | fal.ai (one-time signup credit) | Signup credit (~$10 usually) = ~30 Seedance 1.0 Pro clips at 720p/5s | Paid after that. No permanent free tier (see `seedance/SEEDANCE.md`) |
| Seedance video | ByteDance apps (Dreamina / Jimeng / Dola) | Daily free credits as reported (Dreamina ~120/day) | Figures not officially published, free clips are **watermarked**, availability in Egypt unconfirmed — do not publish from them |
| Kling video + lip-sync | fal.ai (pay-per-use) | One-time signup credit (amount not published officially; reports $5–$20, usually $10) | Everything paid after that. No permanent free tier |
| Runway images | Runway (already connected) | 480 credits left on the Free plan — images only | Video is plan-gated |
| Montage (cut/join/text/audio) | ffmpeg + MoviePy on your machine | Free forever, no keys | CPU processing time only |

## Tools

| Tool | What it does | Cost |
|---|---|---|
| `video/generate_video.py` | Image-to-video / text-to-video via fal.ai (Kling 2.6 Pro default, 5 or 10 s, 9:16) — prints the price before running. Also supports Seedance 1.0 Pro and 2.5 (with `--fixed-camera` to lock the camera) | Kling: $0.07/s silent, $0.14/s with audio (5 s with audio = $0.70). Seedance 1.0 Pro: 720p/5s ≈ $0.32 |
| `gemini/VEO.md` | Note: Veo 3.1 API model IDs and prices, why there is no free tier, and where Veo is actually free (Flow / Vids / Shorts) | — |
| `seedance/SEEDANCE.md` | Note: every free route for Seedance — verified fal.ai and the unverified ByteDance apps, plus the watermark warning | — |
| `video/lipsync.py` | Lip-sync a video to an Arabic voiceover (LatentSync) | ~$0.20 per clip up to 40 s |
| `video/LIPSYNC.md` | Talking-character route + photo-avatar alternatives | — |
| `gemini/generate_image.py` | Nano Banana images with your free Gemini key | Free within quota; Pro is paid-only |
| `montage/edit_video.py` | Cut, join with crossfade, Arabic captions (Pillow+raqm), audio mix, 1080×1920 export | Free |
| `flow/FLOW.md` | Google Flow manual guide (50 credits/day) | Free |
| `requirements.txt` | `fal-client`, `google-genai`, `moviepy`, `pillow`, `requests` | — |

## Setup

```bash
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

## Keys — environment variables only, never in code

```bash
export FAL_KEY="..."        # from https://fal.ai/dashboard/keys
export GEMINI_API_KEY="..." # from https://aistudio.google.com/app/apikey
```

## Verified costs (checked 2026-12-05)

- Kling 2.6 Pro on fal.ai: $0.07/s silent, $0.14/s with audio. Note: built-in
  audio is English/Chinese only — record Arabic dialogue and add it in montage.
- Kling 3.0 Pro on fal.ai: $0.112/s silent, $0.168/s with audio (1080p).
- LatentSync on fal.ai: ~$0.20 up to 40 s (confirm on the model page).
- Replicate (alternative): same Kling models at roughly 2× fal.ai prices, no
  standing free tier (limited try-for-free collection only).

## Why we don't use shared keys / "lots of tokens" repos

Repos with ready-made API keys for paid tools (e.g. Gemini) are **never
used**, because:

1. **Revoked without warning** — the owner or the provider kills the key at
   any time, stopping your work mid-project.
2. **Your accounts get banned** — using a shared key looks like theft to
   Google/fal.ai and can get YOUR account banned.
3. **Your content is exposed** — the key owner can see everything you send:
   photos, voice, texts, content.
4. **Malware** — leaked-key repos often contain code that steals data.
5. **No support, no reliability.**

The legitimate path gives you almost the same for free: your own Gemini key
(2 minutes, no card), Flow's 50 video credits a day, fal.ai's signup credit.
All from your own accounts, under your control.

## Veo, Seedance, Gemini — free routes in detail (added 2026-12-05)

Mohamed asked about these three tools specifically. The bottom line:
**real free video lives in Flow only** — the Gemini API has no free video
at all, and the real free Seedance is fal.ai's one-time signup credit.

### Veo — where is it actually free?

| Route | Free? | Details |
|---|---|---|
| **Google Flow** | ✅ 50 credits/day | ~5 Veo 3.1 Lite clips (8s, 720p) a day. No card, no plan. (See `flow/FLOW.md`) |
| **Google Vids** | ✅ a few clips/month | Personal account: 10 clips/month at the Apr 2026 announcement; a Dec 2026 check says 3/month, now powered by Omni instead of Veo. Browser editor, no API |
| **YouTube Shorts** | ✅ up to 10 s | Veo 3 Fast free inside the YouTube app. Not available in the EU area |
| **Gemini app** | ❌ locked | Video creation shows a lock on free accounts — needs a Google AI plan. Video in the app now runs on Gemini Omni, not Veo |
| **Gemini API / AI Studio** | ❌ paid only | Google's pricing page lists "Not available" in the Free Tier column for all three Veo 3.1 models. Free keys are rejected for video requests |

Veo API model IDs (paid, for reference): Lite `veo-3.1-lite-generate-preview`
$0.05/s (720p); Fast `veo-3.1-fast-generate-preview` $0.10/s; Standard
`veo-3.1-generate-preview` $0.40/s. All are preview models that may be
retired; the announced replacement is Gemini Omni. Details in `gemini/VEO.md`.

### Seedance — where is it actually free?

| Route | Free? | Details |
|---|---|---|
| **fal.ai (signup credit)** | ✅ one-time | ~$10 on signup buys ~30 Seedance 1.0 Pro clips at 720p/5s ($0.32 each). Script: `video/generate_video.py --model seedance-1-pro`. No permanent free tier |
| **Dreamina** | ⚠️ reports only | ~120 free credits/day as reported; a 2.5 clip costs ~37 credits/sec, so one free day does not cover a full clip |
| **Jimeng / Doubao** | ⚠️ reports only | Daily login credits (~80–100) or ~5 generations/day as reported — but **China-only**, and free clips are **watermarked** |
| **Dola** | ⚠️ reports only | ByteDance's free global assistant app; ~one 10s clip/day as reported. Not available in the US, Canada or India |

No official figure is published for any ByteDance app — all numbers are
user reports. The watermark alone rules them out for publishing (the same
reason Gyre was cancelled), and availability in Egypt is unconfirmed.
Details in `seedance/SEEDANCE.md`.

### Gemini — what does the free key give?

- **Free:** text (Gemini Flash: 15 req/min, 1,500/day) + Nano Banana
  images (quota shown in AI Studio; Pro is paid-only).
- **Not free:** any video generation via the API — neither Veo nor Gemini
  Omni (Google's official rate-limits page lists Free = "Not supported"
  for Omni Flash). Free video from Google lives in Flow, Vids and Shorts
  only, not in the API.

## Sources

Same list as the Arabic section above.
