#!/usr/bin/env python3
"""
Magic Cabinet - brick 3 coalesce test: the REAL full-motion lever.

The JPEG-quality sweep showed quality barely helps full-motion because per-tile JPEG is
header-dominated. The real lever is COALESCING: when many tiles are dirty, encode their
bounding box as ONE JPEG instead of N little ones (one header, DCT across the whole image).
For full motion (every tile dirty) the bounding box = the whole frame, so this measures
per-tile tiles vs a single whole-frame JPEG. This is exactly what mature mixed-mode remote
display does (RDP: a video region goes to one video codec, not per-tile).

Run:  python3 brick3c_coalesce.py [WxH]    (default 1920x1080; needs Pillow + Playwright chromium)
"""
import io, os, sys
from PIL import Image
from playwright.sync_api import sync_playwright

W, H, TILE = 1920, 1080, 40
SCENE = "brick3_scene_motion.html"
for a in sys.argv[1:]:                                    # [WxH] and/or [scene.html], any order
    if a.endswith(".html"): SCENE = a
    elif "x" in a: W, H = map(int, a.lower().split("x"))
COLS, ROWS = W // TILE, H // TILE
HERE = os.path.dirname(os.path.abspath(__file__))
FRAMES, SKIP, Q = 20, 3, 70


def jpg(im):
    b = io.BytesIO(); im.save(b, "JPEG", quality=Q); return b.getbuffer().nbytes


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto("file://" + os.path.join(HERE, SCENE)); pg.wait_for_timeout(400)
        last = [None] * (COLS * ROWS)
        tiled, whole, changed = [], [], []
        for n in range(FRAMES):
            img = Image.open(io.BytesIO(pg.screenshot())).convert("RGB").resize((W, H))
            tb = 0; ch = 0; minc = minr = 10**9; maxc = maxr = -1
            for r in range(ROWS):
                for c in range(COLS):
                    crop = img.crop((c*TILE, r*TILE, c*TILE+TILE, r*TILE+TILE))
                    h = hash(crop.tobytes()); idx = r*COLS+c
                    if h != last[idx]:
                        last[idx] = h; ch += 1; tb += jpg(crop)
                        minc, maxc = min(minc, c), max(maxc, c); minr, maxr = min(minr, r), max(maxr, r)
            # coalesce the dirty tiles into their bounding box, one JPEG
            if ch:
                box = img.crop((minc*TILE, minr*TILE, (maxc+1)*TILE, (maxr+1)*TILE))
                wb = jpg(box)
            else:
                wb = 0
            tiled.append(tb); whole.append(wb); changed.append(ch)
        b.close()

    def mbps(avg): return avg * 30 * 8 / 1e6
    at, aw = sum(tiled[SKIP:])/len(tiled[SKIP:]), sum(whole[SKIP:])/len(whole[SKIP:])
    ac = sum(changed[SKIP:])/len(changed[SKIP:])
    print("Magic Cabinet brick 3 coalesce - full-motion @%dx%d, JPEG q%d" % (W, H, Q))
    print("changed tiles/frame: %.0f / %d (full motion -> dirty box = whole frame)\n" % (ac, COLS*ROWS))
    print("   approach                       KB/frame    Mbps @30fps    %% of a gig LAN")
    print("   per-tile JPEG (N headers)       %8.1f    %8.1f       %5.1f%%" % (at/1024, mbps(at), mbps(at)/1000*100))
    print("   coalesced region (1 JPEG)       %8.1f    %8.1f       %5.1f%%" % (aw/1024, mbps(aw), mbps(aw)/1000*100))
    print("   -> coalescing is %.1fx smaller on full motion" % (at/aw if aw else 0))
    print("\nLesson: tile the STATIC screen (cheap dirty updates); COALESCE a moving region into one")
    print("JPEG (kills per-tile header waste). Hybrid = the mature mixed-mode design, now measured.")


if __name__ == "__main__":
    main()
