# Magic Cabinet — the build

> **December 19, 2026 update:** This is retained as the earlier custom video-transport investigation, not the recommended Shield 11 live-media installation. Jim subsequently confirmed smooth initial playback with stock OBS Studio 33.0.3 + MediaMTX 1.22.1 (WebRTC to the existing Windows 10 browser), without Python or custom relay code. See the [current S-G live-media pictogram and theory](../docs/shield11-live-media.html) and [revised manual/configuration downloads](https://drive.google.com/drive/folders/19zilHZUTCSo5df1Hr6edaghP6K80c5Vv?usp=drive_link). The historical status and experimental code below are preserved; do not interpret them as the present default build.


The working build of the **Magic Cabinet** vision (dumb-universal screen mirror). Read in this order:
**`../Magic Cabinet.md`** (the vision / why) → **`BUILD_LOG.md`** (the brick-by-brick journal, the
wire-format contract, every finding and number) → the brick files below.

> **Status (2026-12-17): the product is RECORD-AND-FORWARD, and it played perfect video at the far end on
> the real VM→Win10 LAN.** The current build is **`transport_device/`** (ffmpeg → independently-playable
> muxed 5s MP4 chunks → stdlib range server → double-buffered native `<video>` replay behind a deep buffer).
> The video is a recording being watched, so latency and A/V-sync are non-issues. **The bricks below
> (dxcam dirty-tile → coalesced JPEG → SSE, then request/ack `frame_hub.py`) are the SUPERSEDED
> live-pixel-stream investigation** — a low-latency push can't cross the LAN smoothly; the whole trail and
> why record-and-forward replaced it is in `../HISTORY.md`. They stay here only as reference. Next rung =
> audio + continuous. Full log: `BUILD_LOG.md` + the repo `CLAUDE.md` Current State.

## The product path — `transport_device/` (CURRENT)

Record-and-forward, proven perfect on the real VM→Win10 LAN (2026-12-17, video-only first rung).

| File | What it is | Run it |
|---|---|---|
| `transport_device/Record 5s chunks on the VM.bat` | ffmpeg: capture this screen → independently-playable muxed 5s MP4 chunks (keyframe per boundary) | on the VM *(needs ffmpeg)* |
| `transport_device/transport_server.py` | stdlib range-capable server: `/chunks` (sorted list) + `/media/<name>` | `python3 transport_server.py --dir chunks --port 8822` *(no deps)* |
| `transport_device/player.html` | double-buffered native `<video>`: polls `/chunks`, plays in order, pre-loads next, swaps on `ended`, loops | open `http://<vm-ip>:8822/` on the Win10 box |
| `transport_device/test_replay.py` | headless Playwright proof of the replay/loop half (3/3 chunks, transitions on the 5s boundaries, 0 errors) | `python3 test_replay.py` |

**Next rung = audio:** add `-f dshow -i audio="<device>"` to the recorder (drop `-an`) + go continuous
(`-segment_wrap`, drop `-t 20`). Find the device with `ffmpeg -list_devices true -f dshow -i dummy`.

---

## The bricks — SUPERSEDED live-pixel-stream investigation (reference only; see `../HISTORY.md`)

| # | File(s) | What it proves | Run it |
|---|---|---|---|
| 1 | `brick1_viewer_demo.html` | viewer + buffer + fan-out, and **froze the wire-format contract** | open the `.html` in any browser |
| 2 | `brick2_hub.py` + `brick2_viewer.html` | **real transport** (SSE) + per-tile PNG + **first measured bytes/sec** | `python3 brick2_hub.py` → open `http://localhost:8808/` in two tabs *(needs Pillow)* |
| 3 | `brick3_capture_measure.py` + `brick3_scene_*.html` | **real screen capture** + **honest full-motion cost** | `python3 brick3_capture_measure.py` *(needs Pillow + Playwright chromium)* |
| 4 | `brick4_capture_hub.py` | the **whole pipe end-to-end on real content** (brick-2 viewer reused verbatim) | `python3 brick4_capture_hub.py [url]` → open `http://localhost:8809/` *(needs Pillow + Playwright)* |
| 4b | `brick4b_hybrid_hub.py` + `brick4b_viewer.html` | the **production-shaped pipe**: wire-format v2 (dirty **rectangles**) + connected-components **coalescing** + JPEG. Static page sent once, a video window = **1 region ~2 Mbps live** | `python3 brick4b_hybrid_hub.py [url]` → `http://localhost:8810/` *(needs Pillow + Playwright)* |
| 5 / 6 | `brick6_vm_hub.py` + `brick6_viewer.html` + `cabinet_audio.py` | real VM (dxcam/DDA) capture → self-healing SSE pipe → **first PC-to-PC video+audio feed** (2026-12-16). ⚠ **the SSE viewer is the DEAD BRANCH** — compounds on a real LAN client | run on the VM; superseded by `frame_hub.py` for the transport |
| A/B | `transport_ab/` (`cab_sender.py` + `cab_receiver.py` + `frame_receiver.py`) | **known-input transport test**: proved push (MJPEG/SSE) compounds 231→4093 ms under a slow client; **request/ack stays ~18 ms** | `python3 transport_ab/cab_sender.py` + a receiver *(sandbox, no deps)* |
| ★ | `frame_hub.py` | **the proven transport — request/ack (one-frame-in-flight)** + native double-buffered `<img>` viewer. ~24 fps on the real Win10 | `python3 frame_hub.py` → `http://<vm-ip>:8821/` *(needs dxcam + cv2 + numpy)* |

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
