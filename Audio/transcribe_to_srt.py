#!/usr/bin/env python3
"""تفريغ صوت/فيديو إلى ملف ترجمة SRT بواسطة faster-whisper (يعمل على CPU).
مثال: python transcribe_to_srt.py video.mp4 --lang ar --model small
ملاحظة: النموذج ينزَّل مرة واحدة ثم يعمل بدون إنترنت. اللهجة التونسية دقتها أقل من
العربية الفصحى، فراجع النص دائماً وصحّح الأسماء والأرقام قبل النشر."""
import argparse
import os
from faster_whisper import WhisperModel


def ts(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("--lang", default="ar")
    p.add_argument("--model", default="small", help="tiny/base/small/medium/large-v3")
    p.add_argument("--out")
    a = p.parse_args()

    out = a.out or os.path.splitext(a.input)[0] + ".srt"
    model = WhisperModel(a.model, device="auto", compute_type="int8")
    segs, info = model.transcribe(a.input, language=a.lang, vad_filter=True)
    with open(out, "w", encoding="utf-8") as f:
        for i, s in enumerate(segs, 1):
            f.write(f"{i}\n{ts(s.start)} --> {ts(s.end)}\n{s.text.strip()}\n\n")
    print("تم:", out)


if __name__ == "__main__":
    main()
