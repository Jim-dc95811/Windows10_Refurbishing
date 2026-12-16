#!/usr/bin/env python3
"""
Magic Cabinet - brick 3 sweep: the JPEG-quality knob for the ONE expensive case.

Brick 3 showed full-motion full-screen is the only heavy content (~237 Mbps @1080p30 at JPEG q70).
This sweeps JPEG quality on the same captured full-motion so there's a concrete dial: if full-motion
ever needs to be leaner on a given wire, here's quality-vs-bytes. Static content is free regardless.

Run:  python3 brick3b_jpeg_sweep.py [WxH]     (default 1920x1080; needs Pillow + Playwright chromium)
"""
import io, os, sys, time
from PIL import Image
from playwright.sync_api import sync_playwright

W, H, TILE = 1920, 1080, 40
if len(sys.argv) > 1 and "x" in sys.argv[1]:
    W, H = map(int, sys.argv[1].lower().split("x"))
COLS, ROWS = W // TILE, H // TILE
HERE = os.path.dirname(os.path.abspath(__file__))
FRAMES, SKIP = 20, 3
QUALS = [25, 40, 55, 70, 85]
GIG_BYTES = 1_000_000_000 / 8


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto("file://" + os.path.join(HERE, "brick3_scene_motion.html"))
        pg.wait_for_timeout(400)
        last = [None] * (COLS * ROWS)
        per_q = {q: [] for q in QUALS}          # per-frame total bytes at each quality
        changed_counts = []
        for n in range(FRAMES):
            img = Image.open(io.BytesIO(pg.screenshot())).convert("RGB").resize((W, H))
            qb = {q: 0 for q in QUALS}
            changed = 0
            for r in range(ROWS):
                for c in range(COLS):
                    crop = img.crop((c*TILE, r*TILE, c*TILE+TILE, r*TILE+TILE))
                    h = hash(crop.tobytes())
                    idx = r*COLS + c
                    if h != last[idx]:
                        last[idx] = h; changed += 1
                        for q in QUALS:
                            bf = io.BytesIO(); crop.save(bf, "JPEG", quality=q); qb[q] += bf.getbuffer().nbytes
            changed_counts.append(changed)
            for q in QUALS:
                per_q[q].append(qb[q])
        b.close()

    print("Magic Cabinet brick 3 sweep - JPEG quality vs bytes, full-motion full-screen @%dx%d" % (W, H))
    print("steady-state changed tiles/frame: %.0f / %d (full motion)\n"
          % (sum(changed_counts[SKIP:])/len(changed_counts[SKIP:]), COLS*ROWS))
    print("   quality   KB/frame     Mbps @30fps    %% of a gig LAN")
    for q in QUALS:
        avg = sum(per_q[q][SKIP:]) / len(per_q[q][SKIP:])
        mbps = avg * 30 * 8 / 1e6
        print("     q%-3d   %8.1f     %8.1f       %5.1f%%" % (q, avg/1024, mbps, mbps*1e6/8/GIG_BYTES*100))
    print("\nStatic/normal screens stay 0 regardless. This dial only ever matters for full-motion,")
    print("and even q85 fits a gig LAN with room; the deep buffer covers the rest.")


if __name__ == "__main__":
    main()
