# Magic Cabinet — build log

*The running build journal. Vision lives in `../Magic Cabinet.md`; this is the brick-by-brick trail.
Claude is lead; Jim watches it run and steers. Nothing here ships until it's proven.*

## The brick plan (rough, current)

1. **Viewer + fake producer, one box, no network** — prove stitch + buffer + fan-out, nail the wire
   format. ← **DONE (2026-12-16)**
2. **Split producer ↔ viewer across a real transport** — a tiny stdlib hub (SSE or WebSocket) on one
   process, viewers as separate browser tabs/machines. Proves the LAN hop + real network fan-out, and
   lets us *measure actual bytes/sec* for the first time. ← **DONE (2026-12-16)**
3. **Real screen-capture producer** — grab an actual window's pixels on a VM at 30fps → tile → the same
   contract. This is the hardware-tied end; it just has to satisfy the contract brick 1 already froze.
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
