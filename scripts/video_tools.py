#!/usr/bin/env python3
"""Simple FFmpeg video tools for use inside Antigravity's terminal.
Examples (Windows PowerShell, from project root):
  python scripts/video_tools.py trim input/in.mp4 output/out.mp4 --start 00:00:05 --duration 10
  python scripts/video_tools.py vertical input/in.mp4 output/reel.mp4
  python scripts/video_tools.py merge output/final.mp4 input/a.mp4 input/b.mp4
  python scripts/video_tools.py compress input/in.mp4 output/small.mp4 --crf 28
  python scripts/video_tools.py subtitles input/in.mp4 input/captions.srt output/captioned.mp4
  python scripts/video_tools.py thumbnail input/in.mp4 output/thumb.jpg --at 00:00:02
Requires ffmpeg on PATH: winget install Gyan.FFmpeg
"""
import argparse, shutil, subprocess, sys
from pathlib import Path

def run(cmd):
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found. Install it: winget install Gyan.FFmpeg  (then reopen Antigravity terminal)")
    print(" ".join(map(str, cmd)))
    subprocess.run([str(c) for c in cmd], check=True)

def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("trim"); t.add_argument("inp"); t.add_argument("out"); t.add_argument("--start", default="0"); t.add_argument("--duration", required=True)
    v = sub.add_parser("vertical"); v.add_argument("inp"); v.add_argument("out")
    m = sub.add_parser("merge"); m.add_argument("out"); m.add_argument("inputs", nargs="+")
    c = sub.add_parser("compress"); c.add_argument("inp"); c.add_argument("out"); c.add_argument("--crf", default="28")
    s = sub.add_parser("subtitles"); s.add_argument("inp"); s.add_argument("srt"); s.add_argument("out")
    th = sub.add_parser("thumbnail"); th.add_argument("inp"); th.add_argument("out"); th.add_argument("--at", default="00:00:01")
    a = p.parse_args()
    if a.cmd == "trim":
        run(["ffmpeg","-y","-ss",a.start,"-i",a.inp,"-t",a.duration,"-c:v","libx264","-c:a","aac",a.out])
    elif a.cmd == "vertical":
        # 1080x1920 reel: blurred background fill, original centred (no stretching)
        vf = "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:5[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2"
        run(["ffmpeg","-y","-i",a.inp,"-vf",vf,"-c:v","libx264","-c:a","aac",a.out])
    elif a.cmd == "merge":
        lst = Path("output/_concat.txt"); lst.parent.mkdir(exist_ok=True)
        lst.write_text("".join(f"file '{Path(x).resolve()}'\n" for x in a.inputs))
        run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c:v","libx264","-c:a","aac",a.out])
    elif a.cmd == "compress":
        run(["ffmpeg","-y","-i",a.inp,"-vcodec","libx264","-crf",a.crf,"-preset","medium","-acodec","aac",a.out])
    elif a.cmd == "subtitles":
        srt = str(a.srt).replace("\\","/").replace(":","\\:")
        run(["ffmpeg","-y","-i",a.inp,"-vf",f"subtitles='{srt}'","-c:a","copy",a.out])
    elif a.cmd == "thumbnail":
        run(["ffmpeg","-y","-ss",a.at,"-i",a.inp,"-frames:v","1",a.out])
if __name__ == "__main__":
    main()
