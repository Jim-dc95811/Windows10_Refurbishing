# Magic Cabinet — the build

The working build of the **Magic Cabinet** vision (dumb-universal screen mirror). Read in this order:
**`../Magic Cabinet.md`** (the vision / why) → **`BUILD_LOG.md`** (the brick-by-brick journal, the
wire-format contract, every finding and number) → the brick files below.

> **Status (2026-12-16): the software pipe is PROVEN end to end (bricks 1–4).** What's left is
> hardware-tied (fast OS capture, then the real VM + WebView2 viewer + Shield 11 airgap) — not
> design-risk.

## The bricks

| # | File(s) | What it proves | Run it |
|---|---|---|---|
| 1 | `brick1_viewer_demo.html` | viewer + buffer + fan-out, and **froze the wire-format contract** | open the `.html` in any browser |
| 2 | `brick2_hub.py` + `brick2_viewer.html` | **real transport** (SSE) + per-tile PNG + **first measured bytes/sec** | `python3 brick2_hub.py` → open `http://localhost:8808/` in two tabs *(needs Pillow)* |
| 3 | `brick3_capture_measure.py` + `brick3_scene_*.html` | **real screen capture** + **honest full-motion cost** | `python3 brick3_capture_measure.py` *(needs Pillow + Playwright chromium)* |
| 4 | `brick4_capture_hub.py` | the **whole pipe end-to-end on real content** (brick-2 viewer reused verbatim) | `python3 brick4_capture_hub.py [url]` → open `http://localhost:8809/` *(needs Pillow + Playwright)* |
| 4b | `brick4b_hybrid_hub.py` + `brick4b_viewer.html` | the **production-shaped pipe**: wire-format v2 (dirty **rectangles**) + connected-components **coalescing** + JPEG. Static page sent once, a video window = **1 region ~2 Mbps live** | `python3 brick4b_hybrid_hub.py [url]` → `http://localhost:8810/` *(needs Pillow + Playwright)* |

`*_proof.png` = the headless proof screenshot for each brick.

## The headline numbers (measured, not claimed)

- **Static / normal screen** (reading, a form, a map at rest): **0 Mbps**. Free.
- **A video in a window (the real use case):** **~5 Mbps = 0.5% of a gig LAN** (coalesced; only the window
  region ships, the static page sends nothing). This is the number that actually matters.
- **Full-motion full-screen** (every tile changing): **~240 Mbps @1080p30** with *naive* per-tile JPEG
  (24% of a gig LAN) → **~35 Mbps (3.5%)** once you **coalesce** the moving region into one JPEG (measured
  6.8× win; the obvious optimization). So full-motion costs ~4× a real codec's ~8 Mbps while staying dumb +
  universal + own-both-ends — and the **free LAN makes even the naive number free** (24% vs 0.8%).
- **The hybrid rule:** tile the *static* screen (cheap dirty updates), coalesce a *moving region* into one
  JPEG (kills per-tile header waste). That's RDP's mixed-mode, measured for our case.
- Light content over the wire measured at **~0.86 Mbps/viewer**; one-to-many is the same bytes fanned to N.

## What's left (needs Jim's hardware)  ·  full spec: `HARDWARE_BRICKS.md`

- **Brick 3b** — swap `page.screenshot()` for **DXGI Desktop Duplication** (fast Windows OS capture) for
  real 30–60 fps capture.
- **Brick 5** — producer on a disposable Win11 VM; viewer = the owned **WebView2** window (P25 `P25Display`
  pattern); ride the **Shield 11 airgap** (leg C, pixels only); measure full-motion over the real LAN with
  the buffer absorbing jitter.
