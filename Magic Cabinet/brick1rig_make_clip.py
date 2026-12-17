#!/usr/bin/env python3
"""
Magic Cabinet - brick 1 rig: generate the KNOWN test clip.

A controlled input so every gap is measurable (the TPKX-test-tile / known-plaintext
trick). One 60 s / 1280x720 / 30 fps clip that tests BOTH planes at once:

  - a burned-in FRAME counter + timecode          -> see a dropped video frame
  - a white FLASH + a 1 kHz BEEP on the SAME frame, once per second
        -> the direct A/V-sync marker: at the viewer, (beep heard) - (flash seen) = drift (ms)
  - a MOTION band whose height RAMPS 0 -> ~70% over the minute
        -> one playthrough sweeps the producer load; we read the second/frame where it breaks

Played full-screen on the VM, dxcam captures the picture and the OS loopback captures
the beeps, so the one clip drives the whole pipe. Reproducible: same bytes every run.

Renders frames as raw RGB to ffmpeg stdin; builds the beep track in numpy; muxes to H.264/AAC.
Run here (needs numpy, Pillow, ffmpeg):  python3 brick1rig_make_clip.py <out.mp4>
"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SECS = 1280, 720, 30, 60
NFR = FPS * SECS
AR = 48000                      # audio sample rate
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OUT = sys.argv[1] if len(sys.argv) > 1 else "cabinet_test_clip.mp4"

big = ImageFont.truetype(FONT, 46)
med = ImageFont.truetype(FONT, 30)
BG = (32, 40, 51)

# scrolling-bars pattern for the motion band: every pixel changes each frame (all tiles
# in the band go dirty) without the max-entropy file size of pure white noise.
bx = np.arange(W)
def band(height, phase):
    if height <= 0:
        return None
    cols = (np.sin((bx * 0.06) + phase) * 0.5 + 0.5)        # 0..1 moving bars
    row = np.stack([ (cols*255).astype(np.uint8),
                     (np.roll(cols,120)*255).astype(np.uint8),
                     (np.roll(cols,240)*255).astype(np.uint8) ], axis=1)   # W x 3
    return np.repeat(row[None, :, :], height, axis=0)        # height x W x 3

enc = subprocess.Popen(
    ["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),
     "-i","pipe:0","-an","-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p",
     "/tmp/_b1_video.mp4"], stdin=subprocess.PIPE)

for n in range(NFR):
    sec = n / FPS
    flash = (n % FPS == 0)                                   # one frame per second
    img = Image.new("RGB", (W, H), (255,255,255) if False else BG)
    arr = np.asarray(img).copy()
    # ramping motion band at the bottom (0% at t=0 -> ~70% at t=60s)
    cov = n / NFR * 0.70
    bh = int(H * cov)
    if bh > 0:
        b = band(bh, n * 0.5)
        arr[H-bh:H, :, :] = b
    img = Image.fromarray(arr)
    d = ImageDraw.Draw(img)
    # burned-in counter + timecode (top-left)
    d.text((24, 20), f"FRAME {n:05d}", font=big, fill=(230,238,247))
    mm = int(sec//60); ss = sec - mm*60
    d.text((24, 78), f"T {mm:02d}:{ss:06.3f}", font=med, fill=(150,176,205))
    d.text((24, 120), f"MOTION {cov*100:4.1f}%", font=med, fill=(240,180,84))
    # the SYNC marker: a big white box dead-center on the flash frame
    if flash:
        d.rectangle([W//2-220, H//2-220, W//2+220, H//2+220], fill=(255,255,255))
        d.text((W//2-150, H//2-30), f"SYNC {int(round(sec)):02d}", font=big, fill=(0,0,0))
    enc.stdin.write(np.asarray(img).tobytes())
    if n % 150 == 0:
        print(f"  frame {n}/{NFR}  ({cov*100:.0f}% motion)")
enc.stdin.close(); enc.wait()
print("video done")

# beep track: 1 kHz, 80 ms, at each whole second, aligned to the flash frame; silence else
audio = np.zeros(AR*SECS, dtype=np.float32)
t = np.arange(int(AR*0.08))/AR
beep = (0.6*np.sin(2*np.pi*1000*t)).astype(np.float32)
beep *= np.minimum(1, np.minimum(t*200, (t[-1]-t)*200))      # tiny fade to avoid clicks
for k in range(SECS):
    s = k*AR
    audio[s:s+len(beep)] += beep
stereo = np.stack([audio, audio], axis=1)
pcm = (stereo*32767).astype("<i2").tobytes()
subprocess.run(["ffmpeg","-y","-f","s16le","-ar",str(AR),"-ac","2","-i","pipe:0",
                "-c:a","aac","/tmp/_b1_audio.m4a"], input=pcm, check=True)
print("audio done")

subprocess.run(["ffmpeg","-y","-i","/tmp/_b1_video.mp4","-i","/tmp/_b1_audio.m4a",
                "-c","copy","-shortest", OUT], check=True)
print("wrote", OUT)
