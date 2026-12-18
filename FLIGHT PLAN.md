# FLIGHT PLAN — the move-queue

**What this is:** the running to-do list Claude is holding in its head, written
DOWN and AHEAD of the work, so a compaction can't erase it. Commits save what got
*finished*; this file saves what was *about to happen next, and why*. The thing the
hammer destroys is the plan beyond the next step — so that plan lives here.

**The rule — Claude keeps this fed automatically, without being asked:**
- Before starting a new chunk of work, write the next moves here FIRST (ahead of doing them).
- Delete / strike a move the moment it's done; drop it into JUST FINISHED.
- On resume, READ THIS FILE before working — it's the plan the last Claude was mid-stride on.
- Keep it rough and current over tidy and stale. A live scratch list wins.

---

## CURRENT OBJECTIVE
Build the missing half of the continuity system — capture the *move-queue* so the
sequence of planned steps survives a compaction (this file is that capture).

## ⭐ ACTIVE THREAD — Magic Cabinet: BROWSER-RECORD ladder (Jim's 4 rungs). Full state in CLAUDE.md Current State.
**Pivot 2026-12-17 eve:** capture the video FROM INSIDE the VM's browser (getDisplayMedia tab-capture → MediaRecorder → .webm), not OS screen-capture (gdigrab+dshow = ffmpeg 6.0+ regression, ~1 fps). Delivery stays record-and-forward (deep buffer); the 5s transport device already proved transport+chunk+buffered replay across the LAN. Source doesn't matter once it's in the browser EXCEPT DRM (black to all). Rungs, one at a time:
- **Rung 1 — record a tab to a file.** ✅ **PROVEN on Jim's box 2026-12-17** (YouTube tab → real 9.4 MB VP9+Opus .webm). Hardened to **Browser Recorder v3** after a cold-agent review (truncated upload rejected, stream-to-disk, 127.0.0.1, robust Range, full-cleanup on Stop-sharing; 9/9 tests). `Magic Cabinet/browser_record/`.
- **Rung 2 — replay on the same VM.** ✅ **PROVEN** (the .webm plays back; v3 serves it with Range/206).
- **Rung 3 — play on another machine over the LAN.** ✅ **PROVEN on Jim's box 2026-12-17** (Browser Recorder **v5**; full .webm plays straight through on the Win10 box, no reset). So the whole record→forward→play-elsewhere chain works for a FINISHED file.
- **⛔ NOT LIVE VIDEO. Record-and-forward of COMPLETE FILES (frame corrected by Jim 2026-12-18).** No live stream, no never-ending feed, no un-finalized webm, no "liveness" question — that's the live-video ghost Jim keeps killing; don't re-import it. THE LOCKED MECHANISM (recite verbatim before any build; see CLAUDE.md): record browser output as a webm FILE → cut that file into small pieces → reassemble (shared header + pieces in order) into ONE continuous webm → rebroadcast that single webm to the Win10, which plays it as one file to end-of-file. NOT a queue of separate files swapped back-to-back (BANNED, already failed). Deep buffer keeps the reassembled webm ahead of the playhead (laws #1–2). **SANDBOX-PROVEN 2026-12-18 (data-path integrity only):** finished webm → slice at cluster boundaries (header + headerless pieces) → broadcast via dumb byte-relay → reassemble = byte-identical to original (sha match, decodes clean). Harness in `cabinet_test/` (known.webm, slicer.py, relay.py, reassembler). Mechanism for producing/sequencing the finished units = Jim's to define; build only after his go.
- [SUPERSEDED] Headless `test_v7.js` PASS: continuous recorder → ordered chunks (chunk 0 EBML init, concat = one webm w/ audio+video); MSE player → buffered ONE continuous range (no gaps), currentTime smooth across boundaries, 0 errors; live play-while-recording holds. v6 superseded (git history).** v6 live test (Jim, 2026-12-17): VIDEO rock-stable at 60s segments, but AUDIO fails at every boundary — drops + 'double-speed for a second or two' (audio catch-up after the seam) + A/V loses sync. Root cause = the element SWAP: each segment is a separate media file/audio pipeline; stop/restart cuts audio & video at different instants and the player resyncs audio independently of video. The DIAL can't fix it (confirmed at 60s). Wire is fine (video rides the same bytes, stable) — it's 100% client-side. FIX = MSE: ONE continuous MediaRecorder (timeslice ~1s, never stops) → chunk 0 = init segment, chunks 1..N = clusters → POST in order → far box appends to ONE MediaSource SourceBuffer (default 'segments' mode, honor timestamps) → one <video>, one clock, gapless A/V. PULL-based (consumer GETs /chunk/<n> in order, 404=not-yet, deep start buffer) so it does NOT repeat the evicted low-latency PUSH wall — buffer is unconstrained, a backlog is just buffer. Evict buffered ranges behind the playhead to bound memory. TEST headless (Playwright): chunk 0 is a valid webm init, concatenation ffprobe-plays, MSE appends all chunks no error, currentTime advances continuously across many 1s boundaries, **buffered() is ONE continuous range (no gaps = no audio silence)**. Audio-sync-by-ear is Jim's live call. Then deliver + update docs. Fallback-of-fallback if webm-MSE misbehaves on his Chromium = fMP4 remux.
- **Rung 4 — ✅ BUILT + sandbox-proven (6/6) + DELIVERED as Browser Recorder v6 (segment loop); awaiting Jim's live run.** Headless proof in `Magic Cabinet/browser_record/test_v6.js` (recorder→4 independently-playable segs; player crosses all boundaries, no reset; live pickup). `Browser Recorder v6.zip` → Downloads. Jim's live gesture: getDisplayMedia tab-pick + judge the boundary hitch on real video (turn segment length up if it shows; MSE append is the last-resort fallback). Jim green-lit 2026-12-17: goal = a continuous/chunked feed; buffer is UNCONSTRAINED (20s to bank is fine). Mechanism agreed = **segment loop**: recorder stops+restarts every N sec so each .webm segment is COMPLETE/independently playable (sidesteps webm-header-in-chunk-0); far end plays them back-to-back with a **double-buffered `<video>` swap** (preload N+1 while N plays, swap on `ended`). Hitch only at boundaries → **longer segments = rarer hitch**; segment length is a DIAL (default 30s). Latency we don't care about buys fewer hitches. Fallback if the boundary hitch shows = MSE append (webm-MSE quirky). BUILD: v6 index.html (segment loop + dial), transport_server.py (continuous double-buffer player page, poll /list but NEVER re-set a playing video — the v5 reset landmine), recorder_server.py (v5 save, reused). TEST headless myself (Playwright Chromium) before Jim sees it: segments record+save independently playable; player plays past multiple boundaries, no reset-to-0, picks up newly-arrived segments. Then deliver + update CLAUDE.md/Current State.
- **Rung 4 — chunking.** OPEN QUESTION, not yet started: chunking only matters for watching while STILL recording (a live/ongoing feed). For record-then-watch, rung 3 is already the finished thing. Ask Jim if he needs the live case before building rung 4.
- **Rung 3 — transport to another machine + play there.** ✅ BUILT + tested here: `transport_server.py` serves the recordings folder to the LAN (0.0.0.0:8824, list+player, robust Range); a remote browser pulled Jim's real 9.4 MB .webm and played it (1272x588, 206). Packaged as **Browser Recorder v5** (recorder localhost + transport LAN, 2 numbered bats). **FIX:** the v4 player re-polled the list every 4 s and re-set the video src → playback snapped to start ('whole tab resets'); v5 loads once, nothing on a timer (re-tested: currentTime 0.97→9.01 monotonic, single page load). **AWAITING Jim's live cross-machine re-run** (bat 2 on the VM, allow firewall, open the printed URL on the other box, Ctrl+Shift+R).
- **Rung 4 — chunk so it reassembles at the far end.** Largely proven by transport_device; may need MediaRecorder timeslice chunks or webm→fragmented remux.
- Custom WebView2 viewer (P25Display) enters rungs 3-4: owned auto-player + drops the share-prompt.
- **Housekeeping:** bridge to 'jims' IS connected (verify with get_device_info); ask Jim which connected folder = the VM's Z:. preferences.md near its 16 KB cap — condense soon.
*(The Master-File / Shield-11 moves below are a separate, still-open thread — not displaced by this.)*
## NEXT MOVES (in order)
0★. ✅ **DONE (sandbox) — TWO-PLAYER SEAMLESS HANDOFF harness built + proven.** `Magic Cabinet/handoff/` (serve_handoff.py `?lead` knob + page + rig_handoff.js + 6 known-tone segs). Ran Jim's method: output reproduced the 300→800 Hz input tone-for-tone at lead=0/150/300 ms, **0 seam gap, 0 overlap** (`RESULTS.md`). Sandbox pass = necessary not sufficient (v7/MSE also passed sandbox then broke live). **→ REAL RUN is the next move (0★★ below).**

0◆. **DESIGN DOCUMENTED (2026-12-17 night) — `Magic Cabinet/GATED_RELAY.md` + reproducible harness `Magic Cabinet/gated_relay_test/`.** Jim's concept: a 4-way **gated, clock-locked, deeply-buffered relay** — 2 recorders + 2 senders, all four handoffs fire on ONE shared clock (not on stop/ended events), handoff is an **overlap trimmed at a gated cut** (not a gap), and the output is **primed** (bank several finished segments before playing). Measured basis: the tag-team experiment showed the record handoff loses ~130 ms CUMULATIVE drift because it hands off on a gap (recorder B starts after A stops); clock-gated overlap drives that to zero. ⚠ This fixes the seam **DRIFT** only — it is NOT the fix for the total-audio-failure on the real box (which never reproduced in the loop; separate capture/environment issue). Next if pursued: build the gated-overlap recorder/sender on the shared clock and re-measure (harness is ready).\n\n0★★★. **❌ FAILED ON JIM'S REAL RUN (2026-12-17 night) — AUDIO. Short high-pitch burst then TOTAL audio failure (video fine).** Same death as v7 (MSE). Path A re-encodes nothing, so this proves delivery is NOT the cause — the recorded webm's audio (getDisplayMedia→MediaRecorder on the VM) is itself broken, OR the VM/Win10 audio stack is. STOP building delivery. **NEXT MOVE = GROUND TRUTH:** (a) Jim drops a real recorded `.webm` in `C:\Shared` → I decode it: actual audio sample rate + exact timestamp audio stops; (b) read Jim's Wireshark `.pcapng` with `pcap_tools.py` (now in his Downloads). Confirm the cause FROM the file before any code. Candidate causes to confirm not assume: VM device/capture sample-rate ≠ the 48 kHz Chromium tags (sourced: Mozilla 1437366, 1844181; W3C list) = the pitch; audio track ending mid-record = the silence-after. Only real acceptance test = Jim's ear. The two delivery packages (handoff, live_webm) are done and moot until the recording's audio is fixed. — STALE "delivered, awaiting run" note below is superseded.\n\n0★★-done. ✅ **BUILT + ALL-PASS (control logic only) + DELIVERED (2026-12-17 night).** `Magic Cabinet/broadcast_handoff/` + delivered to `C:\Users\dc958\Downloads\Broadcast Handoff\` (bat + System Files, verified on disk). Rig ALL PASS: recorder loop makes standalone segments; viewer idx 0→5 monotonic, idle muted (no overlap), no stall, in BOTH deep-buffer and live-arrival. **Jim runs it:** VM → double-click the bat → recorder opens → Start broadcasting → pick the video tab (Share tab audio); Win10 box → open `http://<vm-ip>:8850/view` → ▶ Tune in → watch across a segment boundary. Dials: recorder `?seg=` (default 30s, prod ~180), viewer `?lead=` (default 150ms). **Finding to watch on his run:** the per-boundary SOURCE sliver (stop/restart gap) — size unknown on real HW (sandbox ~2s/seg was headless/synthetic overhead, not representative). ORIGINAL PLAN KEPT BELOW for reference.\n\n0★★-orig. **package path A (two-player handoff) for Jim's real VM→Win10 run. Jim chose A 2026-12-17 ("heartier, cyber safer" — independently-playable files, no live muxer during playback, viewer never reassembles).** Build `Magic Cabinet/broadcast_handoff/`: ONE server (`broadcast_server.py`) serving `/record` (recorder page, opened on the VM at localhost — getDisplayMedia needs secure context), `POST /seg`, `/list` (growing), `/seg/<n>.webm` (Range), `/view` (two-player A/B viewer, opened on the Win10 box over the LAN, plain `<video>`, no secure context needed). Recorder = segment-loop MediaRecorder (stop/start every SEG s → each .webm independently playable; `?seg=` dial, default 30 s for the test so a seam comes fast) POSTing each finished segment. Viewer = the proven gain-swap handoff but over a GROWING `/list` (poll, prime next, recover if next not yet ready). **Honest tradeoff to tell Jim:** stop/start drops a sliver (~frames) of SOURCE at each segment boundary — imperceptible at 3-min segments, inherent to independently-playable files. **Test myself headless first (standing rule):** (1) server receives POSTs, writes real bytes, /list grows, Range serves; (2) segment-loop recorder emits valid standalone webm segments (drive MediaRecorder on a synthetic canvas+oscillator stream — getDisplayMedia is Jim's one live gesture, the documented exception); (3) INTEGRATION: viewer against segments ARRIVING over time (known tones) → AnalyserNode confirms output follows the tones + crosses boundaries live. Then deliver the folder to Downloads (one obvious bat per side) + update CLAUDE.md. Fallback stays path B (`live_webm/ -live 1`).

00. **MAGIC CABINET — CONTINUOUS-WEBM path (no MSE). Direction changed 2026-12-17 night: stop stitching MediaRecorder chunks into MSE; make ONE well-formed continuous WebM (ffmpeg `-live 1`) and play it in a plain `<video>`.**
   - ✅ **Playback half PROVEN in sandbox** (`Magic Cabinet/live_webm/`, `live_server.py`+`rig_live.js`): plain `<video>` on an ffmpeg `-live 1` WebM = tone steady 1001 Hz for 30 s, **0 dropouts**, 0.999× speed, buffered ahead, no MSE. Symptom was audio cutting out (Mozilla 1400674 WebM/MSE), not just pitch.
   - ✅ **Remux JOIN PROVEN** (`Magic Cabinet/live_webm/live_remux_server.py`, `record_mediarec.js`, `rig_remux.js`): a real MediaRecorder webm (vp8+opus 48k, duration=N/A) re-wrapped by `ffmpeg -c copy -cluster_time_limit 2100 -live 1 -f webm` → plain `<video>` = 1001 Hz steady 20 s, 0 dropouts, no MSE.
   - ⏳ **NOW: the LIVE-PIPE variant** — browser MediaRecorder POSTs chunks live → server pipes them to `ffmpeg -i pipe:0 -c copy -f webm -live 1 pipe:1` (growing stream, no `-re`) → plain `<video>`. Build + headless-measure (the one wrinkle: ffmpeg reading a GROWING webm from stdin). 
   - THEN: package for the VM→Win10 (browser tab-capture → ffmpeg remux on the VM → plain `<video>` on the Win10) → deliver → Jim's live run → Browser Recorder v8.
   - PARKED: the MSE `mode="sequence"` one-liner + the Pitch Rig (`Magic Cabinet Pitch Rig.zip` in Downloads) — superseded by the no-MSE direction; keep the rig as a measuring tool only.
0. **THE MASTER FILE — "one file, the whole bag" shop manual (ACTIVE, 2026-12-14). FULL SPEC IS IN CLAUDE.md's
   CURRENT STATE — read it; this is the short pointer.** Source `graphics/win10_technical_reference.html` →
   `scratchpad/render_ref.py` (Playwright Letter, navy+gold, Inter/DejaVu). Two cleanly-divided routes
   (Repurpose / Shield 11). **Length is no object (Jim: "200 pages, who cares, it has a TOC"); it's for HUMANS
   so REAL screenshots in every segment ("our art is screenshots").**
   - **DONE (2026-12-14):** style proof approved; screenshot library robbed from the Drive PDFs → `graphics/ref_img/`;
     **the full 4-LANE rebuild is written, rendered (30pp) and delivered** (commit 8fe94dc). Template live:
     §0.3 Master Software List + Theory → Install → Post-Install Optimization ("your equipment could vary") →
     Proof, across 4 Repurpose + 5 Shield 11 segments; real shots in, 11 gaps marked as `.needshot` boxes.
   - **POLISH PASS — DONE (2026-12-14, commit 654a391; 32-pp PDF delivered).** Pro-pagination (footer page
     numbers, fresh-page segments, keep-together, Notes pages) + verified agent fixes (Legacy/MBR branch;
     de-conflicted local-admin; dropped bogus "#799"; TOC symmetry + App A-D; unused WAN addr; seal/router
     caveats; fleet def; RAM/READY). Render recipe now in-repo `graphics/render_ref.py` (footer-only; render
     from inside `graphics/`). **Open:** Jim to name the kit's tested router in the S·C box.
   - **THEN:** Jim shoots the 11 needed screenshots → drop PNGs into `ref_img/` → re-render → put PDF on Drive →
     produce the final "Drive files safe to weed" list. *(Old `shield11_technical_reference.html` = DEAD, ignore.)*
1. **Boot Shield11-2** (the VirtualBox linked clone of the golden Shield 11), confirm its own IP, RDP into it
   from a 2nd Win10 → prove two simultaneous seats. *(last bench gate before the
   multi-seat section can be written. Needs Jim's hands on the HP — I guide, he drives.)*
2. **Add the proven multi-seat result** once move 1 is proven — into the new combined guide
   (`graphics/build_with_your_ai.html`) and/or the System Technical Reference. *(The combined guide already
   covers multi-seat conceptually — linked clone per seat; this is the "2 simultaneous seats PROVEN" receipt.)*
3. **Two Drive follow-ups for Jim:** (a) clean `RDP Compatibility Settings v6.pdf` is now on Drive —
   Jim deletes the old connector-locked `v5.pdf` (still has the one Taster line; I can't trash it).
   (b) `Shield 11 - Build Guide v0.1.pdf` interior needs **Jim's source file** (title's done; the
   screenshot pages still say Taster).

## PARKED / LATER (not next, don't lose)
- **THE MAGIC CABINET — dumb-universal screen mirror (on Jim's go) — full vision in `Magic Cabinet.md`.**
  Fork SETTLED 2026-12-16: build the **dumb universal pixel path**, NOT the YouTube remux. Producer = a
  browser-like window on the disposable VM → grab pixels @30fps → tile → cheap-compress → send only
  changed tiles (the TPKX dirty-tile engine). Transport = plain LAN stream + deep/indefinite buffer +
  fan-out to N viewers. Viewer = the owned WebView2-class window (like the P25 appliance `P25Display`) →
  paint tiles, play from behind the buffer. RDP stays as a crutch beside the mirror (maybe ditched later).
  Inherits the Shield 11 airgap for free (leg C, pixels only). One-to-many = free (produce once, fan the
  same bytes; buffer gives sync). Honest edge: smooth full-motion needs the encode to *average* 1.0× over
  the buffer or it drains; raw full-screen (~1.5 Gbps) is the only thing a gig LAN won't carry — never
  needed. **NOW ACTIVE BENCH (2026-12-16). PROVEN end-to-end on real hardware over the Shield 11 airgap leg:**
  software pipe (bricks 1–4b), brick 5 real-VM capture (dxcam binds the VirtualBox virtual display), cross-machine
  (HP host browser drew the VM), full-motion YouTube in sync (*"kicked rdp's ass hard"*), brick 6 self-healing
  (*"not a single stuck"*), + **audio** (picture+sound, *"flawless"*), + two follow-on fixes (burp-reconnect `1a3e370`,
  pause-heartbeat `0ad8eef`), + **✅ A/V SYNC PROVEN (`125c97b`, viewer-only): audio drop-to-live** (`LEAD_MAX`=0.60
  cap + flush scheduled sources to ~live) — audio locks to video, settles clean, runs long with no stutter.
  **⭐ MILESTONE: the first PC-to-PC video+audio feed, end to end over the Shield 11 airgap leg (Jim: "This is huge").**
**✅ SUPERSEDED 2026-12-17 — see the ⭐ ACTIVE THREAD at the top of this file; that move-queue is current.** The 12-16 stutter/storm work below/here is HISTORY: the **SSE push transport is the DEAD BRANCH** (it compounds on a real LAN client), so the v3 viewer fixes and the "re-run v3 cross-machine" plan are RETIRED — the path is request/ack (`frame_hub.py`, proven ~24 fps on the box). Two findings SURVIVE into the real-path steps: (a) **render VM content with HARDWARE ACCELERATION OFF** (Edge: System → *Use graphics acceleration* OFF + restart; VLC: HW decoding Disable) — A/B confirmed it kills the dxcam None-gap capture blackout (accel-OFF max 28.5 ms/60 s vs 14 spikes >300 ms accel-ON); (b) the **METHOD** — known clip → loopback-first → producer self-measures → read the pcap. Full detail: `Magic Cabinet/BUILD_LOG.md`.
- **THE YOUTUBE REMUX — now the SHELF optimization (`Video Forwarding.md`).** The narrow, efficient path:
  yt-dlp fetch/remux → HLS/MP4 over the LAN → WebView2 `<video>`+hls.js. Breaks on DRM, fights an arms
  race. Build it ONLY if one specific heavy case ever demands more efficiency than the dumb path gives.
  (Invidious/Piped on the VM = the whole architecture already built, if ever wanted.)
- Pressure-test the **reverse-RDP seal** (redirection-off) against a *popped* Shield 11 VM
  attacking back down the session at the Win10 client — is the seal the whole wall or
  just the easy 80%? Resolve before it ships to a crew.
- **The 2-router "Shield 11 kit" — a product direction worth keeping (2026-12-13, Jim gut-confident, red-team-clean).**
  Sell router 2 as a **pre-configured group kit** sized by the Win11 host's VM/seat count (4-seat host → 4-seat pod;
  mirrors the buying chart → one matched SKU). The kit manufactures the whole airgap at the bench so the field install
  needs zero networking skill — the customer supplies **one** thing: a free **static IP** for the WAN. Baked in: WAN
  static + **dead/blank gateway** (no road to the internet, but still reaches the main-LAN VMs by ARP — directly-connected
  routing, confirmed, [networklessons](https://networklessons.com/cisco/ccna-200-301/what-is-a-default-gateway)); **NAT on
  (the default)** = isolates + hides the fleet (the Win10s have NO presence on the hostile LAN, invisible to a popped edge
  router — only an active scan finds router 2's WAN, and it's a dead end); DHCP + **WiFi** on the fleet LAN (normal
  workgroup life for the Win10s — shares/printers/roaming — minus only the internet door); forwarding locked to RDP→VM IPs.
  **Kit LAN subnet = `10.77.x`** (oddball, never collides with the site network). Router 2 = a **plain retail/OpenWrt box,
  NOT ISP-managed** (no TR-069 WAN mgmt plane to sweet-talk). **Bench check before any claim:** confirm the chosen model
  keeps its WAN up + forwards with a static IP and blank gateway (a few cheap firmwares sulk "no gateway = no internet").
  Why it beats the original per-box airgap: it airgaps the **fleet as one object** — portable pod, plug-and-play, single
  control point, and it contains an *outbound* breakout too (a compromised Win10 can't call home). Threat model it was
  judged under: attacker owns the edge router, zero-click, no insiders.
  **UPDATE 2026-12-14 — now the HARDENED canonical build (see CLAUDE.md CURRENT STATE):** a **plain switch**
  between the edge router and {Win11 host + Router 2} carries ALL RDP traffic switch-local (offloads ~half the
  edge LAN load; also lets a hard MAC ban stay safe for the LAN), and the **edge router MAC-blocks Router 2's
  hardware WAN MAC** = reset failsafe (two locks: config + MAC). Subnet numbers illustrative — fleet auto-lands
  opposite the WAN (WAN-primary / LAN-auto-separate).
- **Pure-physical "super-safe" tier (PARKED, 2026-12-14):** switch between Win11 + Router 2 ONLY, Win11 on its
  own separate wire to the edge, Router 2 with NO wire to the edge → no MAC block needed (airgap by wiring,
  reset-proof by physics). Cost: a **2nd Ethernet adapter** on the Win11 (dual-homed) + the VirtualBox adapter
  setup to present the VMs on the private segment while they still reach the web through the host. Not worth it
  for the standard kit; pull out only for a paranoid/high-security site.

## JUST FINISHED (trail for a fresh Claude)
- **MAGIC CABINET — BRICK 1 MEASUREMENT RIG BUILT (2026-12-16, `df2d9b4`).** Known-input instrument to pin the
  stutter: generated `cabinet_test_clip.mp4` (ffmpeg; frame counter + flash&beep once/sec + motion ramp 0→70%),
  `brick1rig_hub.py` (sealed brick-6 pipe serving the measurement viewer), `brick1rig_viewer.html` (brick-6 decode/
  audio unchanged + per-frame drops/worst-gap, beeps-missed/silence, flash→beep drift ms, Download CSV). Clip
  visually verified (flash only on second boundary); JS node-checked; hub parses. **Delivered to Jim (clip attached +
  curl by SHA); his run on the VM is the proof.** Research first confirmed no good ready-made clip (Jellyfish=.mkv
  no markers; Drastic flash+beep=paid) → mint our own. NEXT = Jim runs it, sends CSV.
- **⭐ MAGIC CABINET — A/V SYNC PROVEN → FIRST PC-TO-PC VIDEO+AUDIO FEED (2026-12-16, `125c97b`, Jim: "This is
  huge. First pc to pc video/audio feed").** Audio got its own drop-to-live (`LEAD_MAX`=0.60 cap + flush scheduled
  `AudioBufferSourceNode`s to ~live when underrun/over-buffer), so it can't creep behind the video; both sit ~300 ms
  behind live. Viewer-only (`brick6_viewer.html`); hub + audio service unchanged. Live: locks to video, settles
  clean, runs long with no stutter. Known intermittent startup stutter parked (see PARKED; pcap root-caused to
  one-thread video/audio contention).
- **MAGIC CABINET — TWO FOLLOW-ON FIXES, both PROVEN (2026-12-16, Jim: "you fixed the audio problem, and the
  pause problem").** (1) *Listen dropped on a video burp* (`1a3e370`): browser main-thread freeze during a video
  catch-up stops reading the audio socket ~2 s → the old 2 s server send-timeout killed it. Fix = send-timeout
  2 s→10 s + the 🔊 Listen button auto-reconnects (`wantAudio` intent kept off the socket). pcap `big_fails.pcapng`:
  audio held one connection, 0 drops after. (2) *Receiver reset itself while the video was paused* (`0ad8eef`,
  video hub only): a static screen sends 0 bytes (the efficiency win), the viewer's 3 s stall-watchdog read that as
  dead and reopened every 3 s. Fix = producer sends a ~1 Hz heartbeat on static screens. **LANDMINE: a paused/static
  screen is SUPPOSED to send ~0 bytes — heartbeat it, don't let a silence-watchdog kill it.** Still open after both:
  the A/V **sync** drift (see NEXT).
- **MAGIC CABINET — AUDIO PROVEN (2026-12-16, live with Jim). The cabinet now carries picture + sound.**
  `cabinet_audio.py` = isolated service (`:8811`, WASAPI loopback → stdlib WS → viewer 🔊 Listen → Web Audio).
  First cut stalled after ~3 s (pcap: server stopped producing, browser window stayed open) — cause = a
  **blocking `stream.read()` on a WASAPI loopback stream stalls**; fix = the **callback API** (both sourced
  PyAudioWPatch examples use it) + **decoupled per-client senders that drop audio, never block capture**
  (Lookout design). Live: steady ~1.5 Mbps, no stall. Jim: *"flawless… you have destroyed the rdp
  experience."* WS framing unit-tested vs RFC 6455. Open doors: WebView2 viewer, brick 3b, brick 7 (input).
- **MAGIC CABINET — BRICK 6 SELF-HEALING MIRROR PROVEN (2026-12-16, live with Jim).** Brick 5 froze on heavy
  motion ("sticks hard, needs refresh"). A Wireshark capture ruled out the network (one healthy connection,
  viewer TCP window never shrank) → root cause = **unbounded app-level backlog** (producer out-produces viewer,
  nothing sheds the pile). Fix (`brick6_vm_hub.py` + `brick6_viewer.html`): producer **bounds each client's
  queue + resyncs a slow viewer with a keyframe** (drop-to-live, keyframe on demand); viewer **catches up to
  live, drops a wedged frame instead of head-of-line-freezing, auto-reopens a dead stream**. Live on Win10
  behind Router 2 + host: *"not a single stuck, almost seamless."* Honest: under heavy bursts it drops to a
  lower-fps **live** picture (skips), not full fidelity. **Naming fix: this rev is "brick 6"; the input
  back-channel is now "brick 7."** Open/optional: audio (WASAPI→Web Audio), the owned WebView2 viewer, brick 3b
  (DDA dirty-rects = CPU win + full-motion fidelity lever), tune CAP_FRAMES/MAXQ. pcap root-cause + brick 6 in
  `Magic Cabinet/BUILD_LOG.md`.
- **MAGIC CABINET — BRICK 5 CAPTURE PROVEN ON THE REAL VM (2026-12-16, live with Jim).** The one genuine
  hardware unknown — does DXGI Desktop Duplication bind a *virtual* VirtualBox display — is now **YES**:
  `dxcam.create()` + `grab()` → a real non-black 1280×720 frame on `TasterVM2` (the scary traceback was just a
  missing `cv2`; `pip install opencv-python` fixed it, cv2 does the JPEG encode now). `brick5_vm_hub.py`
  (brick 4b's pipe, capture swapped to real dxcam + coalescing) served the live mirror on `:8810` and 3 Edge
  viewers drew it (`connected ✓`, 61→206 KB/s, hall-of-mirrors). Capture→coalesce→SSE→buffered paint→N viewers
  proven on real VM content, loopback. NEXT = cross-machine (2nd browser at the VM LAN IP, firewall allow),
  then the owned WebView2 viewer + full-motion-over-LAN numbers.
- **MAGIC CABINET — MEASUREMENT SUITE + FULL ROADMAP + HONEST CORRECTIONS (2026-12-16, unattended).** On top
  of the pipe (below): measured the cost spectrum and spec'd the hardware path. **Real-world number: a video
  in a window on a static screen = ~5 Mbps (0.5% of a gig LAN) coalesced** — the honest operating cost;
  static = 0; full-screen worst case = 35 Mbps coalesced / 237 naive. **Findings:** JPEG *quality* is a weak
  lever (q25→q85 only 221→255 Mbps); **coalescing the moving region into one JPEG is the real lever (6.8×)**
  → hybrid rule (tile static, coalesce motion = RDP mixed-mode), and **DDA dirty-rects give the regions
  free**. **Honest DRM correction:** the OS blacks out premium DRM video at the capture layer (DDA/WGC), so
  "DRM included" was walked back to "everything the OS doesn't protect from capture" (nearly all real
  content; not Netflix-class). **Audio** documented (WASAPI loopback → Web Audio, A/V sync via the shared
  buffer). **Full roadmap in `Magic Cabinet/HARDWARE_BRICKS.md`:** brick 3b (DXcam/DXGI capture + DDA-rect
  coalescing), brick 5 (VM + WebView2 + airgap), brick 6 (input back-channel to ditch RDP). All sourced.
- **MAGIC CABINET — SOFTWARE PIPE CLOSED, BRICKS 2–4 BUILT + PROVEN (2026-12-16, unattended after Jim left
  for work).** Brick 2 = real SSE transport + per-tile PNG + first measured bytes (`brick2_hub.py` +
  `brick2_viewer.html`): ~0.86 Mbps/viewer light scene = 0.17% of a gig LAN. Brick 3 = real screen capture
  (Playwright) + honest full-motion cost (`brick3_capture_measure.py` + scenes): static = **0 Mbps**,
  full-motion worst case = **~240 Mbps @1080p30 JPEG = 24% of a gig LAN** (fits; ~30× a real codec but the
  free LAN makes it free). Brick 4 = the whole pipe end-to-end on real captured content with the brick-2
  viewer **reused verbatim** (`brick4_capture_hub.py`) — the frozen contract holds from fake producer to
  real capture. All headless-harness-proven (6–7 checks each). Index: `Magic Cabinet/README.md`; journal:
  `Magic Cabinet/BUILD_LOG.md`. **NEXT = hardware (Jim's bench), not design-risk:** brick 3b (swap
  `page.screenshot()` for **DXGI Desktop Duplication** → real 30–60 fps capture) + brick 5 (producer on a
  disposable Win11 VM, viewer = owned **WebView2** window = P25 `P25Display` pattern, ride the Shield 11
  airgap leg C, measure full-motion over the real LAN).
- **MAGIC CABINET — BRICK 1 BUILT + PROVEN (2026-12-16). Jim greenlit the build ("you are lead").** The
  viewer + a fake producer, one box, no network — `Magic Cabinet/brick1_viewer_demo.html` + build journal
  `Magic Cabinet/BUILD_LOG.md`. Headless Playwright harness, all 6 checks PASS: **dirty detection sends
  only ~4–6% of tiles/frame** (static UI never resent), stitch works, **buffer plays ~300 ms behind**,
  **fan-out to two viewers from the same bytes**, late-join keyframe repaints. It also **froze the wire-format
  contract** (grid config + tile packet + frameEnd + keyframe-on-join) that bricks 2–4 must honor — see
  BUILD_LOG. Finding logged: dirty-hash fidelity vs ghost slivers (fix = finer hash / dilate dirty set).
  **NEXT = brick 2:** split producer↔viewer across a real transport (stdlib SSE/WS hub) + measure real
  bytes/sec. (Full brick plan in BUILD_LOG.)
- **MAGIC CABINET VISION CAPTURED + FORK SETTLED (2026-12-16).** A long dream/brainstorm with Jim crystallized the video-over-Shield-11 idea into something bigger: the **magic cabinet pair** — a browser-like window on the disposable VM mirrored to an owned viewer on the Win10, shipping a cheap described pixel stream over the free LAN, played from behind a deep buffer. Universal (anything that reaches a screen, DRM included), because we own both ends and threw out the three walls (bandwidth → free gig LAN, compatibility → own the viewer, latency → indefinite buffer). Jim's call: **dumb-and-universal over clever-and-narrow** — the YouTube remux is demoted to a shelf optimization. Researched prior art (RBI = the closest twin, commercial + patented; RDP RemoteFX mixed-mode; video walls for one-to-many; the deep-buffer-trades-interactivity move is the uncommon/ours part). Captured whole in new doc **`Magic Cabinet.md`**; CLAUDE.md Current State + MAP updated; `Video Forwarding.md` reframed as the shelf. **Exploration only, nothing built.**
- **VIDEO-FORWARDING VISION CAPTURED (2026-12-16).** A long reasoning session with Jim on making big video playable on a Shield 11 Win10 box (plain RDP chokes — hardware limit). Captured whole in new doc **`Video Forwarding.md`** + CLAUDE.md Current State pointer: the remux-proxy architecture (VM repacks+relabels, Win10 WebView2 `<video>`+hls.js player, receiver's buffer smooths), the two relaxations (perfect-LAN kills ABR, no-latency kills real-time pressure), and the deep-dive prior art (**Invidious/Piped = this exact architecture already built**, yt-dlp, ffmpeg `-c copy`, hls.js/shaka, mitmproxy/MV3 browser-tap; DRM = hard wall). **Exploration only, nothing built.** Next move if Jim greenlights: the simplest-first POC below.
- **HOST-OPTIMIZATION walkthrough shipped as reference segment S·F (2026-12-16, commit `c5e8738`).** Live one-step-at-a-time loop on the Win11 host → folded the kept levers (Defender exclusion, host power/sleep, per-VM accel, Guest Additions) + 5 real screenshots into Section-Two **S·F "Tuning the host for speed."** Jim re-rendered + uploaded the Reference PDF to Drive. Native-VT-x / Page-Fusion ruled OUT (24H2 VBS UEFI-locked). Detail in `HISTORY.md`.
- **RDP CONNECTION-RELIABILITY TUNING → reference S·B after-install lane (2026-12-15).** Over 4 turns of sourced research (Microsoft docs; research gate) Jim set, on the Win11 **Pro avatar**: keep-alive + **Automatic reconnection = Enabled** (Connections) and the active-but-idle limit = **Disabled** (Session Time Limits); plus the **Win10-Home no-gpedit route** — Registry Editor `fClientDisableUDP=1` as the UDP-off fallback (Home can't host RDP, so it's client-only; all client knobs are in the Remote Desktop Connection GUI). His 3 shots cropped from one composite → `ref_img/rdp_connections_both_enabled.png` (**replaces** the retired keep-alive-only `rdp_keepalive_gpedit.png`), `rdp_idle_limit_disabled.png`, `rdp_udp_registry_home.png`; incorporated into **S·B's Post-Installation Optimization lane** with GUI instructions + the "why" (NAT idle-drop; host-side on the avatar not the Win10 box; Home = client-only). Self-contained HTML regenerated (25 imgs, 14.95 MB), committed, delivered via SendUserFile. **NEXT (Jim):** Edge-PDF → upload as a new version of the Drive Reference (id `19IMc…`). *(S·B's seal money-shot + Local Resources `.needshot`s still pending — Jim's to shoot.)*
- **BLANK → DEAD-END (blank or fictitious) GATEWAY (2026-12-15, commits `ce9f27c`+`014152e`):** Jim's NETGEAR WNR2000v5 won't accept a truly blank WAN gateway → he used a fictitious `.233`. Propagated "blank → blank/fictitious" across ALL current docs (reference, vetted Summary + device-roles, WAN-to-LAN explainer, combined guide, public site) + wired his config screenshot into the reference S·C step (`ref_img/router2_wan_fictitious_gateway.png`). Site pushed live. ✅ All 3 Edge-PDF'd + uploaded as new versions to Drive (Reference 19IMc / Summary 1yrey / guide 1ihv) — loop closed. S·C config screenshot now off the gap list.
- **SELF-HEAL pass (2026-12-15):** CLAUDE.md Current State was a session stale + claimed "10 files" on Drive (actually 4). Compressed the one Current State block lean (promoted the audit + `de0c0d4` lead, kept the live ACTIVE FRONT + open items + durable Shield 11 facts), fixed the Drive count to 4, evicted the completed 2026-12-14 reference-build + audit detail to `HISTORY.md` verbatim. Verified the diff = a single hunk (spine/MAP/REFERENCE untouched).
- **BROAD TRI-SURFACE AUDIT (2026-12-14 night → `de0c0d4`):** swept Drive + live site + repo vs the vetted System Summary. Public surfaces CLEAN. Jim consciously LEFT two cosmetics (mstsc-in-the-drawing = "nuisance"; "front-man" in the Reference/guide = "idc"). The one fix: scoped the endpoint-airgap ghost in the 3 Track-1 docs (Repurpose freeze → vetted doctrine; UDE/VISION → scoped as the standalone-kiosk self-airgap, distinct from Shield 11) + spine EXCEPTION note.
- **HARVEST BATCH CLOSED + REFERENCE RE-RENDERED (2026-12-14, Jim: "gone through them all, time to render").**
  All Drive loose files harvested; regenerated the deliverable via `make_html_reference.py` (S·PKT section +
  the MAC-block shot now folded in; 12 images, 6.67 MB) and handed Jim `Win10 System Technical Reference
  12-14b.html` to Edge-PDF → upload as a NEW VERSION of the existing Drive file (id `19IMc…`) so the link holds.
  **STILL OPEN (needs Jim):** the S·C tested-router name; the 10 remaining gap screenshots; then the "safe to
  weed" list.
- **Combined "Build it WITH your AI" guide — BUILT + DELIVERED (2026-12-14).** Jim: "These 2 need to be
  combined and updated." The two anchor guides merged into ONE separate companion (his AskUserQuestion pick) to
  the big reference: `graphics/build_with_your_ai.html` — self-contained HTML, house style, @media print for
  Edge→PDF, render-verified desktop + 390px phone. Track 1 = the conformant Repurpose playbook; **Track 2
  REBUILT on the current Shield 11 Kit** (fleet behind Router 2, airgap at Router 2 WAN, switch-offload,
  MAC-block, one-rule, WAN-to-LAN) pulled from the vetted `shield11_system_summary.html`. Delivered via
  SendUserFile (bridge not linked this session). **NEXT:** Jim Edge-PDFs it + uploads to Drive, then the 2
  source anchor-guide files are weedable (archive ≠ delete). Full detail in CLAUDE.md CURRENT STATE. Also
  flagged there: CLAUDE.md's own two-track *spine summary* still carries the OLD endpoint-airgap wording for
  Track 2 — Jim's call whether to correct the spine.
- **Canonical system drawing is now Jim's screenshot build** `Win10_RDP_Airgap_Diagram_2_router.jpg`
  ("Keeping Windows 10 PC's Running…") — switch-offload + MAC-block failsafe. Repo snapshot in `graphics/`;
  Jim holds the full-res master (hand-maintained, not code-generated), goes on Drive. My clean-line SVG
  `shield11_kit_diagram.html` is demoted to line-art alternate. CLAUDE.md CURRENT STATE + MAP updated.
- **Single-page explainer** `graphics/wan_lan_airgap_explainer.html` → "The No-Gateway Airgap and the
  WAN-to-LAN Rule.pdf" — the dead-end-gateway isolation + WAN-primary/LAN-auto-separate rule. Delivered to
  Jim; goes on Drive.
- Built a reusable house-style **Markdown→PDF renderer** `graphics/md_to_pdf.py` (python-markdown →
  house CSS → Playwright, Letter, subject-per-page, images resolve from repo root) — the repo had NO
  md→PDF pipeline, which is why past PDF regenerations couldn't be reproduced.
- Regenerated + replaced the anchor guide **`Have Your AI Read This First.pdf`** on Drive from the
  fixed source: Taster purged AND the stale §4c seal corrected to the mstsc-GUI method (no `.rdp`
  files, per the bible), bench note + RAM (5000 MB) aligned. Old PDF trashed; chart image verified in.
- Renamed the VM/product **Taster → Shield 11** across all current/public files (CLAUDE.md,
  FLIGHT PLAN, both anchor .md docs, the architecture-diagram source + its Drive PDF, the Build
  Guide title). "King's Taster" (the rasterize-downloads side idea) stays parked in the reasoning
  docs, out of the KISS debut. Build Guide PDF *insides* + the RDP v5 PDF still need Jim (no source / connector-locked).
- Confirmed the Drive deliverables folder is shared `reader / anyone / anyoneWithLink`
  (verified 2026-12-13) — the download buttons resolve for anyone. Was an open item; closed.
- Built this FLIGHT PLAN.md and wired it in: ORIENT-FIRST + the resume paste-prompt now
  read it first, and the SELF-HEAL PROTOCOL now says keep it fed automatically.
- Shipped the self-healing CLAUDE.md regime: lean front door + HISTORY.md (zero-loss
  archive) + resume paste-prompt (commit `26dab0d`).
- Agreed the move-queue fix: an auto-maintained flight plan, written ahead of the work,
  fed by Claude at each breakpoint (not on Jim's trigger — his timing is lousy, his words).
