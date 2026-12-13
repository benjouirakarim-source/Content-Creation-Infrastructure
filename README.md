# Content-Creation-Infrastructure
## البنية التحتية الدائمة لصناعة المحتوى (مجانية 100% ومفتوحة المصدر)

هذا المستودع صندوق أدواتي الجاهز: كل أداة مجانية، وكل قالب يُنفَّذ بأمر واحد.

## ما الذي في المستودع؟

| المجلد | وظيفته | أهم الملفات |
|---|---|---|
| `Scripts/` | الأفكار وكتابة السكريبتات | `idea_with_ollama.py`، `script_template.md` |
| `Audio/` | التفريغ إلى نص، التعليق الصوتي | `transcribe_to_srt.py`، `tts_piper.py` |
| `Visuals/` | الصور: إزالة الخلفية وتجهيز لوحات 4K | `remove_bg.py`، `fit_canvas.py` |
| `Video_Automation/` | المونتاج التلقائي | `video_tools.py`، `cut_silence.py`، `slideshow_moviepy.py` |
| `Workflows/` | قوالب تشغيل جاهزة تجمع الأدوات | `reel_pipeline.py` + 4 أدلة |
| `docs/TOOLS.md` | فهرس الأدوات وتراخيصها وحدودها | |
| `PROTOCOL.md` | قواعد العمل في كل مشروع قادم | |

## التثبيت (مرة واحدة)

1. ثبّت **Python** من python.org (اختر **Add Python to PATH** عند التثبيت).
2. ثبّت **FFmpeg** من ffmpeg.org وأضفه إلى PATH.
3. في هذا المجلد شغّل: `pip install -r requirements.txt`

## كيف نستعملها معاً؟

- **ريل جاهز من فيديو:** `python Workflows/reel_pipeline.py input.mp4 output.mp4`
  (تحويل 9:16 + ترجمة تلقائية مدموجة). أضف `--srt-only` لمراجعة الترجمة أولاً.
- **تنظيف صوت:** `python Video_Automation/video_tools.py clean-audio raw.mp4 clean.mp4`
- **حذف الصمت:** `python Video_Automation/cut_silence.py clean.mp4 final.mp4`
- **قص شخص من صورة:** `python Visuals/remove_bg.py photo.jpg`
- **خلفية 4K من صورة:** `python Visuals/fit_canvas.py photo.jpg out.jpg --size 3840x2160`

تفاصيل كل قالب في مجلد `Workflows/`.

## حدود مهمة (للصراحة)

- الدارجة التونسية: التفريغ التلقائي متوسط الدقة ولا يوجد صوت تونسي مجاني في Piper. **راجع النصوص والأسماء والأرقام دائماً.**
- توليد الصور بالذكاء الاصطناعي محلياً يحتاج كرت شاشة قوياً.
- الأدوات تكمل Premiere وCapCut وDaVinci ولا تستبدلها: استعملها للأعمال المتكررة (ترجمة، تنظيف صوت، تحويل 9:16).

## الأمان

لا تضع أي مفتاح أو كلمة سر داخل ملفات هذا المستودع. ملف `.gitignore` يمنع رفع الملفات الحساسة والفيديوهات الثقيلة.

## الترخيص

كودنا بترخيص MIT. لكل أداة مُدرجة ترخيصها الخاص (انظر `docs/TOOLS.md`).
