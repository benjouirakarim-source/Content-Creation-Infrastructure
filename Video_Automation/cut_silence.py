#!/usr/bin/env python3
"""حذف فترات الصمت تلقائياً (auto-editor).
مثال: python cut_silence.py in.mp4 out.mp4 --margin 0.2sec"""
import argparse
import shutil
import subprocess
import sys

p = argparse.ArgumentParser()
p.add_argument("input")
p.add_argument("output")
p.add_argument("--margin", default="0.2sec")
a = p.parse_args()
if shutil.which("auto-editor") is None:
    sys.exit("ثبّت الأداة أولاً: pip install auto-editor")
subprocess.run(["auto-editor", a.input, "--margin", a.margin, "-o", a.output], check=True)
