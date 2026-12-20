# Video Forwarding — watching big video on a Shield 11 Win10 box

> **December 19, 2026 update:** This is retained as the earlier custom video-transport investigation, not the recommended Shield 11 live-media installation. Jim subsequently confirmed smooth initial playback with stock OBS Studio 33.0.3 + MediaMTX 1.22.1 (WebRTC to the existing Windows 10 browser), without Python or custom relay code. See the [current S-G live-media pictogram and theory](docs/shield11-live-media.html) and [revised manual/configuration downloads](https://drive.google.com/drive/folders/19zilHZUTCSo5df1Hr6edaghP6K80c5Vv?usp=drive_link). The historical status and experimental code below are preserved; do not interpret them as the present default build.


**What this is:** a captured design exploration (2026-12-16, reasoned out with Jim) for how a
Shield 11 Win10 fleet box can watch **full-motion video** well, which plain RDP into the avatar VM
cannot. **Status: reasoning + prior-art research DONE; nothing built yet.** This doc exists so the
next Claude starts where we landed instead of re-deriving the whole chain. It is a *Track 2 /
Shield 11* topic.

---

## The problem (settled, sourced — don't re-litigate)

RDP into the avatar **chokes on big live video** and always will, and it's **not a tweak you're
missing — it's a hardware limit.** Static UI / cartoons (little frame-to-frame change) are nearly
free; full-motion photographic video is the worst case. Microsoft's own AVD docs: remote sessions
are "rendered with the CPU" by default, and smooth video over RDP needs **GPU-accelerated frame
encoding** — a *hardware* feature. Without a GPU it's "software/CPU-based H.264/AVC full-screen
video encoding" = the choke. **A VirtualBox VM has no GPU and VirtualBox can't pass one through**
(PCI passthrough is experimental + Linux-host-only per Oracle's manual; GPU passthrough is a
Proxmox/ESXi/Hyper-V thing). So no USB "video card", no setting, no eGPU fixes it on this stack.
RDP is a *control* protocol, never built to be a *video streaming* protocol. Big live video is a
**fixed architectural ceiling** of the GPU-less-VM-over-RDP chassis.

Sources: [AVD GPU acceleration](https://learn.microsoft.com/en-us/azure/virtual-desktop/graphics-enable-gpu-acceleration) ·
[Graphics encoding over RDP](https://learn.microsoft.com/en-us/azure/virtual-desktop/graphics-encoding) ·
[VirtualBox PCI passthrough](https://docs.oracle.com/en/virtualization/virtualbox/6.0/admin/pcipassthrough.html)

## The reframe that dissolves it (Jim's chain)

Stop trying to mirror *pixels*. **It's a data problem, not a video problem** — at the cable it's
just bytes, and routing bytes from the VM to the Win10 is trivial (a socket and a loop). The move:
the VM is a **packet middleman** that **remuxes** the stream — **repack + relabel the container,
never touch the compressed payload.** Key vocabulary: **remux ≠ transcode.** Transcode = decode +
re-encode (the CPU-melting step RDP does to pixels). Remux = repackage the wrapper, media bytes
ride through sealed → the VM's CPU stays near-idle (same reason watching locally in Edge sat at 1%
GPU). The Win10 plays the forwarded stream in its **own** player, which **hardware-decodes** it
cheaply — the decode direction was always free.

**What the VM actually touches (envelope only):** terminate TLS (it holds the connection, so it
decrypts to see segments — light, AES-NI), rewrite the manifest + relabel segment URLs to point at
the VM, forward the segment bytes verbatim.

## The two relaxations that make it genuinely easy

1. **Perfect LAN kills adaptive bitrate.** ABR (serving different quality for a varying network) is
   the entire reason HLS/DASH exist. On a 2-ft gigabit LAN that benefit is worthless → we don't
   need the protocol's headline feature.
2. **No-latency / deep buffer kills real-time pressure.** Jim's call: a 10s+ startup delay is fine.
   That converts a hard *real-time* streaming problem into a relaxed **prefetch pipeline** — stay N
   seconds ahead, serve from a stocked buffer, never race the playhead. A slow segment is absorbed
   by the buffer instead of stalling (this is the exact failure mode — "lock up, recover with
   unsynced A/V" — that killed the RDP attempt).
3. **The smoothing is free.** Bursty chunks in → steady playback out is *the player's buffer's job*,
   already solved by every video player. If the VM just keeps the Win10's player fed, the **Win10
   player does the identical cache-and-steady-stream that makes YouTube look good.** The VM never
   produces smoothness; the receiver's buffer does.

## The architecture

```
YouTube → [ VM: fetch → remux (repack+relabel) → re-serve ] → LAN → [ Win10: player plays it ]
                        no transcode, envelope only            the receiver's buffer smooths it
```
- **Win10 receiver = a player, NOT a browser.** Build it like the P25 Appliance's `P25Display`: a
  **WebView2 host** (Chromium core, sealed engine, locked to one local page, no address bar) →
  a page with a `<video>` element **+ hls.js**. That one receiver covers both feeder formats:
  plays progressive MP4 natively from a bare `src`, and HLS via hls.js. (Desktop Chromium won't
  play a raw `.m3u8` in a bare tag — that's the one gotcha — hence hls.js.) Needs the Evergreen
  WebView2 Runtime on the box (the known install-once landmine).
- **Feeder format (determined by deep research):** on a perfect LAN, **progressive MP4** is
  soundest for a *direct/file* source (bare `<video>`, zero JS, audio pre-muxed, fewest failure
  modes). For *YouTube-style* (segmented, split audio+video, maybe live) use **HLS via hls.js** —
  it matches the source's segment shape (VM stays near pass-through) and hls.js is the most mature,
  most-maintained player (~14.8M weekly npm installs; Mux calls the DASH ecosystem "more
  fragmented"). CMAF lets you repackage YouTube's DASH segments to HLS with **no re-encode**.
- **Airgap:** the Win10 only ever talks to the **VM**, never to Google — so the fleet's pixels-only
  / no-internet posture holds; only inert media crosses. (The real containment boundary remains the
  **reverse-RDP seal**, as always — the Win10 has a live channel to the internet-connected VM.)

## THE SECRETS — prior art (this is well-trodden; do NOT build from scratch)

The self-hosted-YouTube-proxy world **already built this exact architecture.** Study/reuse before
writing anything:

- **⭐ Invidious & Piped** — open-source privacy YouTube front-ends. Jim's architecture *is* theirs:
  a **backend/extractor** resolves the video, a **proxy** fetches the media and re-serves it, and a
  **frontend player** plays the proxied stream — **the client never talks to Google** (that's the
  privacy model = our airgap by default). Piped: frontend uses **shaka-player**, a dedicated **Rust
  proxy** (actix-web + reqwest) carries the content. Invidious is a single Crystal app that proxies
  via `/videoplayback`. These are the mature, battle-tested reference designs.
  [Piped architecture](https://docs.piped.video/docs/architecture) ·
  [Invidious](https://github.com/iv-org/invidious) · [Piped](https://docs.piped.video/docs/why)
- **yt-dlp = the extraction engine.** The de-facto resolver of YouTube's actual stream URLs (handles
  the JS/URL-signing arms race; needs updating when YouTube changes). A whole ecosystem already
  wraps it as a local HTTP re-server: [yt-proxy](https://github.com/mejgun/yt-proxy),
  [ytdlp2STRM](https://github.com/fe80Grau/ytdlp2STRM), [vroxy](https://github.com/techanon/vroxy),
  [ydls](https://pkg.go.dev/github.com/wader/ydls),
  [mediaflow-proxy](https://mhdzumair.github.io/mediaflow-proxy/usage/examples).
- **ffmpeg `-c copy` = the remux.** "Repack without re-encode" (transmux) is a one-liner — e.g.
  HLS→MP4 stream-copy. [ffmpeg -c copy explained](https://dev.to/javidjamae/ffmpeg-c-copy-explained-how-to-remux-video-without-re-encoding-3k79) ·
  [remuxing](https://transloadit.com/glossary/remuxing/).
- **Player libraries:** **hls.js** (most-adopted HLS, MSE, handles split audio/video tracks),
  **shaka-player** (what Piped uses; DASH+HLS+DRM), **dash.js**. All feed a `<video>` via MSE.
- **Browser-tap route** (ride the real player past YouTube's arms race instead of re-implementing
  it): a **mitmproxy** (Python) the VM browser routes through, or an **MV3 browser extension /
  stream inspector** that captures the segments the player fetched. The extension sees *decrypted*
  content (no TLS-MITM needed); a network proxy needs its CA cert installed in the VM browser.
- **The DRM wall (hard stop):** Widevine/PlayReady content (Netflix, YT rentals) is encrypted to the
  player's CDM — there are **no clean bytes to remux**. Can't be forwarded. YouTube's *ordinary*
  videos are not DRM'd (yt-dlp gets them); premium/protected are.

## The fork (what decides effort) + honest guidance

- **Direct / known source** (plain MP4, non-DRM HLS, your own content): trivial — one GET, remux,
  re-serve. Progressive MP4 + bare `<video>`.
- **Arbitrary YouTube:** the work is **extraction** (getting clean segments out of the signed,
  JS-orchestrated page), not processing. Solved by yt-dlp / Invidious / Piped, but it's a
  maintained **arms race**. DRM content is impossible.

**Simplest-first (Jim's steer, and the anti-reinvent rule):** don't rebuild codecs or players — bolt
in proven engines. For a proof-of-concept: **`yt-dlp` + a tiny Python HTTP re-server** feeding a
**WebView2 `<video>`+hls.js** player. If YouTube's arms race becomes a maintenance headache, either
**run Invidious/Piped on the VM** (the whole thing, already built) or graduate to a **browser-tap**
(let the real browser fight YouTube; you just copy the segments). Prove the pipe with a direct MP4
first.

---

## FULL REFERENCE BANK (every link from the 2026-12-16 deep dive — banked so nothing's re-researched)

**⭐ Prior art — self-hosted YouTube proxies (THIS architecture, already built, battle-tested):**
- Invidious (Crystal; proxies media via `/videoplayback`, client never hits Google) — https://github.com/iv-org/invidious · https://en.wikipedia.org/wiki/Invidious
- Piped — why: https://docs.piped.video/docs/why · architecture (frontend shaka-player + **Rust proxy** actix-web/reqwest carries content + Java backend): https://docs.piped.video/docs/architecture
- Invidious vs Piped compared: https://selfhosting.sh/compare/invidious-vs-piped/

**yt-dlp = the extraction engine + ready-made local re-servers:**
- yt-dlp man page: https://man.archlinux.org/man/yt-dlp.1
- yt-proxy (resolve → serve over HTTP): https://github.com/mejgun/yt-proxy
- ytdlp2STRM (YouTube/Twitch/etc → STRM for media servers): https://github.com/fe80Grau/ytdlp2STRM
- vroxy: https://github.com/techanon/vroxy
- ydls (youtube-dl HTTP service, Go): https://pkg.go.dev/github.com/wader/ydls
- mediaflow-proxy (media-stream proxy, examples): https://mhdzumair.github.io/mediaflow-proxy/usage/examples
- @warren-bank/hls-proxy: https://www.npmjs.com/package/@warren-bank/hls-proxy
- liveproxy: https://github.com/back-to/liveproxy

**Remux = repack without re-encode (ffmpeg `-c copy` / transmux):**
- ffmpeg `-c copy` explained: https://dev.to/javidjamae/ffmpeg-c-copy-explained-how-to-remux-video-without-re-encoding-3k79
- remuxing glossary: https://transloadit.com/glossary/remuxing/
- HLS → MP4 stream-copy walkthrough: https://shivankaul.com/blog/hls-to-mp4
- DASH `.mpd` → segments → stitched MP4 (practical): https://dev.to/ai_ai_c7d6c56f61323774fca/inside-instagrams-dash-manifest-from-mpd-to-segment-to-stitched-mp4-118e

**Player side (receiver) + format choice:**
- Mux — HLS vs DASH (DASH ecosystem "more fragmented"): https://mux.com/articles/hls-vs-dash-what-s-the-difference-between-the-video-streaming-protocols
- hls.js deep dive (most-adopted HLS player, MSE, split audio/video tracks): https://www.forasoft.com/learn/video-streaming/articles-streaming/hls-js-deep-dive
- dash.js deep dive: https://www.forasoft.com/learn/video-streaming/articles-streaming/dash-js-deep-dive
- Libraries: hls.js (`github.com/video-dev/hls.js`), shaka-player (`github.com/shaka-project/shaka-player`), dash.js (`github.com/Dash-Industry-Forum/dash.js`)

**Browser-tap route (ride the real browser past YouTube's arms race):**
- mitmproxy (Python MITM proxy): https://mitmproxy.org
- Building an MV3 browser "stream inspector" extension (captures the segments the player fetched): https://builder.aws.com/content/3MRFThSTuHMKCC52x2hfhjQ8hKr/from-prompt-to-manifest-v3-lessons-learned-building-a-browser-stream-inspector-with-ai-coding-agents

**Why RDP chokes on video (the hardware-limit sources — settled, don't re-litigate):**
- AVD GPU acceleration (GPU-accelerated *frame encoding*; default is CPU): https://learn.microsoft.com/en-us/azure/virtual-desktop/graphics-enable-gpu-acceleration
- Graphics encoding over RDP: https://learn.microsoft.com/en-us/azure/virtual-desktop/graphics-encoding
- VirtualBox PCI passthrough (experimental, Linux-host-only → no GPU passthrough on this stack): https://docs.oracle.com/en/virtualization/virtualbox/6.0/admin/pcipassthrough.html
- Multimedia Redirection (MMR) — the enterprise version of "send the stream to the client to decode," locked to AVD/Windows 365: https://learn.microsoft.com/en-us/azure/virtual-desktop/multimedia-redirection
