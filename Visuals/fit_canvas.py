#!/usr/bin/env python3
"""وضع صورة داخل لوحة بحجم محدد (افتراضياً 4K) بخلفية ضبابية أو لون، دون تشويه الأبعاد.
مثال: python fit_canvas.py photo.jpg out.jpg --size 3840x2160
      python fit_canvas.py photo.jpg out.jpg --size 2160x3840 --color 0a0a0a"""
import argparse
from PIL import Image, ImageFilter

p = argparse.ArgumentParser()
p.add_argument("input")
p.add_argument("output")
p.add_argument("--size", default="3840x2160")
p.add_argument("--color", help="لون ثابت hex مثل 0a0a0a؛ إن تُرك فارغاً تُستعمل خلفية ضبابية")
a = p.parse_args()

W, H = (int(x) for x in a.size.lower().split("x"))
img = Image.open(a.input).convert("RGB")
if a.color:
    bg = Image.new("RGB", (W, H), "#" + a.color.lstrip("#"))
else:
    r = max(W / img.width, H / img.height)
    bg = img.resize((int(img.width * r) + 1, int(img.height * r) + 1), Image.LANCZOS)
    x, y = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(40))
r = min(W / img.width, H / img.height)
fg = img.resize((int(img.width * r), int(img.height * r)), Image.LANCZOS)
bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2))
bg.save(a.output, quality=95)
print("تم:", a.output)
