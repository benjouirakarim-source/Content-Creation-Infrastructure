#!/usr/bin/env python3
"""إزالة الخلفية من صورة أو مجلد صور (rembg) مع حفظ PNG شفاف.
مثال: python remove_bg.py photo.jpg
      python remove_bg.py ./photos --out ./cutouts
تنبيه: يحمّل النموذج (~170MB) في أول تشغيل. تأكد بصرياً أن الملامح والحواف سليمة."""
import argparse
import os
from rembg import remove

p = argparse.ArgumentParser()
p.add_argument("path")
p.add_argument("--out", default="output")
a = p.parse_args()
os.makedirs(a.out, exist_ok=True)
files = ([os.path.join(a.path, f) for f in sorted(os.listdir(a.path))]
         if os.path.isdir(a.path) else [a.path])
for f in files:
    if not f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        continue
    dst = os.path.join(a.out, os.path.splitext(os.path.basename(f))[0] + ".png")
    with open(f, "rb") as i, open(dst, "wb") as o:
        o.write(remove(i.read()))
    print("تم:", dst)
