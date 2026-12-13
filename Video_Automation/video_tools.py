#!/usr/bin/env python3
"""أدوات الفيديو الجاهزة (تعتمد على FFmpeg فقط، تعمل على ويندوز ولينكس وماك).

أمثلة:
  python video_tools.py vertical  in.mp4 out.mp4                 # 9:16 بخلفية ضبابية
  python video_tools.py vertical  in.mp4 out.mp4 --res 2160x3840 # 4K عمودي
  python video_tools.py burn-subs in.mp4 subs.srt out.mp4        # دمج الترجمة
  python video_tools.py clean-audio in.mp4 out.mp4               # تنظيف وتسوية الصوت
  python video_tools.py mux video.mp4 voice.wav out.mp4          # استبدال الصوت
  python video_tools.py trim in.mp4 out.mp4 --start 00:00:05 --end 00:00:20
"""
import argparse
import os
import shutil
import subprocess
import sys


def run(cmd, cwd=None):
    if shutil.which("ffmpeg") is None:
        sys.exit("FFmpeg غير مثبت. حمّله من https://ffmpeg.org وأضفه إلى PATH.")
    print("تشغيل:", " ".join(cmd))
    subprocess.run(cmd, check=True, cwd=cwd)


def enc():
    return ["-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k"]


def cmd_vertical(a):
    w, h = a.res.lower().split("x")
    fc = (f"[0:v]split=2[a][b];"
          f"[a]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=30:5[bg];"
          f"[b]scale={w}:{h}:force_original_aspect_ratio=decrease[fg];"
          f"[bg][fg]overlay=(W-w)/2:(H-h)/2[v]")
    run(["ffmpeg", "-y", "-i", a.input, "-filter_complex", fc,
         "-map", "[v]", "-map", "0:a?"] + enc() + [a.output])


def cmd_burn(a):
    # نشغّل FFmpeg داخل مجلد الترجمة لتجنب مشاكل المسارات في ويندوز
    srt = os.path.abspath(a.srt)
    style = (f"FontName={a.font},FontSize={a.size},PrimaryColour=&H00FFFFFF,"
             f"OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=1,"
             f"Alignment=2,MarginV={a.margin}")
    vf = f"subtitles={os.path.basename(srt)}:force_style='{style}'"
    run(["ffmpeg", "-y", "-i", os.path.abspath(a.input), "-vf", vf, "-map", "0:v", "-map", "0:a?"]
        + enc() + [os.path.abspath(a.output)], cwd=os.path.dirname(srt))


def cmd_clean(a):
    af = "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11"
    run(["ffmpeg", "-y", "-i", a.input, "-af", af, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", a.output])


def cmd_mux(a):
    run(["ffmpeg", "-y", "-i", a.video, "-i", a.audio, "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", a.output])


def cmd_trim(a):
    cmd = ["ffmpeg", "-y", "-i", a.input]
    if a.start:
        cmd += ["-ss", a.start]
    if a.end:
        cmd += ["-to", a.end]
    run(cmd + enc() + [a.output])


def main():
    p = argparse.ArgumentParser(description="أدوات فيديو جاهزة عبر FFmpeg")
    s = p.add_subparsers(dest="c", required=True)

    v = s.add_parser("vertical"); v.add_argument("input"); v.add_argument("output")
    v.add_argument("--res", default="1080x1920"); v.set_defaults(f=cmd_vertical)

    b = s.add_parser("burn-subs"); b.add_argument("input"); b.add_argument("srt"); b.add_argument("output")
    b.add_argument("--font", default="Arial"); b.add_argument("--size", type=int, default=18)
    b.add_argument("--margin", type=int, default=60); b.set_defaults(f=cmd_burn)

    c = s.add_parser("clean-audio"); c.add_argument("input"); c.add_argument("output"); c.set_defaults(f=cmd_clean)

    m = s.add_parser("mux"); m.add_argument("video"); m.add_argument("audio"); m.add_argument("output")
    m.set_defaults(f=cmd_mux)

    t = s.add_parser("trim"); t.add_argument("input"); t.add_argument("output")
    t.add_argument("--start"); t.add_argument("--end"); t.set_defaults(f=cmd_trim)

    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
