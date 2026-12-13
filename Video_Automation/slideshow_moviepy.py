#!/usr/bin/env python3
"""صور + تعليق صوتي => فيديو (MoviePy 2.x).
مثال: python slideshow_moviepy.py out.mp4 --audio voice.wav --size 1920x1080 img1.jpg img2.jpg img3.jpg
مدة كل صورة = مدة الصوت ÷ عدد الصور."""
import argparse
from moviepy import AudioFileClip, ImageClip, concatenate_videoclips


def main():
    p = argparse.ArgumentParser()
    p.add_argument("output")
    p.add_argument("images", nargs="+")
    p.add_argument("--audio", required=True)
    p.add_argument("--size", default="1920x1080")
    p.add_argument("--fps", type=int, default=30)
    a = p.parse_args()

    w, h = (int(x) for x in a.size.lower().split("x"))
    audio = AudioFileClip(a.audio)
    per = audio.duration / len(a.images)
    clips = [ImageClip(i).resized(height=h).with_duration(per).with_position("center") for i in a.images]
    video = concatenate_videoclips(clips, method="compose").with_audio(audio)
    video.write_videofile(a.output, fps=a.fps, codec="libx264", audio_codec="aac")


if __name__ == "__main__":
    main()
