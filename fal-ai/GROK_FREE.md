# Grok Imagine — الفيديو المجاني اليومي على موقع fal.ai

أداة مجانية حقيقية على موقع fal.ai (بدون API، يدويًا في المتصفح).
تم التحقق منها ٥ ديسمبر ٢٠٢٦ بتوليد مشهد ٧ كاملًا ببلاش.

## ما هي؟

- الموديل: **Grok Imagine Video 1.5 Lite** لتحويل الصورة إلى فيديو
  (`xai/grok-imagine-video/v1.5/lite/image-to-video`)
- الصفحة: **https://fal.ai/grok-imagine-free** (صفحة "Free Grok Imagine
  video generator")
- المجاني: **٢ فيديو مجاني كل يوم** — الصفحة تقول قبل التوليد:
  "This video is on us. 2 free runs left"، وبعد التوليد تصبح
  "1 free run left". يتجدد كل يوم. **لا يحتاج بطاقة ولا رصيد** —
  يعمل حتى مع رصيد ٠٫٠٠ دولار.

## ما تم التحقق منه (مشهد ٧، ٥ ديسمبر ٢٠٢٦)

- الصورة: الأم وابنتها الكرتون في غرفة المعيشة (نفس صورة مشهد ٧).
- النتيجة: **٦٫٠٤ ثوانٍ، 1168×784 (نسبة 3:2 مثل الصورة)، h264 + AAC**،
  ٤٫٩ ميغابايت. استغرق التوليد ٢٣٫٧ ثانية.
- الجودة: الشخصيات محفوظة تمامًا (نفس الوجوه واللبس والغرفة)، الأم
  تتكلم وهي تشاور ثم تبتسم، والبنت ترد بابتسامة خفيفة. لا نص على
  الفيديو، والكاميرا ثابتة.

## حدوده — اعرفها قبل ما تستخدمه

- **المدة ثابتة ٦ ثوانٍ** — لا يوجد خيار ٨ ثوانٍ.
- **نسبة العرض تتبع صورة البداية** — لا يوجد اختيار 4:3؛ لو الصورة
  3:2 يطلع الفيديو 3:2.
- **لا يوجد مفتاح "كاميرا ثابتة"** في الأداة — اكتب التثبيت في
  البرومبت نفسه ("Fixed camera, absolutely no camera movement, no zoom,
  no pan").
- **يولّد صوتًا أصليًا مع الفيديو** بطبيعته — بدّله بالتعليق العربي في
  المونتاج (`montage/edit_video.py`)، مثل أي فيديو آخر.
- الدقة 720p فقط.

## كيف تستخدمه

1. افتح https://fal.ai/grok-imagine-free وسجّل دخول بحساب جوجل.
2. ارفع صورة البداية كصورة إدخال.
3. الصق البرومبت (إنجليزي، وصف الحركة فقط، بدون نص عربي، مع تثبيت
   الكاميرا و"no text, no subtitles, no music").
4. اضغط Generate — يستهلك توليدًا مجانيًا واحدًا من الاثنين اليوميين.
5. نزّل الفيديو بزر Download.

## الموديلات التي ليست مجانية (تم فحصها نفس اليوم)

كلها تظهر "Add credits to run" مع رصيد ٠٫٠٠ دولار، أي غير مؤهلة
للتوليد المجاني: **Seedance 1.0 Pro**، Kling 4.0، Kling 2.1
(standard)، Wan 2.6، LTX 2.5 Fast، LTX Video 13B Distilled،
FLUX Schnell. أداة Grok Imagine هي الأداة المجانية الوحيدة لتحويل
الصورة إلى فيديو في صفحة الأدوات المجانية (باقي أدوات الفيديو
المجانية نصًا إلى فيديو فقط).

---

# Grok Imagine — free daily video on fal.ai's website

A genuinely free tool on fal.ai's website (no API, manual in the browser).
Verified Dec 5, 2026 by generating Scene 7 completely free.

## What it is

- Model: **Grok Imagine Video 1.5 Lite**, image-to-video
  (`xai/grok-imagine-video/v1.5/lite/image-to-video`)
- Page: **https://fal.ai/grok-imagine-free** ("Free Grok Imagine video
  generator")
- Free allowance: **2 free video runs per day** — the page says before
  generating: "This video is on us. 2 free runs left", afterwards "1 free
  run left". Refreshes daily. **No card, no balance needed** — it works
  even with a $0.00 balance.

## Verified result (Scene 7, Dec 5, 2026)

- Input: the cartoon mother and daughter in the living room (Scene 7
  start image).
- Output: **6.04 s, 1168×784 (3:2, same as the source), h264 + AAC**,
  4.9 MB. Generation took 23.7 s.
- Quality: characters fully preserved (same faces, clothes, room); the
  mother speaks while pointing, then smiles; the daughter reacts with a
  shy smile. No text on the video, camera fixed.

## Limits — know them before you use it

- **Duration is fixed at 6 seconds** — no 8-second option.
- **Aspect ratio follows the start image** — no 4:3 selector; a 3:2
  image gives a 3:2 video.
- **No "camera fixed" toggle** in the tool — put the lock in the prompt
  itself ("Fixed camera, absolutely no camera movement, no zoom, no pan").
- **It bakes in native audio** — replace it with the Arabic voiceover in
  montage (`montage/edit_video.py`), like any other clip.
- 720p only.

## How to use it

1. Open https://fal.ai/grok-imagine-free and sign in with Google.
2. Upload the start image as the input image.
3. Paste the prompt (English, motion only, no Arabic text, with the
   camera lock and "no text, no subtitles, no music").
4. Click Generate — it uses one of the two daily free runs.
5. Download the video with the Download button.

## Models that are NOT free (checked the same day)

All of them show "Add credits to run" at $0.00 balance, i.e. not
free-eligible: **Seedance 1.0 Pro**, Kling 4.0, Kling 2.1 (standard),
Wan 2.6, LTX 2.5 Fast, LTX Video 13B Distilled, FLUX Schnell. Grok
Imagine is the only free image-to-video tool on the free-tools page
(the other free video tools are text-to-video only).
