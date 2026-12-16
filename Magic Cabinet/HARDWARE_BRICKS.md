# Magic Cabinet — the hardware bricks (handoff spec)

*The software pipe (bricks 1–4) is proven. These two bricks need Jim's bench. This spec is researched and
sourced so the bench session (Jim + a future Claude) can execute without re-deriving. Read `BUILD_LOG.md`
first for the frozen wire-format contract — these bricks only change the two ends, never the contract.*

---

## Brick 3b — fast real OS capture (replaces `page.screenshot()`)

**Goal:** the producer grabs real frames at 30–60 fps from a Windows VM, instead of the ~5–7 fps headless
browser screenshot used in the sandbox. One function swap; everything downstream is already proven.

**Library:** **DXcam** (Windows-only, built on DXGI **Desktop Duplication**), or its maintained forks
**BetterCam / RapidShot**. Benchmarked at **~239 fps on 1080p** (vs python-mss ~76, D3DShot ~118), official
wheels CPython 3.10–3.14. ([DXcam](https://github.com/ra1nty/DXcam))

**Usage (replaces the capture call in `brick4_capture_hub.py`):**
```python
import dxcam
cam = dxcam.create()                       # or create(output_color="BGR")
frame = cam.grab(region=(l, t, r, b))      # numpy array; the window's screen rect. None if nothing changed.
# frame -> PIL Image.fromarray(frame) -> the SAME tile/dirty/encode/broadcast as brick 4
```
- **`grab()` returns `None` when no new frame has rendered** — a free, hardware-level "nothing changed"
  signal. Use it to skip whole idle frames (cheaper than our per-tile hash for the static case).
- **Capture scope:** Desktop Duplication captures a **whole monitor/output, not a single window**
  ([MS Desktop Duplication API](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/desktop-duplication-api)).
  Capture the output and **crop to the browser-like window's screen rect** via `region=`.
- **Free dirty-regions:** raw DDA hands each frame **dirty-rect + move-rect metadata** — the OS already
  tells you what changed. A later optimization can drive tile selection straight from DDA's dirty rects and
  drop our hash entirely. (DXcam exposes the None/new-frame signal; the raw rects need the lower-level API.)

**⚠ Two caveats to validate at the bench (both real, both sourced):**
1. **DRM blackout — this corrects a vision over-claim (see below).** Desktop Duplication (and Windows
   Graphics Capture) **deliberately black out hardware-DRM-protected surfaces** — "The API provides
   protection against accessing protected video content" ([MS](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/desktop-duplication-api)).
   So premium protected video (Netflix-class, HDCP/Widevine-L1 hardware path) captures as **black**. The
   mirror is universal for *everything the OS doesn't protect from capture* — which is nearly all real
   content (YouTube in a browser, maps, dashboards, docs, webcams all capture fine) but **not** premium DRM
   streaming. Rarely relevant to the field use case; must not be claimed away.
2. **VM / Remote-Desktop fragility.** DDA can fail or return stale frames **over an RDP session** and on
   some headless/virtual displays. Our producer runs **locally on the VM** (not over RDP), capturing the
   VM's own virtual display (VirtualBox VBoxSVGA) — generally works with an active console, but **must be
   validated on the actual VM**. Fallbacks if DDA won't bind the virtual display: the **winrt / Windows
   Graphics Capture** backend (DXcam supports it; also needed for cursor), or GDI **BitBlt** (slower, but
   works anywhere). ("If a user can view it on the local console, it can be duplicated" — so a VM with an
   active display is the supported case.)

**Done when:** the brick-4 hub, with `cam.grab()` in place of `page.screenshot()`, serves a real VM window
to the brick-2 viewer at 30+ fps, and the measured bytes match brick 3's numbers.

---

## Brick 5 — the real deployment (VM producer + WebView2 viewer + Shield 11 airgap)

**Producer (on the disposable Win11 VM):** `brick4_capture_hub.py` with the brick-3b capture, capturing a
browser-like window (or the whole VM desktop). Needs Python + `dxcam` + Pillow on the VM. The VM is the
internet-facing avatar that already absorbs the risk.

**Viewer (on the Win10):** the owned **WebView2** window — the **P25 appliance `P25Display` pattern** (same
Chromium core that ran the brick-1/2/4 viewers), pointed at the VM hub's URL. It loads `brick2_viewer.html`
(or its production descendant) and opens the `EventSource`. ⚠ **WebView2 needs the Evergreen Runtime
installed** (the family's silent-breaker landmine) — do it in the online-once window before the box is
frozen.

**Transport / airgap:** rides **Shield 11 leg C** unchanged — the Win10 opens the viewer, only tiles/pixels
cross, no web data ever lands on the Win10. **RDP stays the control plane** (the crutch) beside the mirror;
the mirror is the parallel video pipe. Fan the same stream to N Win10 viewers for one-to-many.

**Measure:** full-motion over the **real gig LAN** with the deep buffer absorbing capture/encode jitter;
confirm the ~237 Mbps-class full-motion number and the buffer's "producer averages 30 fps" behavior (it may
lurch and catch up; the viewer never sees it).

**Later (brick 6, not now):** an input back-channel (mouse/keyboard from the viewer to the VM window) so the
mirror can eventually **replace** RDP instead of riding beside it. Out of scope until the display path is
solid.

---

## The honest DRM correction (propagate it)

Earlier in the vision thread "DRM included" was stated as a flat win ("DRM is upstream of decode; by the
time it's pixels it's just pixels"). That is true for a **human looking at the glass**, but **not for the
capture path**: the OS enforces protected-surface blackout exactly at DDA/WGC. So the accurate claim is:
**the mirror captures anything the OS doesn't protect from capture — which is nearly everything real work
needs, but not premium DRM video.** `../Magic Cabinet.md` has been corrected to say this.

---

## Audio — the "with sound" half (design, sourced)

The magic cabinet is *pixels on a screen **with sound***. The bricks so far mirror video only; audio is a
separate, cheap, already-solved stream.

- **Capture (on the VM):** **WASAPI loopback** — Windows' documented "record what you hear" path
  ([MS Loopback Recording](https://learn.microsoft.com/en-us/windows/win32/coreaudio/loopback-recording)).
  In Python: **PyAudioWPatch** (a PortAudio/PyAudio fork with WASAPI loopback,
  [PyPI](https://pypi.org/project/PyAudioWPatch)). For a *single app's* audio (just the browser-like
  window), Win10 2004+ has **Application Loopback** capture
  ([MS sample](https://learn.microsoft.com/en-us/samples/microsoft/windows-classic-samples/applicationloopbackaudio-sample/)).
- **Transport + playback:** reuse the **family's proven pattern** — the Lookout already streamed raw PCM
  over a WebSocket to the browser's **Web Audio API** and played it gaplessly (`lookout_audio.py`). Same
  here: a second stream beside the tile stream, PCM → Web Audio in the viewer.
- **Bandwidth is a non-issue:** 48 kHz / 16-bit / stereo PCM ≈ **1.5 Mbps** — a rounding error next to the
  video (and next to a gig LAN). No codec needed; raw is fine (dumb/universal, same as the tiles).
- **A/V sync falls out of the buffer for free:** delay the audio by the **same buffer depth** as the video.
  Because both play from behind the same deep buffer, they stay locked — the identical mechanism that gave
  multi-viewer sync (everyone plays the same stream at the same delay). One knob (buffer ms) keeps picture
  and sound together.
- **One caveat mirrors the video DRM one:** protected-audio paths can also be blocked from loopback for
  DRM-protected content — same rare exception, same irrelevance to the field use case.

**Net:** audio is a small, known, cheap add-on that rides the exact same own-both-ends + deep-buffer model
as the video. It does not change the bandwidth story or the architecture — it's one more stream behind the
same buffer.

---

## Brick 3b note — use DDA's dirty-rects to coalesce (measured 6.8× win)

Brick 3c measured that **coalescing a moving region into one JPEG is ~6.8× smaller** than per-tile
(full-motion 1080p: 237 → **35 Mbps**). The input that makes coalescing robust — *which* rectangles
changed — is exactly what **Desktop Duplication hands you for free** as dirty-rect + move-rect metadata.
So brick 3b should, per frame: take DDA's dirty rects → (optionally merge nearby ones) → encode **each
region as one JPEG** → send `{x, y, w, h, jpeg}` updates. This is why no synthetic coalescer was built in
the sandbox: a hand-rolled dirty-rect finder would just be thrown away when DDA provides the real ones.
The wire format generalizes cleanly from brick-1's fixed `{col,row,pix}` tiles to `{x,y,w,h,pix}` regions —
the tile grid was the mechanism proof; **dirty-rectangles is the production contract**, and the viewer's
`drawImage(img, x, y)` already handles arbitrary rects.

**Hybrid encode rule (the measured design):** static areas → nothing; a small moving area (cursor, a video
window) → that region as one JPEG; a full-motion full screen → the whole frame as one JPEG (= MJPEG). One
code path, driven by the size/shape of the dirty region DDA reports.

---

## Brick 7 (later) — the input back-channel: replacing RDP

*(Renamed from "brick 6": the self-healing mirror rev took the name brick 6 — `brick6_vm_hub.py` + `brick6_viewer.html`, proven 2026-12-16. The input back-channel is brick 7.)*

Today RDP is the control-plane crutch beside the mirror. To eventually **ditch RDP**, the viewer sends
input back to the VM window:
- **Viewer side (browser/WebView2):** capture `mousemove/down/up/wheel` and `keydown/up`, map coordinates
  from the painted canvas back to VM screen coordinates, send over a back-channel (a WebSocket — the one
  place the mirror genuinely wants bidirectional, vs SSE's one-way video). Cheap: input is a trickle.
- **VM side:** a small agent injects the events into the captured window — Windows **`SendInput`**
  (`win32api`/`ctypes`), or a higher-level driver (e.g. `pywinauto`/`pyautogui`) for the first cut.
- **Latency:** input is the ONE thing that wants low latency (the video can stay deeply buffered; the
  cursor cannot). So brick 6 likely runs input on its own low-latency path while the video keeps its deep
  buffer — the two planes decouple. This is also exactly why RDP stays the crutch until brick 6 is solid:
  RDP already solved low-latency input, and there's no reason to rebuild that until the display path proves
  out.
- **Airgap:** unchanged — input flows Win10 → VM (the same direction as the RDP control already allowed);
  no web data reaches the Win10.

Out of scope until bricks 3b + 5 prove the display path on real hardware. Listed so the full road — mirror
beside RDP (now) → mirror replaces RDP (brick 6) — is on record.
