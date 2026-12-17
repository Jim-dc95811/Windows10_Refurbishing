
## 2026-12-17 (latest) — RECORD-AND-FORWARD PROVEN ON THE REAL LAN (the pivot works)

The 5-second transport device played **perfect video at the far end** on the real VM->Win10 path
(Jim: "complete success, perfect replayed video at the far end"). This is the whole Magic Cabinet
video problem reframed and solved: the video plane is a RECORDING being watched, not a live stream,
so latency and A/V-sync stop mattering -- a deep buffer absorbs paint hiccups and sync is built in
(video+audio muxed into one stream). The LAN path that jammed every push/request-ack attempt plays
flawlessly this way.

Device (`Magic Cabinet/transport_device/`): ffmpeg `-f segment -segment_time 5` with keyframes forced
at each boundary cuts the source into independently-playable muxed 5s MP4s; a stdlib ThreadingHTTPServer
(range-capable) serves `/chunks` (sorted list) + `/media/<name>`; `player.html` is two stacked `<video>`
elements that pre-load the next chunk and swap on `ended`, looping. Video-only first rung; proven headless
in the sandbox (3/3 chunks, transitions on the 5s boundaries, 0 errors, real frames decode+differ) then
proven for real VM->Win10.

Workflow (Jim): RDP for all control, NO audio on RDP; to watch a video, start it muted in RDP, minimize
RDP, watch the record-and-forward copy on the Win10 browser -- an RDP drop never touches the video.

Both SSE push and request/ack (frame_hub) are DEAD BRANCHES for the video plane (chased milliseconds that
do not matter here). Next rung: add the VM system audio to the recorder (`-f dshow -i audio="<device>"`,
drop `-an`) + continuous recording (`-segment_wrap`, drop `-t 20`). The one fiddly piece is the Windows
audio-loopback device name (`ffmpeg -list_devices true -f dshow -i dummy` to find it).
# Magic Cabinet — build log

*The running build journal. Vision lives in `../Magic Cabinet.md`; this is the brick-by-brick trail.
Claude is lead; Jim watches it run and steers. Nothing here ships until it's proven.*

## The brick plan (rough, current)

1. **Viewer + fake producer, one box, no network** — prove stitch + buffer + fan-out, nail the wire
   format. ← **DONE (2026-12-16)**
2. **Split producer ↔ viewer across a real transport** — a tiny stdlib hub (SSE or WebSocket) on one
   process, viewers as separate browser tabs/machines. Proves the LAN hop + real network fan-out, and
   lets us *measure actual bytes/sec* for the first time. ← **DONE (2026-12-16)**
3. **Real screen-capture producer + honest full-motion cost** — capture arbitrary real rendered pixels,
   tile → the same contract, and measure the hard case. ← **DONE (2026-12-16, in software via Playwright
   capture; real OS capture is a brick-3b hardware swap)**
4. **Integrate** — producer on a disposable VM, viewer = the owned WebView2 window (P25 `P25Display`
   pattern), riding the Shield 11 airgap (leg C). Then the honest full-motion + buffer measurement.

---

## THE WIRE-FORMAT CONTRACT  *(the durable output of brick 1 — everything downstream honors this)*

- **Grid config** (sent once, on join): `{ tileW, tileH, cols, rows, fps }`.
- **Tile packet** (only for CHANGED tiles): `{ type:'tile', frame, t, col, row, pix }`
  - `t` = producer-clock timestamp (ms). `pix` = the tile's pixels.
  - **Payload is swappable:** brick 1 sends a raw `ImageData` (no encode — "waste bandwidth, it's
    free"); the network brick swaps `pix` for a cheap-compressed blob (JPEG/PNG/WebP per tile). **The
    contract doesn't change** — only the encoding of `pix`.
- **Frame marker**: `{ type:'frameEnd', frame, t }` — this frame's changed tiles are complete; the
  viewer may now schedule the frame.
- **Static tiles are never resent.** A tile persists on the viewer's canvas until a new packet overwrites
  it. That persistence *is* the efficiency win.
- **Keyframe on join**: the producer sends every current tile once to a joining viewer, then deltas only.
  A late joiner always gets the full picture (critical for one-to-many).
- **Buffer / play-from-behind**: the viewer presents frame `t` at wall-clock `t + BUFFER_MS`. Deeper
  buffer = more slack for a slow producer; the viewer never sees the producer lurch.
- **Fan-out**: one `pix` is broadcast to all viewers (they only read it to paint). This literally is
  "encode once, fan the same bytes to N viewers."

---

## Brick 1 — DONE (2026-12-16)

**File:** `brick1_viewer_demo.html` (self-contained; open in any browser). One producer draws a scene
(static UI + a bouncing ball + a running clock), finds changed tiles, and broadcasts them to two
independent viewers, each playing from behind a shared, slider-adjustable buffer. A "re-join viewer B"
button proves the late-join keyframe.

**Proven (headless Playwright harness, all 6 checks PASS):**
- **Dirty detection works** — steady state sends **~6–9 of 144 tiles (4–6%)** per frame; the static UI
  and background are never resent. This is the core efficiency claim, measured.
- **Stitch works** — both viewers reconstruct the full frame from tiles landing out of a persistent
  canvas.
- **Buffer works** — with a 300 ms buffer the viewers present **~316–326 ms behind** the producer and
  play smoothly; raising the slider deepens the delay as expected.
- **Fan-out works** — two viewers paint identical frames from the **same** broadcast bytes.
- **Late-join keyframe works** — a re-joined viewer repaints the whole frame, then resumes on deltas.
- No JS errors.

**Findings (the useful scars):**
1. **Hash fidelity vs. ghosting.** A too-sparse change-detection hash misses thin slivers, so a tile the
   moving ball just *left* reads "unchanged" and never clears → faint ghost trails. Denser sampling
   (step 7 → step 3) mostly fixed it; a couple of faint anti-aliased edge slivers remain. The real
   production fixes: a proper per-tile hash, or **dilate the dirty set by one tile** (resend a changed
   tile's neighbors). Logged, not chased — it's a tunable, not a blocker.
2. **Raw tiles need no encode** on one box, which is why brick 1 is fast and dependency-free. The encode
   cost only appears at the network brick — and even then it's *cheap* per-tile (JPEG-class), because we
   spend bandwidth instead of CPU.
3. **One-to-many is a copy, not a re-encode.** Broadcasting one `ImageData` to both viewers made the
   "encode once, fan the same bytes" point concrete and free.

**What brick 1 deliberately does NOT prove yet:** the network transport itself (it's in-process), real
screen capture, and real bytes/sec over a LAN. Those are bricks 2–4.

**How to run it:** open `brick1_viewer_demo.html` in any browser. Watch the producer's "sending N/144
tiles" readout (that's the dirty-tile win), drag the buffer slider (watch the "behind N ms" track it),
and hit "Re-join viewer B" to see the keyframe repaint.

---

## Brick 2 — DONE (2026-12-16)

**Files:** `brick2_hub.py` (stdlib HTTP + SSE hub, with a **server-side PIL producer**) + `brick2_viewer.html`
(an `EventSource` network viewer). Run `python3 brick2_hub.py` (needs Pillow), open `http://localhost:8808/`
in two tabs. First time the stream crosses a real socket, and first time tiles are **really encoded** (PNG,
base64) — brick 1 cheated with raw in-page ImageData.

**Proven (headless harness, 2 real network viewers, all 7 checks PASS):**
- **Runs at 29.9 fps** server-side (Python + PIL keeps up at 30 fps for a 640×360 frame).
- **Dirty detection over the wire** — ~9 of 144 tiles/frame (6%) encoded + sent; static UI never resent.
- **Both viewers paint from the socket** (network fan-out), each ~300 ms behind the buffer, in sync.
- Server correctly tracks 2 viewers; keyframe-on-join gives each tab the full picture immediately.
- **No ghosting** — PIL's exact per-tile raw-bytes hash catches every change (brick 1's sparse-hash sliver
  problem is gone; the lesson stands for whatever the real producer uses).

**★ THE FIRST REAL BYTES/SEC NUMBER (the whole reason for brick 2):**
- **~105 KB/s = 0.86 Mbps per viewer**, with **worst-case base64 PNG** encoding.
- Two viewers = **1.73 Mbps = 0.17% of a gig LAN.**
- So Jim's "even 10× the traffic is nothing on a gig LAN" is now **measured, not claimed**: 10× this
  scene = ~8.6 Mbps/viewer, still <1% of the wire. WebSocket binary (no base64) would cut ~25% more;
  JPEG tiles would cut far more — neither needed to prove the point.

**Honest caveat (the one that matters):** this is a **light** scene — a small moving ball + a clock on a
static field, i.e. a *mostly-static screen*, which is what most real screens are most of the time (UI,
docs, a web page you're reading). **Full-motion full-screen video is the opposite** — every tile changes
every frame, so the byte count jumps by the ratio of (changed tiles / 144). That is exactly the hard
rectangle, and measuring its real cost is **brick 3's** job. Don't quote the 0.86 Mbps as if it covers a
playing movie — it covers normal screen content.

**Transport note:** SSE was chosen over WebSocket for brick 2 — one-directional (producer→viewers) fits
perfectly, it's pure stdlib on the server, native `EventSource` in the browser, and it fans out by just
writing the same bytes to N held responses (the Lookout/splitter pattern). WebSocket (binary, bidirectional)
is the obvious later swap if we want the ~25% base64 saving or a control back-channel — the contract doesn't
change.

---

## Brick 3 — DONE (2026-12-16)  ·  the real-capture producer + the honest full-motion cost

**Files:** `brick3_capture_measure.py` + two scene pages (`brick3_scene_static.html`,
`brick3_scene_motion.html`). It captures **real rendered pixels** (headless Chromium via Playwright =
"screen-grab whatever is on the glass"), tiles each frame, dirty-detects, and encodes the changed tiles
as PNG *and* JPEG q70, measuring two scenes. This is the first brick on **real, arbitrary content** — the
magic-cabinet universality claim (capture the *result*, not the source) — and it puts a real number on
the one hard rectangle.

**Measured (steady state, projected to 30 fps; 1080p = ×9 the 360p pixel area):**

| scene | changed tiles/frame | PNG | JPEG q70 |
|---|---|---|---|
| **Static reading screen** | **0 / 144 (0%)** | **0 Mbps** | **0 Mbps** |
| **Full-motion full-screen** (video stand-in) | **144 / 144 (100%)** | 32 Mbps @360p · **291 Mbps @1080p** (29% of gig) | 26 Mbps @360p · **238 Mbps @1080p** (24% of gig) |

**What this proves — the thesis, measured end to end:**
- **Normal screens are free.** A screen at rest sends *nothing*; the mirror costs only what moves.
- **Even the worst case fits the wire.** Full-motion full-screen 1080p30, every tile changing, with
  **dumb independent per-tile JPEG**, is ~**240 Mbps = 24% of a gig LAN** — comfortable, with 3/4 of the
  wire still free (and that's *before* the buffer).

**The honest tradeoff this exposes (write it down — it IS the design):**
- A real video codec (H.264, inter-frame) does 1080p30 in ~**8 Mbps** — ~30× smaller than our ~240 Mbps.
  We are *choosing* to pay 30× more to be **dumb + universal + own-both-ends** (no per-codec logic, works
  on anything that reaches the glass, DRM included). On the open internet that trade would be insane; on a
  **free gig LAN it costs 24% vs 0.8%** — i.e. it's free. **The free LAN is precisely what makes the dumb
  choice the right one.** This is the whole "we own both ends, so we threw out the walls" argument, now a
  number.
- **JPEG barely beat PNG here (108 vs 131 KB/frame)** because the test scene is high-frequency *plasma
  noise* — the worst possible input for any compressor. **Real video content compresses far better per
  tile**, so ~240 Mbps is a *pessimistic ceiling*; real full-motion will land lower.

**Honest limits of this brick (don't oversell it):**
- Capture ran at ~7 fps (headless `page.screenshot()` is slow) — but bytes are normalized to 30 fps, which
  is the honest projection. The 7 fps is a *sandbox capture-speed* artifact, **not** the mirror's limit: a
  real producer uses a fast OS capture path (Windows DXGI Desktop Duplication), not browser screenshots.
  That's **brick 3b** (the hardware swap) — this brick proves the *pixels→contract→bytes* path and the
  cost; it does not yet prove 30 fps capture on a real VM.
- The ×9 1080p projection is an area approximation, good enough to size the wire.
- Per-tile encoding is independent (no inter-frame diff). That's deliberate (dumb/universal). If full-motion
  ever needed to be leaner, the **shelf** options are: JPEG (done), the YouTube remux (`../Video
  Forwarding.md`), or inter-frame — none needed as long as the LAN is free.

**Net:** static = free; full-motion = fits a gig LAN with room to spare; the buffer (brick-1/2) lets the
producer *average* 30 fps rather than hit it live. The magic-cabinet mirror is now measured from capture to
paint and it holds.

---

## Brick 4 — DONE (2026-12-16)  ·  the whole pipe, end to end, on real content

**File:** `brick4_capture_hub.py` (needs Pillow + Playwright). Same hub as brick 2, but the producer
**captures real rendered pixels** (brick 3's capture) instead of PIL-drawing, and serves them over SSE to
the **brick-2 viewer, reused verbatim** — `brick2_viewer.html`, not a line changed. Run
`python3 brick4_capture_hub.py [url-or-file]` (defaults to the brick-3 motion scene), open
`http://localhost:8809/` in two tabs. Proof: `brick4_proof.png`.

**Proven (headless harness, 2 real network viewers, all 6 checks PASS):**
- capture → tile → dirty-detect → PNG → **SSE → two browser viewers painting from behind the buffer**, on
  **real full-motion content** (144/144 tiles changing), ~300 ms behind, in sync, ~0.9 MB/s/viewer PNG.
- The viewer needed **zero changes** from brick 2 — the clearest possible proof that the wire-format
  contract frozen in brick 1 holds all the way from a fake in-page producer to a real screen-capture
  producer. (The proof screenshot's panel even still says "Brick 2" because it *is* the brick-2 viewer.)

**This closes the software pipe (bricks 1–4):** fake producer → real transport + measurement → real
capture + honest cost → real capture through the real transport to the real viewer. Capture → tile →
socket → buffered paint → N viewers is proven on arbitrary screen content, with measured bytes that fit a
gig LAN with room to spare.

**What is NOT yet proven (needs Jim's hardware — the honest edge of what the sandbox can do):**
- **Brick 3b — fast real OS capture.** All capture here is `page.screenshot()` (~5–7 fps, a sandbox
  artifact, NOT the mirror's limit). A real producer on a Windows VM uses **DXGI Desktop Duplication** (the
  OS desktop-capture API) to pull frames at 30–60 fps cheaply. That one function swap is the only unproven
  performance piece; everything downstream of it is proven.
- **Brick 5 — the real deployment.** Producer on a disposable Win11 VM, viewer = the owned **WebView2**
  window (the P25 appliance `P25Display` pattern — same Chromium core that ran these viewers), riding the
  **Shield 11 airgap** (leg C, only tiles/pixels cross). Then measure full-motion over the real LAN with the
  buffer absorbing the capture/encode jitter.

Both remaining bricks are hardware-tied, not design-risk: the contract and the whole pipe above are proven.

---

## Addendum to brick 3 (2026-12-16) — direct 1080p measurement + a tool fix

Made `brick3_capture_measure.py` resolution-parametric (`python3 brick3_capture_measure.py 1920x1080`) and
measured full 1080p directly instead of trusting the ×9 area projection.

- **The ×9 projection was validated:** 360p full-motion JPEG = 26.4 Mbps → projected ×9 = **238 Mbps**;
  **direct 1080p measurement = 237.3 Mbps** (within 0.3%). The headline number holds under real capture at
  real resolution, not just projection.
- **Measured 1080p full-motion worst case:** PNG **290 Mbps (29% of a gig LAN)**, JPEG **237 Mbps (24%)**.
  Static 1080p = **0 Mbps**. Confirms: normal screens free, worst-case full-motion fits with room to spare.
- **Honest self-correction (a real finding):** my first 1080p run printed an absurd **2618 Mbps / 262%** —
  a *reporting bug*, not a real cost: the `line()` helper hardcoded a ×9 "1080p projection" that double-counted
  when the input was *already* 1080p. Fixed `line()` to report Mbps at the actual capture resolution, and to
  show the ×9 projection *only* on the 360p run. Lesson logged: a projection baked into a measurement tool
  lies the moment the tool runs at the projected size.
- Caveats unchanged: the scene is high-entropy plasma (worst case for compression, so 237 Mbps is a ceiling —
  real video compresses better per tile); headless capture fps collapses at 1080p (0.7 fps — a
  `page.screenshot()` artifact, not the mirror's limit; real OS capture via DXGI is cheap). Bytes are
  normalized to 30 fps throughout.

---

## Brick 3 sweep (2026-12-16) — the JPEG-quality knob is a WEAK lever (useful finding)

`brick3b_jpeg_sweep.py` swept JPEG quality on full-motion 1080p:

| quality | KB/frame | Mbps @30fps | % gig |
|---|---|---|---|
| q25 | 899 | 221 | 22% |
| q40 | 916 | 225 | 23% |
| q55 | 932 | 229 | 23% |
| q70 | 966 | 237 | 24% |
| q85 | 1036 | 255 | 26% |

**Finding (counter-intuitive, worth keeping):** dropping JPEG quality from 85 → 25 barely helped
(255 → 221 Mbps, ~13%). **Per-tile JPEG is header-dominated** — each 40×40 tile is a full JPEG with fixed
overhead, so quality can't shrink it much, and small tiles waste bytes on headers. So **quality is NOT the
lever for full-motion.** If full-motion ever needs to be leaner than ~0.24 of a gig LAN (it doesn't, on a
LAN), the real levers are: **larger changed-region encodes** (coalesce dirty tiles into one bigger JPEG =
far fewer headers; DDA's dirty-rects give these for free), bigger tiles, or the **remux shelf**
(`../Video Forwarding.md`). Noted so nobody reaches for the quality slider expecting it to save them.

---

## Brick 3 coalesce (2026-12-16) — the REAL full-motion lever, measured

`brick3c_coalesce.py` — full-motion 1080p, JPEG q70, per-tile vs coalesced:

| approach | KB/frame | Mbps @30fps | % gig |
|---|---|---|---|
| per-tile JPEG (N little headers) | 966 | 237 | 24% |
| **coalesced region = one JPEG** | **142** | **35** | **3.5%** |

**Coalescing the dirty region into ONE JPEG is 6.8× smaller than per-tile** on full motion. The per-tile
approach wastes most of its bytes on 1,296 JPEG headers; one JPEG over the moving region's bounding box pays
one header and lets the DCT work across the whole image.

**This is the design, now measured — the hybrid / mixed-mode rule:**
- **Static screen →** per-tile dirty updates (send only what moved; cheap; 0 when nothing moves).
- **Moving region →** coalesce its dirty tiles into one region JPEG (for full motion that's the whole frame
  = MJPEG; for a video-in-a-window that's just that window).
- This is exactly what mature remote display does (RDP mixed-mode: a video region → one video codec, text →
  a text codec), and **DDA's dirty-rect/move-rect metadata hands you the regions for free** (brick 3b).

**Revised honest headline:** full-motion 1080p30 is **~35 Mbps coalesced (3.5% of a gig LAN)** — only ~4×
a real inter-frame codec (~8 Mbps), while staying **dumb + universal + own-both-ends**. The naive per-tile
~240 Mbps is the un-optimized ceiling (still fits the LAN at 24%). Either way the free LAN wins; coalescing
just makes the dumb path nearly as lean as a real codec without giving up universality.

---

## Brick 3 realistic case (2026-12-16) — the number that actually matters: ~5 Mbps

The plasma tests were full-screen worst case (every pixel moving). The **real** use case is a video/feed
playing **in a window** on an otherwise-static screen. Measured (`brick3c_coalesce.py 1920x1080
brick3_scene_window.html`): a 640×360 video window on a static 1080p page.

| | tiles changed | per-tile | **coalesced (1 JPEG over the window)** |
|---|---|---|---|
| video-in-a-window on a static 1080p screen | 170 / 1296 (13%) | 31 Mbps | **~5 Mbps = 0.5% of a gig LAN** |

**This is the honest operating number.** A crew watching a feed/camera/clip in a window costs **~5 Mbps**
— half a percent of the wire — because the static page sends nothing and only the window's region ships.
The full triad:

- **Static screen (reading, a form, a map at rest): 0 Mbps.** Free.
- **A video in a window (the real case): ~5 Mbps (0.5% of a gig LAN).**
- **Full-screen full-motion (worst case imaginable): ~35 Mbps coalesced / ~237 naive (3.5–24%).**

Everything a crew actually does is a rounding error on a gig LAN. The magic cabinet is cheap not just in
theory but across the whole realistic range — measured, capture to paint.

---

## Brick 4b — DONE (2026-12-16)  ·  the production-shaped hybrid pipe, proven live

**Files:** `brick4b_hybrid_hub.py` + `brick4b_viewer.html`. Builds the measured coalescing (brick 3c) into
the live pipe and generalizes the wire format: **contract v2 = dirty RECTANGLES, not fixed tiles.** The
producer hash-detects dirty tiles, **coalesces them with connected-components** into dirty regions, encodes
**one JPEG per region**, and sends `{x,y,w,h,jpeg}`; the viewer `drawImage`s each region at its (x,y) from
behind the buffer. Run `python3 brick4b_hybrid_hub.py [url]`, open `http://localhost:8810/`. Proof:
`brick4b_proof.png`.

**Proven (headless harness, 2 viewers, all 6 checks PASS) on the video-in-a-window scene:**
- **Coalescing works live: 1 region per frame** — the connected-components correctly found the single
  moving video window as one region (not 170 tiles). Static page = sent once as a keyframe, then nothing.
- **~2 Mbps/viewer live** (9 fps capture; the real-world operating point), two viewers in sync behind the
  buffer, full screen reconstructed (static text + the live window).
- **Wire format v2 generalizes brick 1 cleanly:** `{col,row}` tiles → `{x,y,w,h}` regions; the viewer's
  `drawImage(img, x, y)` handles any rect. This is the shape **DDA hands you natively**, so the coalescer +
  rect-viewer **carry straight to the real OS-capture producer (brick 3b)** — only the hash dirty-detector
  gets replaced by DDA's dirty-rects.

**This is the production-shaped reference for brick 5** — not the naive per-tile demo. Static content free,
a moving window streamed as one region, fan-out to N viewers, deep buffer, all on the frozen-but-generalized
contract.

---

## Brick 5 — DONE (2026-12-16)  ·  real VM capture, proven live on hardware

**File:** `brick5_vm_hub.py` (brick 4b's pipe, capture swapped to real **dxcam/DXGI Desktop Duplication**).
Proven live on Jim's VirtualBox guest `TasterVM2` (Win11), desktop 1280×720:
- **The one hardware unknown resolved YES** — DDA binds the *virtual* VirtualBox display: `dxcam.create()` +
  `grab()` → a real non-black frame `((720,1280,3), brightness 39)`. (First traceback was only a missing
  `cv2` at color-convert; capture had already succeeded. `pip install opencv-python` fixed it; cv2 does the
  JPEG encode, no Pillow.)
- **Loopback** (3 Edge viewers on the VM), **cross-machine** (HP host `192.168.2.43` → `192.168.2.104:8810`,
  no firewall rule needed), and **full-motion YouTube** VM→host, smooth + synced. Then proven to a **Win10
  box behind Router 2** (the real Shield 11 airgap leg) and the Win11 host. Jim: "kicked windows rdp's ass."

**The honest edge showed up exactly as predicted:** big rapid full-screen changes out-run the producer and
the viewer gaps, then catches up when motion slows — transient bursts, buffer draining and refilling. Cranking
the buffer UP made it worse (deeper buffer = longer queue = more in-flight decodes + more backlog). "Sticks
hard, won't release without a refresh."

---

## Brick 5 freeze — ROOT CAUSE from a Wireshark capture (2026-12-16)

Jim captured a stuck session (`cabinetshark.pcapng`, HP host ↔ VM `:8810`). Parsed it with a hand-rolled
pcapng/TCP reader (no tshark/scapy in the sandbox). **The capture rules out the whole network/TCP story:**
- **One healthy connection the entire time** (client port 51143, alive 9.3 s → end of capture, **no FIN, no
  RST**). The lone `RST` at 18.57 s was on a *different, already-dead* connection (51141, client-closed at
  9.3 s) — a red herring.
- **The viewer's advertised TCP receive window never shrank** — steady ~130 KB (win-scale 8), never near
  zero. So TCP back-pressure is NOT the mechanism; the browser's network stack kept reading fine.
- **Signature of the stall:** server→client data arrives in bursts with multi-second gaps, then a **1.9 MB
  catch-up flush on the same live connection**. That is an **unbounded application-level backlog**: under
  heavy motion the producer out-produces the viewer's decode/paint; the slack is absorbed in the client
  socket buffer **and the producer's unbounded `cl.q` deque**; latency grows without bound; nothing ever
  **sheds** it. Only a manual refresh (new connection + fresh keyframe) discards the backlog and recovers.

**Conclusion:** the fix is app-level flow control / drop-to-live on both ends, NOT anything network-level.
(Browser Hardware Acceleration is a viewer-paint lever worth having ON, but it is not the root and won't cure
the hard-stick by itself.)

---

## Brick 6 — the SELF-HEALING rev (2026-12-16)  ·  built, lint-clean, awaiting bench

**Files:** `brick6_vm_hub.py` + `brick6_viewer.html`. Same capture+coalesce pipe; adds the flow control the
pcap demanded. Drop-in replacement on `:8810`.

**Producer (`brick6_vm_hub.py`):**
- **Bounded per-client queue (`CAP_FRAMES=3`).** A client whose send queue backs up is **resynced to the
  current whole frame with one keyframe** (drop-to-live) instead of accumulating deltas — so a slow viewer
  gets whole-frame refreshes at its own pace (graceful MJPEG-like degradation), never a growing backlog.
  Legal because every delta is a self-contained absolute region image, so dropping deltas + repainting via
  keyframe leaves no stale pixels.
- **Keyframe encoded only on demand** (join or resync), not every frame → removes a full-frame JPEG encode
  per iteration under motion (real producer-CPU win; brick 5 encoded `last_full` every frame).
- **Guarded capture loop** — one bad grab/encode can't kill the producer thread.

**Viewer (`brick6_viewer.html`):**
- **Drop-to-live:** if the play queue grows past `MAXQ=10` the viewer is behind → it ignores the buffer and
  catches up to the newest frame instead of replaying history (`HARDQ=60` hard memory cap).
- **Never freezes on a bad/slow image:** `img.onerror` marks a region done; a head frame whose images haven't
  decoded within `DECODE_WAIT_MS=250` is drawn with what's ready and dropped — no infinite head-of-line block
  (that unbounded `.every(complete && naturalWidth)` wait was the hard-stick in brick 4b/5's viewer).
- **Watchdog:** no bytes for `STALL_MS=3000` → the stream is silently dead → `es.close()` + reopen (the manual
  refresh, automated).
- On-screen readout now shows queue depth, ms-since-last-draw, catch-up skips, and stream reopens, so the
  self-healing is visible.

Lint: `python3 -m py_compile brick6_vm_hub.py` OK; viewer `<script>` `node --check` OK. **Bench test pending**
(Jim's VM). Expected: heavy motion still can't be shown at full fidelity on a GPU-less VM (that's the honest
throughput edge), but it should now **degrade to a lower-fps live picture and self-recover** instead of
freezing until a refresh.

**✅ PROVEN LIVE 2026-12-16** — deployed to the VM (Win10 behind Router 2 + the host): Jim: "working incredibly well, not a single stuck, almost seamless." The brick-5 hard-stick is gone; under heavy motion it drops to a lower-fps live picture (catch-up skips) instead of freezing. (Deploy gotcha that bit once: only `brick6_vm_hub.py` got curled the first time — the hub 404s `GET /` with "put brick6_viewer.html next to this script" until the viewer file is pulled into the same folder. Confirmed from the `error404.pcapng` capture.)

---

## Audio — PROVEN (2026-12-16)  ·  the cabinet now carries picture + sound

**File:** `cabinet_audio.py` (+ a 🔊 Listen button added to `brick6_viewer.html`). An **isolated** service:
own process, own port **:8811**, zero shared state with the video pipe (same wall as the family's Lookout
audio). Captures the VM's system audio via **WASAPI loopback** (PyAudioWPatch) and streams raw PCM over a
hand-rolled stdlib WebSocket to the viewer's Web Audio API (gapless, ~300 ms jitter buffer to roughly match
the video buffer). 48 kHz / 16-bit / stereo ≈ **1.5 Mbps** — a rounding error next to the video.

**Two bugs in the first cut, both caught from Wireshark, both now fixed:**
1. **Capture stalled after ~3 s.** The pcap (`audio.pcapng`) showed server→client audio flowing fine for ~3 s
   then stopping, while the **browser's TCP receive window stayed wide open the whole time** (~130 KB) — so
   the browser was NOT the bottleneck; the **server stopped producing**. Cause: a **blocking `stream.read()`
   on a WASAPI loopback stream stalls**. Fix: the **PyAudioWPatch callback API** (`stream_callback=`), which
   is exactly what both sourced examples use (the ChronoMonochrome gist + `pawp_record_wasapi_loopback.py`) —
   a blocking read on a loopback stream is the documented trap. The callback must return fast, so it only
   fans PCM into per-client queues; it never touches a socket.
2. **Synchronous `sendall` in the capture path.** A slow/stuck client could wedge the capture. Fix:
   **decoupled per-client sender threads** with a 2 s socket send-timeout and a bounded drop-oldest queue —
   a slow client drops audio (stale audio is useless) and is dropped on timeout; capture never blocks. This
   is the family's proven Lookout-audio design (lock-free fan-out + stuck-listener drop).

**Proven:** WS handshake + frame-header framing unit-tested against the RFC 6455 vector (accept hash + 7/16/64
-bit length, incl. the 8192 B binary audio frame). Live on the VM → viewer: `smoothaudio.pcapng` shows steady
~1.5 Mbps for the full 14.6 s, **no stall, no FIN/RST** (one tiny dip-and-bump the drop-oldest queue smoothed).
Jim: *"flawless… you have destroyed the rdp experience."* The ~2 s startup wobble = the jitter buffer priming.

**A/V sync** is rough-aligned (audio jitter buffer ~= the 300 ms video buffer); exact lip-sync is a tunable, not
built. Audio DRM caveat mirrors the video one (protected-audio paths can be blocked from loopback; rare in the
field use case).

## A/V sync — PROVEN (2026-12-16)  ·  first PC-to-PC video+audio feed, end to end
After audio first-light, Jim: *"the sync is still an issue… audio several seconds behind video."* Root: the
**video** drops-to-live (jumps to newest frame when behind) while the **audio** played everything continuously —
and a video burp froze the browser main-thread, so the queued audio WS messages then flushed all at once and
playback scheduled the whole pile into the future → the audio **playhead raced ahead and never shed the lead** →
it crept to seconds behind.

**Fix (`125c97b`, `brick6_viewer.html` only — hub + audio service unchanged):** give the audio its own
drop-to-live. `const LEAD_MAX=0.60`; track scheduled sources in `srcs=[]`; in the audio `onmessage`, on underrun
(`playhead < now+0.02`) OR over-buffer (`playhead - now > LEAD_MAX`), `stop()` the scheduled sources, clear `srcs`,
and reprime `playhead = now + AUDIO_BUF` (≈300 ms = the video buffer). Both planes then sit ~300 ms behind live and
track each other. node --check clean; JS extracted + checked before push.

**Live result:** audio locks to video and **settles clean, runs long with no stutter** (Jim: *"it gets on a roll
and seems to settle… going a long time now without a stutter"* → *"This is huge. First pc to pc video/audio feed"*).

**Known intermittent, parked (Jim: "work on intermittent bugs later").** pcap `696b6884-newlog.pcapng` (20 s):
AUDIO `:8811` connection perfect — 0 SYN/FIN/RST — but the audio **server stops sending** up to **4.8 s**, only in
the first ~10 s, timed with VIDEO `:8810` **reconnecting 3×** (RSTs). Read: during heavy catch-up the single JS
main thread pins on synchronous video-JPEG decode and stops reading the audio socket → drop-not-block audio server
drops that window = a gap. Two real-time streams contend for one thread; video wins while bursts are heavy; then
both reach steady state and run clean. **The one real lever if the startup stutter ever matters: async video decode
(`createImageBitmap`) to free the main thread during catch-up** — deliberately not done; the transient self-clears.

## Brick 1 RIG — known-input measurement (2026-12-16)  ·  pinning the stutter
**Why.** After sync was proven, a stutter remained that comes in **batches** and **recurs mid-stream on
heavy-motion scenes** (Jim corrected an earlier "startup-only" read). Two pcaps (`696b6884-newlog.pcapng`,
`89f9ced0-stutter.pcapng`) showed audio+video gapping at the **identical instants**, timed with video
reconnects → the single JS main thread pins on **synchronous video-JPEG decode** during a motion burst and
starves the audio socket; both planes stall together. Not audio-specific, not the network.

**The method (Jim's — known plaintext / TPKX test tiles).** Control the input so every gap is measurable.
Research first (per the gate): no good ready-made clip — Jellyfish bitrate files are `.mkv` with **no markers**
(repo.jellyfin.org/archive/jellyfish), a flash+beep A/V-sync clip is a **paid** generator (drastic.tv). So we
MINT our own with ffmpeg (6.1.1 here has drawtext + testsrc + sine).

**The rig (`Magic Cabinet/`, commit `df2d9b4`):**
- `cabinet_test_clip.mp4` — 60 s / 1280×720 / 30 fps / H.264+AAC, 2.3 MB. Burned-in **FRAME counter + timecode**
  (see a dropped frame); a white **FLASH + a 1 kHz BEEP on the SAME frame, once per second** (the direct
  A/V-drift marker: at the viewer, beep-heard − flash-seen = drift ms); a **motion band that RAMPS 0→70%** over
  the minute (one playthrough sweeps the producer load → shows the break threshold). Frames rendered in Python
  (PIL+numpy) piped raw to ffmpeg; beep track built in numpy. Visually verified (flash only on second boundary).
- `brick1rig_make_clip.py` — regenerates the clip (reproducible, same bytes).
- `brick1rig_hub.py` — the **proven brick-6 pipe VERBATIM** (sealed), only swapped to serve the measurement
  viewer. Port 8810. Keeps the product pristine.
- `brick1rig_viewer.html` — brick-6 decode + audio **UNCHANGED** (so numbers reflect the real product), plus
  instrumentation layered on: per-drawn-frame **drops** (jumps in hub frame id) + **worst draw-gap**; audio
  **beeps-missed** + **worst silence gap**; the **flash→beep drift (ms)** via center-box luma detect (video) +
  PCM peak-onset detect (audio) mapped onto one clock (`audibleStartPerf = pnow + (startAc − now)*1000`); and a
  **Download CSV** of per-frame rows. `+ drift = audio behind video`.

**Run (cross-machine = the real path).** Stop the brick6 hub (frees :8810) → on the VM curl the hub+viewer by
SHA → `python brick1rig_hub.py` → play the clip **FULL-SCREEN on the VM** (dxcam captures only the clean input)
→ open the viewer on the **HP** `http://192.168.2.104:8810/`, 🔊 Listen, run 60 s, Download CSV. (Viewer on the
HP, not the VM, or the captured screen includes the viewer = feedback.)

**What's testable here vs on the box.** JS node-checked; hub parses; clip visually verified. The browser/dxcam
run itself needs Windows → Jim's run is the proof (same as all viewer work); the pipe is sealed brick-6.

**NEXT.** Jim's CSV → find the MOTION% on the ramp where frames-missed / worst-gap / drift spike = the break
threshold. **Likely fix (viewer-only, measure first — don't ship blind):** async decode via `createImageBitmap`
(off the main thread) so the thread stays free to service the audio socket + frame queue during a burst; maybe
also a **binary** frame payload to kill the per-rect `JSON.parse`/base64 main-thread cost.

---

## 2026-12-17 — THE STUTTER IS THE CAPTURE, NOT OUR CODE: DDA doesn't see hardware-accelerated video

The brick-1 known-input campaign + an instrumented producer landed the cause and killed three guesses in a
row. **The async-decode "likely fix" noted at the end of the brick-1 entry above is OVERTURNED — do not build
it.** The chain:

- **Guess #1 (viewer async-decode) — KILLED.** The brick-1 cross-machine CSV showed the whole chain ~12 fps
  with the PRODUCER's own frame counter stalling 1–3 s at a time → producer, not viewer, not LAN.
- **Guess #2 (the per-tile Python hash) — KILLED by benchmark.** The 576-tile hash loop is ~1 ms/frame; a
  numpy-vectorized version is *slower* (5.5 ms). No CPU win there. (Retires the old "brick 3b = native
  dirty-rects for a producer-CPU win" premise too.)
- **Guess #3 (producer CPU starvation) — KILLED by a loopback run.** Built `brick3b_measure_hub.py` — the
  brick-6 pipe + per-stage timing (grab/hash/coal/enc) + a gap-based `unacct` that separates a dxcam
  grab-block from a CPU preemption (self-test proves the attribution; `--selftest` runs in the sandbox,
  ALL PASS). Jim ran it **loopback on the VM, no viewer, no network**. Producer is FAST: **22 fps, grab median
  9.5 ms, hash 1.5 ms, enc 0.6 ms, zero frame-period stalls** (period never >134 ms). Producer/hash/enc/
  viewer/network all cleared.
- **✅ THE REAL CAUSE.** That same loopback log had **14 events where `dxcam.grab()` returned `None` for up to
  4.16 s** — the capture got no new frame while the clip played. **Documented DDA limitation: a
  hardware-accelerated video is on a GPU overlay surface that is never written into the desktop surface DDA
  reads → grab→None (or black).** Sources: screensnap.pro, OBS forums, pixelmetrics/virtualdub; the universal
  fix is turning the *player's* hardware acceleration OFF.

**FIX (VM-side, cheap, pending A/B):** render content on the VM with hardware acceleration OFF — Edge/Chrome →
*Use graphics acceleration* OFF + restart; VLC → HW decoding Disable. Dovetails with the existing Shield 11
note that the VM guests already run browser graphics-accel off (the "ugly web text over RDP" fix) — the SAME
setting, now also required for the mirror to capture video at all. Trade-off: the VM then decodes video on the
CPU (heavier on the VM, trivial for web pages).

**A/B (next bench step):** re-run the loopback with the clip player's HW accel OFF → the 14 no-new-frame spikes
(max 4,161 ms) should drop to ~0. Then re-run cross-machine with accel off → confirm smooth end to end. Only
then is it closed; until then it's "None-runs measured (proven) + documented cause + A/B pending."

**Then:** bake "VM content renders with HW accel off" into the deployment recipe + Shield 11 docs (a VM
setting, not code); optionally add an explicit None-run/source-gap column to `brick3b`; then the owned WebView2
viewer (foreground, `--disable-background-timer-throttling`), then **brick 7** (input back-channel).

**Committed:** brick-1 rig (`df2d9b4`), `brick3b_measure_hub.py` + `.gitignore` (`c1f6f60`). Theory-of-Operation
HTML + CLAUDE.md + FLIGHT PLAN updated with all of the above.

**The method that keeps working:** known clip → loopback-first → producer self-measures → read the pcap. It
killed three confident wrong fixes before any code shipped to the VM.

---

## 2026-12-17 (later) — THE A/B PASSED: HW accel OFF fixes the stutter

Jim re-ran `brick3b_measure_hub.py` loopback on the VM, **Edge with hardware acceleration OFF** (the accel-ON
run used a media player). CSV `95eccc20-producer_log.csv`, 1,362 frames over ~67.6 s.

**Result — decisive.** During the full 60 s of playback (frames ~65–1324, ms ~4,700–64,500): **max `unacct`
= 28.5 ms**, and almost every frame is 0–3 ms. The only `unacct` values >100 ms are 4 at clip-load startup
(ms 617–4,717) and 2 after the clip ends (ms 65,279 = 650 ms, ms 67,666 = 474 ms — the desktop gone static,
i.e. the *harmless* "nothing changed" None). **No multi-hundred-ms no-new-frame runs during playback.**

Compare the accel-ON run: 14 `unacct` spikes >300 ms scattered through playback, max 4,161 ms. So the fix
drops the in-playback blackouts from 14 (max 4.16 s) to **zero**.

Cadence unchanged (interval ~45 ms ≈ 22 fps, regions 2–3 on the coalesced video window, grab/enc healthy) —
confirming the producer speed was never the issue; HW-accel-off simply lets DDA SEE the frames.

**Status: cause confirmed, fix settled.** VM content must render with hardware acceleration OFF. Next: the
full cross-machine re-run (viewer on the HP) with accel off, to confirm the whole pipe under the fix; then
bake the VM setting into the deployment recipe + Shield 11 docs. Theory-of-Operation §10 + CLAUDE.md +
FLIGHT PLAN updated to CONFIRMED.

---

## 2026-12-17 (later still) — ⚠ ACCEL-OFF REVEALED A RECONNECT STORM: echo + chop under real load. The earlier "A/B PASSED / fix settled" was an OVERCLAIM.

**Correction to the entry above.** The loopback A/B confirmed only ONE narrow thing: with HW accel off, `dxcam.grab()` SEES the video frames (no more None-blackout). It measured the producer ALONE — no viewer, no network, no audio. It did NOT prove the end-to-end pipe is good. The cross-machine run with accel off is actually WORSE: **chopping video+audio + a NEW echo.** Why: accel-off put the pipe under genuine full-motion load for the FIRST time (accel-on, the blackout meant almost nothing shipped), and that exposed a reconnect storm that was always there, masked.

**The pcap (`95ee4483-aftertweak.pcapng`, 34.7 s cross-machine, parsed in pure Python) — the hard evidence:**
- **ECHO = two live audio sockets.** Two WebSockets to :8811 open at once and BOTH actively stream PCM for **19 of ~34 s**: cport 51754 (0→34 s, never closed) AND cport 51757 (opens 9.48 s, never closed). Per-second byte buckets show both pulling ~180 KB/s simultaneously from sec 10 to sec 25. Two PCM streams into Web Audio, offset by the ~9 s reconnect = echo. Neither socket ever gets FIN/RST — the viewer's audio auto-reconnect opened a SECOND socket without closing the first.
- **CHOP = duplicate video streams + synchronized stalls.** EventSource to :8810 reopens without tearing down the old one: 51755 (0→10.8 s, ended by a client **RST**) overlaps 51756 (opens 4.56 s, runs to end); later 51758 (28.25 s) and 51759 (31.87 s) pile on. Meanwhile BOTH ports stop sending at the SAME instants (~3.6, 6.0, 10.8, 24.8, 27.2, 29.6, 34.4 s) with gap sizes that **double: 0.6 → 1.2 → 2.4 → 4.8 s** — a backoff/compounding-retry signature. One browser main thread pins on synchronous JPEG decode under real load → stops reading both sockets → drop-not-block servers drop → stall-watchdog reopens (without closing the old) → load compounds → both planes chop.

**So we have TWO failure modes, one VM setting apart, and NEITHER is clean:**
- accel ON → DDA capture blackout (grab→None for seconds) → freeze.
- accel OFF → DDA sees frames → pipe under real load → reconnect storm (dup sockets) → **echo + chop**.
The reconnect storm is a REAL viewer bug (brick6 self-heal auto-reopen + audio auto-reconnect don't close the old connection, and likely race the browser's own EventSource auto-reconnect). Reverting the setting only HIDES it behind the blackout bug.

**Jim's steer (08:11): "we were very close on the version previous to this, you may want to revert." Status of a revert:** the brick6 CODE is UNCHANGED this session — last code commit is `125c97b` (12-16 A/V sync); this session only added measurement tools (brick1rig `df2d9b4`, brick3b `c1f6f60`) + docs. So there is **nothing to git-revert in the code** — "the previous state" is behavioral (accel ON, where audio was 'flawless' and video 'smooth' on 12-16 because the content then evidently wasn't hitting the HW-overlay/blackout, so the pipe wasn't under this load and the reconnect storm didn't fire). The durable fix is the reconnect/echo bug, not the setting. HEAD at this writing = `0e1986c`.

**IN FLIGHT:** two subagents diagnosing against the repo code — one on the audio echo (dup socket in `cabinet_audio.py` + `brick6_viewer.html` Listen/reconnect), one on the video chop + doubling backoff (`brick6_vm_hub.py` + `brick6_viewer.html` EventSource/stall-watchdog). Fold their root-cause lines + proposed diffs here when they report. **The fix target, regardless:** guarantee exactly ONE live socket per plane (always `.close()` the old before reopening; suppress EventSource's built-in auto-reconnect so it doesn't race the manual watchdog; flush scheduled audio on reconnect); recover-in-place not reconnect-storm; and reduce main-thread contention (async JPEG decode via `createImageBitmap`) so the socket keeps being read under load.

### Agent diagnosis (2026-12-17) — both root causes pinned, diffs in hand

**AUDIO ECHO — viewer `brick6_viewer.html` `aOpen()` (~L112–137).** Two defects combine: (1) no guard — a 2nd `aOpen()` reassigns the global `aws` to a new socket WITHOUT closing the old; (2) handlers close over the **mutable global `aws`**, so when socket A later errs, its `onerror` runs `aws.close()` which closes whatever `aws` IS NOW (socket B), never A → A stays open + subscribed forever (= pcap's 51754 never closed). Two live sockets → two `onmessage` closures, each with its own `playhead`/`srcs`, both scheduling into the one shared `AudioContext`, ~9 s offset = echo. The drop-to-live flush only touches its OWN closure's `srcs`, so neither stream can flush the other — echo guaranteed until one dies.
*Fix (viewer only, no server change):* top guard `if(aws && (aws.readyState===OPEN||CONNECTING)) return;`; capture a local `let ws=new WebSocket(...)`, set `aws=ws`; bind handlers to `ws`; `onopen`/`onclose` act only `if(aws===ws)`; `onmessage` self-evicts `if(aws!==ws){ws.close();return;}`. Guarantees exactly one live audio socket; the orphan stops feeding `actx` and the server drops it on the next failed send.

**VIDEO CHOP + DOUBLING — viewer `brick6_viewer.html` EventSource/watchdog.** (1) `error` handler (L56) only sets text; a native `EventSource` **auto-reconnects by itself unless you `.close()` it**, so after the first hiccup the browser's built-in reconnect races the stall-watchdog's `connect()` — two reopen mechanisms minting `/stream` sockets, old ones never torn down (51755 RST at 10.84 s = a deferred `close()` finally firing after the thread un-pins). (2) `bump()`/`lastByte` update ONLY inside the data handler, so a pinned main thread (bytes arriving, `onmessage` can't run) makes a healthy link look stale → watchdog false-trips. (3) The **0.6→1.2→2.4→4.8 s doubling is EMERGENT, not coded**: each surviving duplicate stream → server fans identical frames to N conns → main thread decodes ~N× JPEGs/sec → pinned period ~doubles → gap doubles → more stale → more reopens. Both planes stall at identical instants because the synchronous JPEG decode on the shared main thread also blocks the audio `onmessage`.
*Fix (viewer only; producer `brick6_vm_hub.py` already cleared):* **A** — in `error`, `es.close(); es=null; esState='idle'` to KILL the native auto-reconnect; **B** — make the watchdog the sole reopener, guarded `if(esState!=='connecting' && (esState==='idle' || now-lastByte>STALL_MS))`; **C (heavier, the real contention cure)** — decode rects off-thread with `createImageBitmap` (fetch data-URI→blob→bitmap) so the socket keeps draining and `lastByte` stays fresh; matching `drawFrame` readiness check `if(r.img)` (an `ImageBitmap` is present-or-not, not `.complete/.naturalWidth`). `drawImage` takes an `ImageBitmap` unchanged — buffered-play design untouched.

**CONVERGENCE / THE SYNC CURE (Jim's struggle):** both cures reduce to **exactly one live socket per plane + stop pinning the main thread.** The A/V drift is a SYMPTOM of the storm — dup audio echo + video reconnects resetting the clock while audio plays on. Kill the storm and keep the thread reading, and the 12-16 `LEAD_MAX` A/V-sync logic can actually hold; then re-verify sync, don't re-architect it first. **Do A+B (surgical, kills the storm) → re-run the cross-machine pcap (expect ONE audio socket, ONE video stream, no synchronized stalls) → then judge sync, then C if the thread still pins.** All viewer-only; nothing touches the producer. NOT YET IMPLEMENTED — diffs captured here; next session applies them to `brick6_viewer.html`, bumps nothing on the producer.

### Prior-art research (2026-12-17, Jim's ask) + the launcher package

**A/V SYNC — this is a NAMED, SOLVED class of bug; we're solving it the hard way.** Jim's exact words ("both fine on their own but drift apart") are the textbook description. Sources read in full: forasoft's RTP/RTCP/NTP explainer, bloggeek "Lip synchronization and WebRTC", pjsip `pjmedia_av_sync`, plus WebRTC/MPEG patents. **The universal fix is ONE shared clock + per-item presentation timestamps, both planes presented on ONE timeline — not each plane chasing its own "live."**
- The general mechanism (forasoft, verbatim principle): (1) each stream stamps its items (audio blocks, video frames) in its OWN clock ticks — not comparable across streams; (2) a PERIODIC ANCHOR pairs "this media-clock reading = this shared wall-clock time"; (3) the receiver converts every item to wall time = anchor_wall + (tick − anchor_tick)/rate → both streams now share ONE timeline; (4) aligned playback: play items whose wall times match; if audio leads video, hold audio back. WebRTC does exactly this via RTCP Sender Reports (RTP-timestamp↔NTP-wall-clock pairs, CNAME groups a source's audio+video); MPEG via PTS against a PCR/system clock. pjsip's synchronizer is explicitly timeline-agnostic (works for non-RTP too) — it just needs per-frame PTS + periodic reference points.
- **Why OUR case is EASIER than WebRTC's:** both planes originate on the SAME VM from the SAME system clock, so there is NO two-unrelated-clocks problem and NO need for RTCP-SR reconciliation. We can stamp BOTH the video frames AND the audio chunks with the SAME producer wall-clock at capture time, ship that stamp, and present both against that one timeline. The video path ALREADY carries a producer stamp (`frameEnd t`); the audio path does NOT — it plays FIFO with its own independent drop-to-live. **That missing audio media-timestamp is the sync gap.** The 12-16 LEAD_MAX "fix" only parked both ~300 ms behind each stream's own arrival-"live" — which drifts, exactly as the literature predicts. The right fix: give audio the producer timestamp too and present audio against the SAME timeline as video (one presentation clock), instead of two independent drop-to-lives.
- **EventSource duplicate-connection is a DOCUMENTED failure mode**, validating agent B: WHATWG SSE spec — a client is told to stop reconnecting only by calling `es.close()` (or server 204); and `eventsource/issues/89` ("Duplicate connection seen when the server goes down and comes up again … each message received twice due to the duplicate connection") is our video dup-stream bug by name. So "always `.close()` before reopen + suppress the native auto-reconnect" is the spec-level correct fix, not a hack.

**LAUNCHER PACKAGE (Jim's ask, delivered + versioned here as `Magic Cabinet/Magic Cabinet Launcher/`):** `Start Magic Cabinet.bat` + the 3 runtime files (`brick6_vm_hub.py`, `cabinet_audio.py`, `brick6_viewer.html`). The .bat: `cd /d %~dp0`; checks the 3 files exist (goto, no paren-blocks); finds Python (`py -3`→`python`); makes `logs\`; launches EACH service in its own PowerShell `-NoExit` window with `Tee-Object` to a per-run timestamped log (`logs\video_hub_<ts>.log`, `logs\audio_<ts>.log`) = the built-in error logger (full stdout+stderr incl. tracebacks, visible on screen AND saved); prints the map URL + the HW-accel-off reminder; ends with `pause`. CRLF. NOTE: this packages the CURRENT (reconnect-storm) viewer — the launcher is orthogonal to that bug; when the viewer fix lands, drop the new `brick6_viewer.html` into this same folder.

### 2026-12-17 (later) — magic1 pcap (same storm), launcher bug fixed, and an honesty correction on "loopback 100%"

**`magic1.pcapng` (28.6 s, Jim: "magic for ~a minute then limps bad") = the SAME reconnect storm, now shown kicking in under SUSTAINED load.** 4 overlapping video EventSources (51898/51899/51900 stack and RST around 19–23 s; 51901 opens at 16.9 s and finally runs clean once the others die), the same 0.28→0.6→1.2→2.4→4.8 s doubling. The "flawless minute then limp" IS the storm: it takes ~a minute of load for the main-thread decode backlog to cross the threshold, then watchdog + native EventSource reconnect both fire and duplicate streams compound. Nothing new — more confirmation of the diagnosis already in hand. Fix unchanged (one socket per plane + async decode); not yet applied pending Jim's go.

**⚠ HONESTY CORRECTION — the 12-16 "loopback/cross-machine/full-motion 100% flawless" was REAL but BRIEF, never a proven STEADY STATE.** Jim asked directly "are you sure the loopback was 100%?" — and the honest answer is no. Those runs were short, un-instrumented, and Jim's "flawless/kicked rdp's ass" were point-in-time reactions. We never captured a sustained, measured loopback holding at 100% over time. Every instrumented run since shows it degrades under sustained load (the storm needs ~a minute to build). So: the happy path genuinely works and looks like magic; it has a load-DURATION bug that short tests never exposed. Do NOT cite the 12-16 runs as "proven 100%."

**LAUNCHER BUG (v1) → FIXED (v2).** v1 piped `py -3 script | Tee-Object` in a PowerShell window. Two failures, both reported by Jim: (1) **no log files** — Python BLOCK-BUFFERS stdout when piped (not a console), and a long-running server never flushes, so Tee got no objects and never wrote/created the file (the exact "buffered log hid everything" P25 landmine); (2) **closing the window didn't stop the service** — a native process inside a PowerShell pipe is orphaned when the console closes, so Ctrl-C was needed. **v2 fix:** run each service as a DIRECT child of `cmd /k` (no pipe), Python with **`-u` (unbuffered)**, stdout+stderr redirected straight to `logs\video_hub.log` / `logs\audio.log` via relative paths (the service window's cwd = the folder, so no spaces to quote). `-u` makes the log record live; the no-pipe direct-child means closing the window kills the service. Fixed names, overwrite per run. Shipped `Magic_Cabinet_Launcher_v2.zip` + repo copy updated. **LANDMINE: never pipe a long-running Python server through Tee for logging — it buffers to nothing AND orphans on close. Use `python -u ... > log 2>&1` as a direct cmd child.**

## 2026-12-17 (later still) — ✅ THE FIX IS APPLIED: `brick6_viewer.html` v3 (one socket per plane + off-thread decode) + installer edition shipped

The viewer diffs the two subagents pinned are now **in the file** (v3; producer `brick6_vm_hub.py` + `cabinet_audio.py` untouched). All three applied and the extracted JS passes `node --check`:
- **(A) exactly ONE audio socket.** `aOpen()` now returns early if `aws` is OPEN or CONNECTING; it captures a **local** `ws` and every handler acts only `if(aws===ws)` (an orphaned socket self-evicts in `onmessage`/`onclose`). Kills the ECHO (the old code reassigned the global `aws` without closing the old socket, and handlers closed over the mutable global so the wrong one got closed).
- **(B) exactly ONE video EventSource.** New `esState` ('idle'|'connecting'|'open'); the `error` handler now `es.close()`s + nulls (the browser's NATIVE EventSource auto-reconnect is thereby killed), and the stall-watchdog is the **sole** reopener, guarded so it won't fire while `connecting`. `connect()` tears down any existing `es` before opening. Kills the CHOP + the emergent doubling backoff (no more duplicate `/stream` sockets).
- **(C) off-main-thread JPEG decode.** `onRect` now pushes a pending rect and decodes via `fetch(data:…)→blob→createImageBitmap` async; `drawFrame` draws the `ImageBitmap` and `.close()`s it. The socket keeps draining while decode happens off the main thread — stops the main-thread pin that STARTED each stall.
- **(D) still TODO if sync drifts after v3:** stamp audio chunks with the producer clock and present both planes on one shared timeline (the researched prior-art cure). Audio still plays FIFO with its own LEAD_MAX drop-to-live, so a residual drift is possible; A+B+C target the STORM (echo/chop), D targets the SYNC.

**Installer edition shipped.** `Magic_Cabinet_installer_edition.zip` → Jim's Downloads; repo copy `../Magic Cabinet/Magic Cabinet Launcher v3 (installer edition)/`. Contents: the v3 runtime (brick6_vm_hub.py, cabinet_audio.py, v3 brick6_viewer.html) + **`1 - Setup (first run, needs internet).bat`** + **`2 - Start Magic Cabinet.bat`** (the proven v2 launcher). Setup: detects Python (`py -3`/`python`), else winget `Python.Python.3.12` or opens python.org (**never a silent download-and-run — Defender PUA landmine**), two-pass (install Python → close+rerun), then `pip install dxcam opencv-python numpy PyAudioWPatch`, verifies imports PASS/FAIL via errorlevel+goto (**no paren `()` command-groups — the .bat abort landmine**), prints the HW-accel-OFF reminder, ends with `pause`.

**NOT yet proven on the box** — Jim tests v3 cross-machine (accel OFF) when back; the acceptance test is the cross-machine pcap showing ONE audio socket + ONE video stream + no synchronized stalls.

## 2026-12-17 (later) - ★ KNOWN-INPUT TRANSPORT A/B (sandbox) settles the Win10 jam: push transports compound, request/ack is bounded

Jim's "sender sends a known package, receiver records what came out" idea, run entirely in the sandbox (no Windows/dxcam/browser) with a simulated 30fps producer feeding a KNOWN tagged frame sequence (seq + monotonic produce-time in each frame's first 16 bytes, padded to ~60KB like a 720p JPEG). Harness kept in `Magic Cabinet/transport_ab/` (cab_sender.py = both transports off one producer; cab_receiver.py = push-stream client with a `--slow-ms` knob = the weak Win10; frame_receiver.py = request/ack client). Sender+receiver share the host monotonic clock so (recv-produced) is a REAL latency.

**Result (slow client = 60ms/frame processing, ~16fps capacity vs 30fps produced):**
| transport | latency start -> end | verdict |
|---|---|---|
| naive MJPEG multipart (ship-latest each tick) | 231 -> **4093 ms** | compounds (stall) |
| MJPEG + small SO_SNDBUF "drop" | 238 -> **4094 ms** | compounds - backlog just moves to the client RECV buffer |
| SSE (brick6-style, CAP drop-to-live) | - | **hard hang** (server thread wedges in wfile.write; drop-to-live never runs) |
| **/frame request-ack (one-in-flight)** | 18 -> **18 ms** | **BOUNDED** |

Under a 2x-harsher client (120ms/frame, 8fps cap) request/ack STILL held 17ms, just delivered fewer frames (8fps). 

**Root cause (not guessed - measured):** TCP is in-order and buffered on BOTH ends; once a consumer can't keep up, every PUSH transport accumulates a backlog read oldest-first, so no buffer/format/SO_SNDBUF tweak fixes it. The small-send-buffer "drop" failed because the backlog just relocates to the client's large recv buffer. The ONLY fix is app-level flow control = one frame in flight: client asks, server returns the NEWEST, client doesn't ask again until it has shown that one. Latency is then bounded to ~one frame regardless of client speed; fps degrades gracefully.

**This is the documented idiom** (sourced, not invented): Vercel agent-browser's ack-pacing (`{"type":"ack","seq":N}`, "latest-first, skip frames produced while an earlier one is still being written"); the openmv shared-latest-slot server; getstream's "newest over complete beats latency drift" (our 0.6->4.8s doubling IS "latency drift"). Gotcha picked up: swapping one `<img>` src FLICKERS - must double-buffer (two stacked <img>s, opacity-swap on load).

**So the buffer question is answered: NO** - a bigger viewer buffer can't fix a sustained receiver deficit; proven.

**Deliverable: `frame_hub.py`** (road-A probe, replaces the now-deleted naive `mjpeg_test_hub.py` which the A/B proved compounds). Port 8821, standalone, touches nothing in brick6: dxcam full-frame -> `/frame` long-poll returns the newest capture; `/` serves a double-buffered native-`<img>` viewer (onload->next = one-in-flight, no JS decode, no canvas, no flicker) with an on-screen fps readout = the verdict. Delivered to Jim's Downloads as Magic_Cabinet_Frame_Probe.zip. The ONE thing the sandbox can't answer - does the Win10's native `<img>` decode hold a good fps - is exactly what the probe measures on the box. Honest ceiling if native decode is still too slow: WebRTC/H.264 (big build), not more JPEG.

## 2026-12-17 (latest) — THE TRANSPORT VERDICT IS IN: SSE push = dead branch; request/ack = the proven path (box-confirmed). Sandbox is DONE.

Three things closed the loop after the A/B above.

**1. v3 push viewer FAILED on the box.** Jim ran the installer edition (v3 viewer, confirmed via the teal tag after a hard reload) cross-machine: *"not getting better, messing up right away"* (pcap `badupfront.pcapng`). The v3 fixes (one socket per plane + off-thread decode) were correct about the echo/chop STORM but didn't cure the stall — because the stall is the **push-transport class**, not the viewer bug. v3 is retired.

**2. `frame_hub.py` (request/ack) PASSED on the box.** On the real Win10 it held **~24 fps steady with split-second dips to ~9 fps that RECOVER**. So the weak box's **native `<img>` decode keeps up** (the one thing the sandbox couldn't answer), and the dip-and-recover is the structural win — one-frame-in-flight self-heals where push compounded to seconds and died. Open confirm: does it stay CURRENT through the dips or drift behind?

**3. Code review of the shipped installer edition pinned WHY push can't save itself** (read `brick6_vm_hub.py` + `brick6_viewer.html` in full):
- The producer DOES have drop-to-live (`CAP_FRAMES=3`), but it keys off `len(cl.q)` — the **server-side** deque only. The browser drains the TCP socket into its **own internal SSE event buffer** as fast as bytes arrive, so TCP never back-pressures, `wfile.write` always succeeds, `cl.q` stays near-empty, and **drop-to-live never sees the client fall behind.** The real backlog lives in the browser's undispatched-event buffer — invisible to both the server and TCP. **This is exactly the pcap** (one healthy connection, receive window never shrank, picture still lagging).
- The viewer's v3 fixes are real but fix the wrong bottleneck: under full motion the dominant main-thread cost is `JSON.parse` + base64 of each SSE event (a full-screen keyframe is a few-hundred-KB base64 string parsed on-thread), and **EventSource has no backpressure by design** (WHATWG). Off-thread decode doesn't touch the parse/dispatch pin. (The no-backpressure part is documented; "parse/base64 is the specific dominant cost" is inference, not instrumented.)
- Two minor real bugs logged, not urgent: the viewer's `HARDQ` queue-splice drops frames without `.close()`ing their ImageBitmaps (GPU-memory leak under sustained motion); the hub serves the viewer HTML with no `Cache-Control` (the stale-cache trap).

**The 10-minute-clean run, placed correctly:** it was this SSE installer edition, **host→VM path** (Win11 host's browser to the VM it runs inside), video+audio, no burp. That run proved capture/encode/content/audio all good and localized the fault to **delivery to a remote client** — it is NOT a steady-state proof of the LAN path (that path is where SSE jams; the failure is motion-driven, not time-driven).

**SANDBOX STATUS: DONE.** The sandbox proved the class (push compounds, pull bounded) and the code review explains the mechanism; it can't model a real browser/EventSource/LAN, so further sandbox runs would re-prove the same thing. **The remaining tests are real-path micro steps on Jim's box** (one known-input send + a recording per rung): (1) pull, video only, real LAN client — measure send→paint lag AND current-vs-drift; (2) add audio as its own pull step — measure the A/V offset alone; (3) only then wrap into the product viewer. Never two unknowns at once.
