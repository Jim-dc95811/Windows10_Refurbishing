# The Magic Cabinet — a dumb, universal screen mirror, buildable because we own both ends

*Vision capture, 2026-12-16. Brainstorm/dream stage — nothing built yet. This is the framework the
general contractor is holding; it reframes `Video Forwarding.md` (the YouTube remux-proxy) as a
narrow optimization kept on the shelf. Public-safe. Track 2 / Shield 11 lineage.*

---

## The one line

A **browser-like window on a disposable VM**, whose contents are **mirrored to an owned viewer on the
Win10 side** — by shipping a cheap, described pixel stream over the free LAN, played from behind a deep
buffer. One mechanism, works on **anything that can appear on a screen**. It only sounds dumb until you
see it broke out of the box every previous method was trapped in, because **we own both ends.**

## The thesis — the screen is "magic cabinet #1"

However a thing arrives — YouTube, Rumble, a PDF, a web app — it ends up as **pixels on a screen with
sound**. The screen is the one universal convergence point: everything resolves there, regardless of
source, format, or codec. **Own that point and the viewer that paints it, and you own (almost) everything
that crosses it.** That is the whole idea. The rest is plumbing.

**Honest DRM correction (2026-12-16, from brick-3b research):** "almost." It is true for a *human looking
at the glass* that DRM is upstream of the pixels — but the **capture path is exactly where the OS enforces
protection**. Windows Desktop Duplication / Graphics Capture **black out hardware-DRM-protected surfaces**
(Netflix-class premium video), so the mirror captures **everything the OS doesn't protect from capture** —
which is nearly all real content (YouTube in a browser, maps, dashboards, docs, webcams all come through
fine) but **not** premium DRM streaming. Rarely relevant to the field use case; never claim it away. See
`Magic Cabinet/HARDWARE_BRICKS.md`.

## What it is — the pair

- The **producer**: a window on the internet-facing, **disposable VM** — the avatar that already absorbs
  all the risk in Shield 11. It renders the real web.
- The **viewer**: an **owned** display window on the Win10 — the same WebView2-class viewer we already
  build for the PC-P25 appliance.
- Only a **described pixel stream** crosses between them. This drops **right onto Shield 11's leg C** —
  *"only pixels come back"* — so it **inherits the airgap for free**. No web data ever lands on the
  Win10. The security model doesn't change at all; this is a tighter surface (one window) than the whole
  RDP desktop.

RDP stays as the control/desktop plane for now (a crutch; maybe ditched later). The mirror is a **second,
parallel pipe** that carries just the video surface — the one thing RDP chokes on.

## Why it was never built — the three walls, and why we can take them down

Every prior method was built by specialists trapped in their lane, each bound to meet the standards of
the lane next to them. The screen-reproduction problem has **three walls**, and every industry is stuck
behind at least one:

- **Bandwidth** — codec people optimize for scarce bandwidth. → We hand them a **free gig LAN**.
- **Compatibility** — remote-display people must serve an unknown, untrusted client. → We **own the
  viewer**; it answers to nobody's standard but ours.
- **Latency** — everyone keeps remote display *live* because interactivity demands it. → We give the video
  window an **indefinite buffer** and play from behind; that window doesn't need to be live.

Their standards exist because the general world is hostile. Ours isn't. Remove the three walls and the
cross-lane design is just what falls out — and owning both ends is what makes that legal.

## The architecture — the whole trip in three boxes

```
PRODUCER (on the VM)            TRANSPORT (the LAN)           VIEWER (on the Win10)
browser-like window            plain stream, deep buffer      owned WebView2-class window
  grab pixels @30fps     ──►    fanned to N viewers      ──►   receive tiles, paint them
  tile each frame                                              play from behind the buffer
  compress each tile cheap                                     stitch the frame
  send only CHANGED tiles  ← this is the TPKX dirty-tile engine, exactly
```

- **Producer**: capture the window at 30fps, tile each frame, cheap-compress each tile, send only the
  tiles that changed. "Only send changed tiles" is why cartoons/UI are nearly free — and it's literally
  Jim's TPKX / map-tiling engine pointed at a screen instead of a map.
- **Transport**: a dumb stream over the owned LAN, with a deep (10s+, indefinite) buffer.
- **Viewer**: the owned window receives tiles, paints them, and plays from behind the buffer so it never
  sees the encoder lurch.

## The design call — dumb-and-universal over clever-and-narrow

**Build the dumb universal pixel path, not the YouTube-specific remux.** The remux (in
`Video Forwarding.md`) is efficient but **narrow and fragile** — it breaks on DRM and fights an arms race
forever. The pixel path is **universal** (magic cabinet — anything in the window), has **nothing to
maintain**, and the free-bandwidth flip pays for the "waste." Keep the remux **on the shelf** as a later
optimization only if one specific heavy case ever demands it.

## One-to-many — produce once, fan out

The moment the screen is a **described stream** instead of a live session, showing it on four machines
stops being a streaming problem and becomes a **copy** problem: encode once on the VM, fan the **same
bytes** to every viewer — no per-machine encode, no per-machine session (the inverse of RDP, where each
client is its own session). The **buffer gives sync for free**: all viewers play the same stream at the
same deep delay, so they land on the same frame at the same wall-clock moment on their own.

Two modes, same machinery, chosen **per screen by subscription**:
- **Multiple VMs = individuality** — each screen drives its own window. *This is Shield 11 as it stands:
  one avatar VM per Win10.*
- **Single VM + duplicates = broadcast** — any number of screens mirror one shared producer VM (the
  briefing, the class, the game). *This is the pure add-on on top of Shield 11.*

A house can run both at once: the wall of screens all mirror one shared VM while someone's own machine is
on its private VM.

## Prior art (honest — researched 2026-12-16, don't re-research)

Every ingredient is proven, mature, years-in-the-making software. What I could **not** find is the
**assembly** of all three lanes on an owned LAN as an appliance, plus the buffer trick.

- **The pair itself = Remote Browser Isolation (RBI)** — commercialized and patented. A disposable cloud
  VM renders the web; only a safe representation reaches the user's browser, on **our exact two-tap
  fork**: *pixel-pushing* (scrape the screen, send pixels — "mushy", laggy, breaks copy/paste = our
  universal floor) vs *DOM-mirroring / draw-commands* (strip active code, send a safe DOM + rendering
  instructions for the endpoint to re-paint = our structured ceiling). There's even a patent titled
  *"Remoting application across a network using draw commands with an isolator application."* RBI exists
  for **security on the hostile public internet**, so it never gets our constraint-flips.
  - [Menlo RBI writeup](https://www.menlosecurity.com/blog/considerations-on-closing-the-browser-security-gap-part-5-doing-rbi-right)
  - [Draw-commands-with-isolator patent (US11675930)](https://patents.justia.com/patent/11675930)
- **Per-content codec mixing = how RDP works inside** ("mixed-mode"): each frame is checked for video →
  H.264; else text → a custom text codec (~80% of the data is text); else images → H.264/RemoteFX. Note:
  RDP classifies per *frame*, not cleanly per spatial rectangle.
  - [Microsoft AVD graphics-encoding](https://learn.microsoft.com/en-us/azure/virtual-desktop/graphics-encoding)
- **One-to-many = a whole mature field** (video walls, digital signage — Userful, Appspace, SpinetiX).
  Solved and common; lean on it, don't reinvent it.
  - [Userful screen mirroring for video walls](https://www.userful.com/blog/screen-mirroring-and-why-it-is-important)
- **What's ours / uncommon:** the **deliberate deep/indefinite buffer that trades interactivity for
  encode headroom** on the video window. Every search for buffered remote-display turned up only small
  adaptive jitter buffers for *live* AV sync — nobody parks 10s behind so a GPU-less software encoder only
  has to *average* real-time. That move is ours, because we threw out the live-interactivity wall
  everyone else is bound by.

## The honest hard edge

- **Smooth full-motion video is the one hard rectangle.** The physics that bites is the *real-time* one: a
  software encoder on a GPU-less VM can't encode a full-motion frame in the ~33 ms before the next lands.
- **The buffer is the lever that softens it.** With a 10s head-start the encode no longer has to hit every
  frame on time — it only has to **average** real-time across the buffer; it can lurch and catch up, and
  the viewer (always playing from behind) never sees it.
- **The one residual constraint:** average throughput must still clear **1.0×** over a long run, or the
  buffer slowly drains to a stall. On one window, over a gig LAN, with a cheap tile codec, clearing 1.0×
  average is very doable.
- **Bandwidth, exact:** a gig LAN is ~1000 Mbps. A cheaply-compressed single-window stream runs **tens of
  Mbps** — so 10× of anything is nothing, and fanning to four screens barely dents the wire. The **only**
  thing that wouldn't fit is literally raw, uncompressed, full-screen pixels (~1.5 Gbps) — and we never go
  there, because even trivial compression or only-changed-tiles drops it an order of magnitude. "Bandwidth
  is free" holds as long as we apply even dumb compression — generous, not literally infinite.

## Status

- **The PIPE IS PROVEN through brick 6 (real VM capture + the first PC-to-PC video+audio feed, 2026-12-16)
  — BUT the SSE push transport it used is a DEAD BRANCH, and the fix is settled (2026-12-17).** On a real
  LAN client the SSE push viewer compounds latency without bound (that was the jam). A known-input transport
  A/B proved it's the push *class*, not a viewer bug: every push transport (MJPEG, SSE) ran away to ~4 s
  under a slow client while **request/ack (one-frame-in-flight)** stayed ~18 ms. The request/ack probe
  (`Magic Cabinet/frame_hub.py`) then held **~24 fps on the real Win10**. So the transport is now
  request/ack, not SSE; everything up to it (dxcam capture → dirty-detect → coalesce → JPEG, wire-format
  frozen in brick 1) is proven and carries over. Build + journal: `Magic Cabinet/BUILD_LOG.md` + the repo
  `CLAUDE.md` Current State.
- **Research & sources (all documented):** prior art above (RBI / RemoteFX mixed-mode / video-walls / the
  deep-buffer-is-ours) with links; the hardware, audio and DRM research in `Magic Cabinet/HARDWARE_BRICKS.md`
  (DXcam/DDA, WASAPI loopback, the DRM-blackout caveat); the measured findings in `Magic Cabinet/BUILD_LOG.md`.
- **The real-world number:** a **video playing in a window on a static screen = ~5 Mbps (0.5% of a gig
  LAN)** coalesced — the honest operating cost of what a crew actually does (only the window ships; the
  static page sends nothing). Static screen = 0; full-screen worst-case motion = 35 Mbps coalesced. The
  whole realistic range is a rounding error on a gig LAN.
- **Measured numbers (full detail):** static/normal screen = **free (0 Mbps)**; full-motion full-screen =
  **~240 Mbps @1080p30** with naive per-tile JPEG (24% of a gig LAN) → **~35 Mbps (3.5%)** once the moving
  region is
  **coalesced** into one JPEG (measured 6.8× win — the obvious optimization; the real lever, since JPEG
  *quality* barely moves it). So full-motion is only ~4× a real codec (~8 Mbps) while staying dumb +
  universal + own-both-ends, and the **free LAN makes even the naive number free** (24% vs 0.8%) — the
  "own both ends / threw out the walls" thesis, now a number. **The hybrid rule:** tile the static screen,
  coalesce a moving region (= RDP's mixed-mode, measured).
- **Remaining = real-path micro steps on the box, not design-risk.** The sandbox is DONE (it proved the
  transport class; it can't model a real browser/LAN). Next, one known-input send + a recording per rung:
  (1) request/ack video-only on the real LAN client — measure send→paint lag AND whether it stays *current*
  vs drifts; (2) add audio as its own pull step — measure the A/V offset alone (if it drifts, give audio a
  producer-clock timestamp on one shared timeline); (3) only then wrap into the owned **WebView2** viewer.
  Brick 7 (an input back-channel to retire the RDP crutch) comes after. Sourced hardware spec:
  `Magic Cabinet/HARDWARE_BRICKS.md`.
- The fork is settled: dumb-and-universal; RDP kept as a crutch beside the mirror; remux on the shelf.
- Relationship to the repo: this doc is the **vision/framework**; `Magic Cabinet/` is the build;
  `Video Forwarding.md` is the narrow remux optimization held in reserve.
