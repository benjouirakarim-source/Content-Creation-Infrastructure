# قالب 1: ريل عمودي بترجمة تلقائية

**الهدف:** تحويل أي فيديو إلى 9:16 مع ترجمة مدموجة.

```
python Workflows/reel_pipeline.py input.mp4 output.mp4
```

**مع مراجعة الترجمة (موصى به):**
```
python Workflows/reel_pipeline.py input.mp4 output.mp4 --srt-only   # ينتج output.srt
# افتح output.srt وصحّح الأسماء والأرقام والكلمات الخاطئة
python Workflows/reel_pipeline.py input.mp4 output.mp4              # يستعمل ملفك المصحَّح
```
**جودة 4K:** أضف `--res 2160x3840`.
