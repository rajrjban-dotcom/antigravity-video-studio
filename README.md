# Antigravity Video Studio

Edit and make videos with Antigravity + Muse, synced through GitHub.
Antigravity is the coding workspace; the actual video work is done by
FFmpeg / MoneyPrinterTurbo on your laptop, and Wan 2.1 on Colab for AI generation.

## What works on your Dell Inspiron 3505 (no NVIDIA GPU)
- YES, locally: trim, merge, vertical reels, captions, compress, thumbnails (FFmpeg, CPU)
- YES, locally: MoneyPrinterTurbo shorts (script + stock footage + voiceover + subtitles, CPU)
- NO, locally: Wan / CogVideoX / LTX AI generation (needs NVIDIA CUDA GPU)
  -> Run those on free Colab T4, download the clip, edit it here.

## Setup in Antigravity (Windows)
1. Clone this repo and open the folder in Antigravity.
2. Terminal > New Terminal, install FFmpeg once:
   winget install Gyan.FFmpeg
   Close and reopen the terminal, check: ffmpeg -version
3. Put source videos in input/ (large videos are gitignored - do not commit them).
4. Edit, e.g.:
   python scripts/video_tools.py vertical input/in.mp4 output/reel.mp4
   python scripts/video_tools.py trim input/in.mp4 output/clip.mp4 --start 00:00:05 --duration 10

## Make a new video (no camera footage)
Option A - MoneyPrinterTurbo (CPU): download the Windows x64 ZIP from its
GitHub Releases, extract, run MoneyPrinterTurbo.exe, paste a free Gemini API
key from Google AI Studio in its settings only (never in chat / never commit it).
Option B - AI generation: run the Wan 2.1 Colab notebook on a T4 GPU,
download the MP4 into input/, then edit it with the tools above.

## Muse <-> Antigravity workflow
- Pull in Antigravity before you start.
- Muse pushes changes on a muse/... branch and opens a PR.
- You review, merge, and pull in Antigravity.
- Never commit API keys or large video files.

## Prompts to give Antigravity's agent
- "Use scripts/video_tools.py to make a 1080x1920 vertical reel from input/in.mp4, keep audio, save to output/reel.mp4, then verify it with ffprobe."
- "Trim input/in.mp4 from 0:05 for 10 seconds, burn in input/captions.srt, export output/final.mp4."
