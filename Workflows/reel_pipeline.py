#!/usr/bin/env python3
"""قالب جاهز: فيديو أفقي/عمودي => ريل 9:16 + ترجمة تلقائية مدموجة.
مثال: python Workflows/reel_pipeline.py input.mp4 output.mp4
الخيارات: --no-subs لتخطي الترجمة | --res 2160x3840 لجودة 4K | --lang ar
تنبيه: راجع ملف SRT الناتج (output.srt) قبل الدمج إن أردت تصحيح الأسماء والأرقام: استعمل --srt-only."""
import argparse
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VT = os.path.join(ROOT, "Video_Automation", "video_tools.py")
TR = os.path.join(ROOT, "Audio", "transcribe_to_srt.py")


def sh(*cmd):
    subprocess.run([sys.executable, *cmd], check=True)


p = argparse.ArgumentParser()
p.add_argument("input")
p.add_argument("output")
p.add_argument("--res", default="1080x1920")
p.add_argument("--lang", default="ar")
p.add_argument("--model", default="small")
p.add_argument("--no-subs", action="store_true")
p.add_argument("--srt-only", action="store_true", help="توقف بعد إنتاج SRT لمراجعته")
a = p.parse_args()

base = os.path.splitext(os.path.abspath(a.output))[0]
vertical = base + "_vertical.mp4"
srt = base + ".srt"

if a.srt_only or (not a.no_subs and not os.path.exists(srt)):
    sh(TR, a.input, "--lang", a.lang, "--model", a.model, "--out", srt)
    if a.srt_only:
        print("راجع الملف وصحّحه ثم أعد التشغيل:", srt)
        sys.exit(0)

sh(VT, "vertical", a.input, vertical, "--res", a.res)
if a.no_subs:
    os.replace(vertical, a.output)
else:
    sh(VT, "burn-subs", vertical, srt, a.output)
    os.remove(vertical)
print("جاهز:", a.output)
