#!/usr/bin/env python3
"""
Magic Cabinet - brick 3: a REAL screen-capture producer, and the honest full-motion cost.

Brick 2 proved the transport on a light synthetic scene. The open question it left:
what does a tile mirror actually COST on real, arbitrary screen content - especially
full-motion video, the one hard rectangle?

This captures REAL rendered pixels (headless Chromium via Playwright = "screen capture
of whatever is on the glass"), tiles each frame, dirty-detects, and encodes the changed
tiles both as PNG (lossless) and JPEG q70 (cheap lossy), measuring bytes for two scenes:
  - a mostly-static reading screen (the common case)
  - a full-screen moving scene (stand-in for full-motion video, the worst case)

It reports steady-state bytes/sec normalized to 30 fps, at 640x360 and projected to 1080p,
as a % of a 1 Gbps LAN. This proves "capture anything on a screen -> the same tile contract"
(the magic-cabinet universality) and puts a real number on the hard rectangle.

Run:  python3 brick3_capture_measure.py        (needs Pillow + Playwright chromium)
"""
import io, os, time, sys
from PIL import Image
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("needs Playwright:  pip install playwright && playwright install chromium"); sys.exit(1)

W, H, TILE = 640, 360, 40
COLS, ROWS = W // TILE, H // TILE
HERE = os.path.dirname(os.path.abspath(__file__))
FRAMES = 45          # captured per scene
SKIP = 3             # drop keyframe + settle frames from the steady-state average
GIG_BYTES = 1_000_000_000 / 8


def enc(crop, fmt, q=None):
    b = io.BytesIO()
    crop.save(b, fmt, quality=q) if q else crop.save(b, fmt)
    return b.getbuffer().nbytes


def measure(page, label):
    last = [None] * (COLS * ROWS)
    frames = []  # per-frame (changed, png_bytes, jpg_bytes)
    t0 = time.time()
    for n in range(FRAMES):
        png = page.screenshot()                       # the "screen grab"
        img = Image.open(io.BytesIO(png)).convert("RGB").resize((W, H))
        changed = pngb = jpgb = 0
        for r in range(ROWS):
            for c in range(COLS):
                crop = img.crop((c*TILE, r*TILE, c*TILE+TILE, r*TILE+TILE))
                h = hash(crop.tobytes())
                idx = r*COLS + c
                if h != last[idx]:
                    last[idx] = h
                    changed += 1
                    pngb += enc(crop, "PNG")
                    jpgb += enc(crop, "JPEG", 70)
        frames.append((changed, pngb, jpgb))
    cap_fps = FRAMES / (time.time() - t0)

    ss = frames[SKIP:]
    avg_changed = sum(f[0] for f in ss) / len(ss)
    avg_png = sum(f[1] for f in ss) / len(ss)
    avg_jpg = sum(f[2] for f in ss) / len(ss)

    def line(name, per_frame_bytes):
        bps30 = per_frame_bytes * 30                   # bytes/sec normalized to 30 fps
        mbps = bps30 * 8 / 1e6                          # Mbps at THIS capture resolution (W x H)
        pct = bps30 / GIG_BYTES * 100
        s = "    %-5s  %8.1f KB/frame   %7.1f Mbps @%dx%d   (%.1f%% of a gig LAN)" % (
            name, per_frame_bytes / 1024, mbps, W, H, pct)
        if (W, H) == (640, 360):                        # only the 360p run shows a 1080p projection
            s += "   [x9 area -> ~%.0f Mbps @1080p]" % (mbps * 9)
        return s

    print("\n== %s ==" % label)
    print("  captured %d frames at %.1f fps (headless; projections normalize to 30 fps)" % (FRAMES, cap_fps))
    print("  steady-state changed tiles/frame: %.1f / %d  (%.0f%%)"
          % (avg_changed, COLS*ROWS, 100*avg_changed/(COLS*ROWS)))
    print(line("PNG", avg_png))
    print(line("JPEG", avg_jpg))
    return avg_changed, avg_png, avg_jpg


def main():
    global W, H, COLS, ROWS
    if len(sys.argv) > 1 and "x" in sys.argv[1]:            # optional:  python3 brick3_...py 1920x1080
        W, H = map(int, sys.argv[1].lower().split("x"))
        COLS, ROWS = W // TILE, H // TILE
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        print("Magic Cabinet brick 3 - real screen-capture producer, honest byte cost")
        print("frame %dx%d, tile %d -> %d tiles" % (W, H, TILE, COLS*ROWS))

        pg.goto("file://" + os.path.join(HERE, "brick3_scene_static.html"))
        pg.wait_for_timeout(400)
        measure(pg, "STATIC reading screen (the common case)")

        pg.goto("file://" + os.path.join(HERE, "brick3_scene_motion.html"))
        pg.wait_for_timeout(400)
        measure(pg, "FULL-MOTION full-screen (stand-in for video, the worst case)")

        b.close()
    print("\nReading: a gig LAN is 1000 Mbps. Static screens are a rounding error. Full-motion")
    print("full-screen is 1-2 orders heavier, but JPEG tiles keep even 1080p inside the wire -")
    print("and the deep buffer lets the producer AVERAGE 30 fps instead of hitting it live.")


if __name__ == "__main__":
    main()
