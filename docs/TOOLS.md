# فهرس الأدوات المجانية ومفتوحة المصدر

> الترخيص مذكور بجانب كل أداة حسب صفحتها الرسمية وقت الإعداد. تحقق من الصفحة قبل أي استعمال تجاري.
> ✅ = مستعملة فعلياً في سكربتات هذا المستودع.

## 1) الأفكار والبحث والسكريبتات
| الأداة | الوظيفة | الترخيص | الرابط |
|---|---|---|---|
| Ollama ✅ | تشغيل نماذج لغوية محلياً مجاناً | MIT | github.com/ollama/ollama |

## 2) الصوت: تعليق، تنظيف، تفريغ
| الأداة | الوظيفة | الترخيص | الرابط |
|---|---|---|---|
| faster-whisper ✅ | تفريغ الصوت إلى نص بسرعة على CPU | MIT | github.com/SYSTRAN/faster-whisper |
| Whisper | النموذج الأصلي للتفريغ | MIT | github.com/openai/whisper |
| stable-ts | توقيت أدق للترجمة فوق Whisper | MIT | github.com/jianfch/stable-ts |
| Piper ✅ | تعليق صوتي محلي (TTS) | GPL-3.0 | github.com/OHF-Voice/piper1-gpl |
| DeepFilterNet | إزالة ضجيج الكلام بجودة أعلى من فلتر FFmpeg | MIT / Apache-2.0 | github.com/Rikorose/DeepFilterNet |
| Demucs | فصل الصوت عن الموسيقى | MIT | github.com/facebookresearch/demucs |

## 3) الصور والمرئيات
| الأداة | الوظيفة | الترخيص | الرابط |
|---|---|---|---|
| rembg ✅ | إزالة الخلفية | MIT | github.com/danielgatis/rembg |
| Pillow ✅ | معالجة الصور برمجياً | HPND (متساهل) | github.com/python-pillow/Pillow |
| Real-ESRGAN | رفع دقة الصور | BSD-3-Clause | github.com/xinntao/Real-ESRGAN |
| Diffusers | توليد صور (يحتاج كرت شاشة قوي) | Apache-2.0 | github.com/huggingface/diffusers |

## 4) المونتاج البرمجي والترجمة
| الأداة | الوظيفة | الترخيص | الرابط |
|---|---|---|---|
| FFmpeg ✅ | المحرك الأساسي لكل معالجة الفيديو | LGPL/GPL | github.com/FFmpeg/FFmpeg |
| MoviePy ✅ | مونتاج بالبايثون | MIT | github.com/Zulko/moviepy |
| auto-editor ✅ | حذف الصمت تلقائياً | Unlicense | github.com/WyattBlue/auto-editor |
| PySceneDetect | اكتشاف اللقطات والقصات | BSD-3-Clause | github.com/Breakthrough/PySceneDetect |
| pysubs2 | تحرير ملفات الترجمة SRT/ASS | MIT | github.com/tkarabela/pysubs2 |
| MoneyPrinterTurbo | فيديوهات قصيرة آلية كاملة | MIT | github.com/harry0703/MoneyPrinterTurbo |

## حدود يجب معرفتها (بصدق)
- **اللهجة التونسية:** Whisper يفرّغها بدقة متوسطة وPiper لا يملك صوتاً تونسياً. راجع النصوص يدوياً دائماً.
- **توليد الصور والفيديو بالذكاء الاصطناعي المحلي** يحتاج كرت شاشة (GPU) قوياً؛ على جهاز عادي يكون بطيئاً جداً.
- أدوات ثقيلة (Diffusers, Demucs) غير مضمّنة في `requirements.txt` عمداً لتبقى البداية خفيفة.
