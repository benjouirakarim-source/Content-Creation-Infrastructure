#!/usr/bin/env python3
"""تعليق صوتي محلي ومجاني بواسطة Piper (بدون إنترنت بعد تنزيل الصوت).
1) pip install piper-tts
2) نزّل صوتاً عربياً (ar_JO-kareem-medium) من مستودع الأصوات:
   https://huggingface.co/rhasspy/piper-voices/tree/main/ar/ar_JO/kareem/medium
   (ملفا .onnx و .onnx.json في نفس المجلد)
3) python tts_piper.py text.txt voice.wav --model ar_JO-kareem-medium.onnx
تنبيه: لا يوجد صوت تونسي (دارجة) في Piper؛ الصوت المتاح بالعربية الفصحى/الأردنية."""
import argparse
import subprocess
import sys

p = argparse.ArgumentParser()
p.add_argument("text_file")
p.add_argument("output")
p.add_argument("--model", required=True)
a = p.parse_args()
with open(a.text_file, "r", encoding="utf-8") as f:
    text = f.read()
r = subprocess.run([sys.executable, "-m", "piper", "-m", a.model, "-f", a.output],
                   input=text.encode("utf-8"))
sys.exit(r.returncode)
