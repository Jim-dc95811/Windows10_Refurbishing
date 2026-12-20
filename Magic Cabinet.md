# The Magic Cabinet — a dumb, universal screen mirror, buildable because we own both ends

> **December 19, 2026 update:** This is retained as the earlier custom video-transport investigation, not the recommended Shield 11 live-media installation. Jim subsequently confirmed smooth initial playback with stock OBS Studio 33.0.3 + MediaMTX 1.22.1 (WebRTC to the existing Windows 10 browser), without Python or custom relay code. See the [current S-G live-media pictogram and theory](docs/shield11-live-media.html) and [revised manual/configuration downloads](https://drive.google.com/drive/folders/19zilHZUTCSo5df1Hr6edaghP6K80c5Vv?usp=drive_link). The historical status and experimental code below are preserved; do not interpret them as the present default build.


*Vision capture, 2026-12-16. Brainstorm/dream stage — nothing built yet. This is the framework the
general contractor is holding; it reframes `Video Forwarding.md` (the YouTube remux-proxy) as a
narrow optimization kept on the shelf. Public-safe. Track 2 / Shield 11 lineage.*

---

> **⚡ UPDATE 2026-12-17 — the transport pivoted and is PROVEN.** The product is **record-and-forward**,
> not the live described-pixel-stream this doc below describes. The video is a *recording being watched*
> (ffmpeg → muxed 5s MP4 chunks → native `<video>` replay behind a deep buffer), so latency and A/V-sync
> are non-issues. **PROVEN perfect on the real VM→Win10 LAN (video-only first rung).** The live
> dxcam/dirty-tile → JPEG → SSE/request-ack mechanism described in the body below is a **DEAD BRANCH**
> (evicted to `HISTORY.md`); read the body for the thesis and the bandwidth thinking, not for the current
> build. Current status is at the bottom + in `CLAUDE.md`.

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

- **SETTLED + PROVEN (2026-12-17): the design is RECORD-AND-FORWARD, and it played perfect video at the far
  end on the real VM→Win10 LAN** (Jim: "complete success"). The video is a recording being watched, so
  latency and sync stop mattering: a deep buffer absorbs paint hiccups, and sync is built in because
  video+audio are recorded into ONE muxed stream. Device = `Magic Cabinet/transport_device/` (ffmpeg cuts
  the source into independently-playable muxed 5s MP4s; a stdlib range server serves them; a double-buffered
  native `<video>` player replays them in order, looping). Video-only first rung proven; next = audio +
  continuous. Build + journal: `Magic Cabinet/BUILD_LOG.md` + the repo `CLAUDE.md` Current State.
- **The live described-pixel-stream transport (dxcam dirty-tile → coalesced JPEG → SSE, then request/ack
  `frame_hub.py`) is a DEAD BRANCH** — a low-latency push can't cross the LAN smoothly (TCP buffers a
  backlog read oldest-first; the browser's event buffer hides it from server+TCP). The whole investigation,
  and why record-and-forward replaced it, is in `HISTORY.md`. The bandwidth math earlier in this doc belongs
  to that mechanism — read it for the thesis, not the current build.
- **Workflow (Jim):** RDP for all control, **no audio on RDP**; to watch a video, start it muted in RDP,
  minimize RDP, and watch the record-and-forward copy on the Win10 browser — an RDP drop never touches the
  video. It inherits the Shield 11 airgap for free (media only, no route back).
- **Research & sources (all documented):** prior art above (RBI / RemoteFX mixed-mode / deep-buffer) with
  links; the industry video-transport survey (progressive download / HLS-DASH / RTSP — ~90% of HLS/DASH
  machinery is for the public internet + unknown clients + scale + loss, all deletable when you own both
  ends on a clean LAN) in `BUILD_LOG.md`; hardware/audio/DRM research in `Magic Cabinet/HARDWARE_BRICKS.md`.
- The fork is settled: record-and-forward for video; RDP kept beside it for control; remux on the shelf.
- Relationship to the repo: this doc is the **vision/framework**; `Magic Cabinet/` is the build;
  `Video Forwarding.md` is the narrow remux optimization held in reserve.
