# FLIGHT PLAN — the move-queue

**⛔ NEW PATH 2026-12-19 — MP4 / H.264, NOT WEBM. See `MP4 Plan.md` (and the top of CLAUDE.md's Current State).** The whole WebM/Magic-Cabinet relay move-queue below (v8–v12) is **PARKED / superseded** — do NOT pick up WebM relay work from it. The live next move is: **Jim records two MP4/H.264 clips (A, B) in Edge with `Downloads\MP4 Test Recorder\Record MP4 Test Clip.html` → sends them → Claude dissects them (fragmented? real header duration? do two `-c copy` concat losslessly into one clean file?).** That result decides the design. Everything under this banner is history until migrated to `HISTORY.md`.

---

**What this is:** the running to-do list, written DOWN and AHEAD of the work, so a compaction can't
erase it. Commits save what got *finished*; this file saves what was *about to happen next, and why*.

**The rule — keep this fed automatically, without being asked:**
- Before starting a new chunk of work, write the next moves here FIRST (ahead of doing them).
- Strike a move the moment it's done; drop it into JUST FINISHED.
- On resume, READ THIS FILE before working.
- Keep it rough and current over tidy and stale. **Lean beats complete** — superseded moves go to
  `HISTORY.md`, not here. (Stripped to the current plan 2026-12-18; the old 53 KB of dead delivery
  branches is snapshotted at the top of `HISTORY.md`.)

---

## 🔴 ACTIVE NOW — Magic Cabinet v10 (basic split/buffer/rejoin; the v8 tag-team text below is SUPERSEDED)

**Where it stands:** v9.2 got Jim past the single-frame-on-Edge (autoplay gate → viewer tap-to-start, KEEP it).
Then v9.2 FROZE at 0:30 on the box. Cause = MY sliding-window bias: v9 relay keeps a 30 s window AND starts the
viewer at the oldest cluster, so the reader rides the purge edge and they collide at 0:30. Jim: that's my bug,
not his design. **v10 DROPS the window entirely.** (Full cause + design in CLAUDE.md CURRENT STATE — read it.)

**v10 directive (Jim, 22:37+22:40): "super basic signal splitting, buffering, and rejoining," test video UNDER
5 min "so you get start and restart."**

**v10 move-queue (do IN ORDER; prove before box):**
1. [ ] Write `Magic Cabinet/v10/System Files/relay_server.py` — BASIC: per-generation ordered piece list;
   POST /start = new gen + clear; POST /chunk?seq = append; POST /done = end feed; GET /feed = header(piece0) +
   all pieces in order + live-forward, ends on gen-change/done. **NO window, NO cluster index, NO resync jump.**
   RAM bounded by one <5 min video, cleared on /start. Reuse v9.2 recorder.html + viewer.html (tap-to-start) unchanged.
2. [ ] Sandbox proof — a 5-MINUTE run with a <5 min video (vid2m.webm, 120 s) that PLAYS → ENDS → RESTARTS,
   viewer resuming each cycle, decodedFrames climbing, NO freeze, ≥2 generations. Harness at `/home/claude/mc_v9_audit/e2e/`
   (rebuild if gone: clip.webm 60s → loop to vid2m.webm 120s → slice to ~1 s ordered byte-pieces → feed 1× via /start,/chunk,
   blank ~8 s, /start again; headless Chromium + autoplay flag; log currentTime+webkitDecodedFrameCount /10 s).
3. [ ] Only after PASS: package `Magic Cabinet v10\` (one .bat + System Files/ = relay_server.py, recorder.html, viewer.html),
   deliver to Downloads via bridge, bump version tells to v10, commit, update CLAUDE.md status to "v10 proven, Jim box-testing".
4. [ ] Jim runs v10 on the box → confirm 5 min, start+restart, no freeze.

**Guardrails (my bias leaks here every time):** judge v10 on never-stall + buffer-huge, NEVER on RAM-tightness or
"live"/low-latency. If I reach for a sliding window / cluster-join / "efficient" purge again, that's the bias — STOP.
Bring any design choice to Jim as a question first; don't silently resolve it in code. Test the ENTIRE thing to 5 min.

---

## ⚪ SUPERSEDED CONTEXT — Magic Cabinet, Browser Recorder v8 (tag-team; kept for background only)

**The one mechanism (locked by Jim — a CONCURRENT PIPELINE; full text + laws in CLAUDE.md, recite before any build):**
the browser plays the video and streams its a/v output; **tag-team recorders** slice that stream into finished
pieces IN REAL TIME (two alternating so capture never gaps); the pieces fill a **deep buffer** (banked so the
reassembler is never time-stressed); the **reassembler** stitches them in order (shared header + pieces) into
ONE continuous webm; that single webm is **broadcast across the LAN**; the Win10 plays it as one file to
end-of-file. **Every stage runs at once — the Win10 plays the HEAD while the recorders capture the TAIL; you
NEVER wait for the whole video.** Canonical picture: `Magic Cabinet/CANONICAL_PIPELINE.png`. NOT a queue of
files swapped back-to-back, NOT MSE, NOT a raw live feed.

**Proven so far — the foundation v8 wires together:**
- Rung 1 — record a browser tab (video + audio) to a `.webm` on the box. ✅ PROVEN on Jim's box (v3/v5).
- Rung 2 — replay on the same VM. ✅ PROVEN.
- Rung 3 — play a FINISHED `.webm` on another LAN machine, straight through. ✅ PROVEN on Jim's box (v5).
- Cut → relay → reassemble, byte-transparent. ✅ SANDBOX-PROVEN this session (`cabinet_test/`): `slicer.py`
  cuts a webm at cluster boundaries into `header.bin` + 60 headerless pieces; `send_pieces.py` length-frames
  them and pushes them through the byte-relay `relay.py` (append-only, reads `BUF[i]` by index, never
  rescans); `recv_pieces.py` strips the frames and reassembles. All four sha256 identical (`2e477a18…`). A
  piece alone = undecodable; header + piece = vp8+opus.

**✅ THE RECORD→CUT SEAM — SETTLED by Jim 2026-12-18 (was the one open decision):** the finished pieces are
produced by **tag-team recorders slicing the PLAYING stream in real time** — two recorders alternating so
capture never gaps and finished pieces march out continuously WHILE the video still plays. It is NOT
"record the whole file, then cut it" (that sequential misread is THE recurring trap — see CLAUDE.md's
locked mechanism). So v8 = the sandbox-proven slicer/relay/reassembler as the sealed middle, wrapped by the
real-time tag-team recorder front end + the deep buffer, all running concurrently. (`MediaRecorder` with a
short `timeslice` already emits ordered webm chunks live — that's the raw material the tag-team front end is
built from; settle the exact alternation/handoff in code, but the model is fixed.)

**✅ v9 BUILT + SELF-TESTED + DELIVERED (2026-12-18 night) to `C:\Users\dc958\Downloads\Magic Cabinet v9\`. NEXT = agent audit (Jim's plan) → Jim's box run.** Clean-from-scratch `Magic Cabinet/v9/` (one `.bat` + System Files: relay_server.py/recorder.html/viewer.html; no dead v8 code). Both suites pass: `v9/test_v9.py` (relay: bounded RAM/purge, header pinned, start-viewer byte-identical, restart ends feed, mid-join=header+live-edge) + `v9/test_viewer_playback.py` (real browser MediaRecorder→relay→plain `<video>` played hands-free with the autoplay flag). All 5 questions answered + built to (continuous broadcast; ONE viewer, drop=restart-via-RDP; 30s rolling window, flat RAM; viewer bare `<video>`, nothing to click, auto-reconnect; clean package, old folders listed for Jim).
- **v8 flaw (relay_server.py only):** `Bank.chunks` is an unbounded dict that keeps every piece from seq 0 and never evicts; `serve_feed` starts every connection at piece 0. So it's a growing LOG, not a buffer → **refresh replays from the start, RAM grows forever.** A buffer is bounded + self-purging by definition (size IS the purge: 22s into a 20s buffer → holds secs 2–22).
- **GOOD PARTS STAY (do not touch):** `recorder.html` (ONE continuous MediaRecorder slicing the live encoder output — no .webm file ever formed; piece 0 = header; video+audio interleaved in the same bytes) + `viewer.html` (plain `<video src="/feed">`).
- **v9 = relay-only rewrite, from scratch, clean `Magic Cabinet/v9/`:** pin piece 0 (header) forever; fixed **sliding window** (~30s) of recent pieces, drop older → bounded RAM; serve **header + live-edge window**, never from piece 0; **refresh rejoins live**. Win10 = dumb one-way receiver (can't request/seek/replay); adjustments happen over **RDP on the VM** (RDP = control, Magic Cabinet = view). Then **an agent audits it** (Jim's plan).
- **Canonical doc:** `Magic Cabinet/Theory_of_Operation.html` (+ Jim's Downloads). Diagrams in Downloads: `Magic_Cabinet_Canonical.png`, `Magic_Cabinet_Flow_v2.png`.

**⭐ THE 5-QUESTION BRIDGE — ask Jim, get answers, THEN code (recs given):**
1. **Midstream join:** TEST plain `<video>` headless first (does it play header + high-timecode window, or stall?). Complexity ceiling is Jim's call — do NOT silently go to MSE/timecode-rebase; bring the test result back.
2. **Window width + start:** rec 30s window, viewer starts at the OLDEST piece (plays 30s behind at 1x, stays 30s behind).
3. **Viewers + slow handling:** rec support several; a viewer that falls off the window is dropped → rejoins live.
4. **Video change:** rec continuous recorder (change video in the tab via RDP; header never changes; no re-handshake).
5. **Cleanup + package:** rec fresh clean `Magic Cabinet/v9/` (one `.bat` + `System Files`); LIST old version folders for Jim to delete, don't delete his files.

**BEHAVIORAL RULE (Jim nailed me on it this session):** surface open design questions AS QUESTIONS to Jim before writing code — never resolve design silently in the build. Test the REAL scenario (continuous + refresh + RAM + midstream join), not a toy clip. One "stop" = halt immediately.

**Superseded delivery approaches are in `HISTORY.md` — do NOT reopen them:** v6 segment-loop, v7/MSE,
two-player handoff, SSE pixel-path + the brick pipeline, gated relay, live_webm/ffmpeg-remux. The locked
mechanism replaces all of them.

---

## OTHER OPEN THREADS (separate from Magic Cabinet — not displaced by it)

1. **THE MASTER FILE — System Technical Reference** (`graphics/win10_technical_reference.html` →
   `graphics/render_ref.py`). Body written + vetted (32pp). **Open:** (a) Jim to NAME the kit's tested router
   for the S·C "Use a verified router" box; (b) the ~9 gap screenshots (Jim shoots them in batches — HOLD
   wiring-in/re-render until he confirms a batch); (c) then re-render → Drive upload → produce the final
   "Drive files safe to weed" list.
2. **Multi-seat proof (parked, needs Jim's hands):** boot `Shield11-2` (the VirtualBox linked clone of the
   golden Shield 11 on the HP), confirm its own IP, RDP into it from a 2nd Win10 → prove two simultaneous
   seats. Then add the "2 seats PROVEN" receipt to the combined `Build It With Your AI` guide.
3. **Drive follow-ups for Jim:** (a) delete the old connector-locked `RDP Compatibility Settings v5.pdf`
   (v6 is up). (b) `Shield 11 - Build Guide v0.1.pdf` interior needs Jim's source file.

---

## PARKED / LATER (not next, don't lose)

- **Pressure-test the reverse-RDP seal** (redirection-off) against a *popped* Shield 11 VM attacking back
  down the session at the Win10 client — is the seal the whole wall or just the easy 80%? Resolve before
  it ships to a crew.
- **The 2-router "Shield 11 kit" as a product** — pre-configured group kit sized by the host's seat count;
  the customer supplies one static WAN IP; airgap manufactured at the bench. Bench-check a candidate router
  keeps its WAN up + forwards with a static IP and a dead-end gateway before any claim. (Full notes in
  HISTORY / CLAUDE.md Current State.)
- **Pure-physical "super-safe" tier** — switch between Win11 + Router 2 only, Win11 dual-homed on its own
  wire to the edge, no wire from Router 2 to the edge (airgap by wiring). Needs a 2nd NIC on the Win11; pull
  out only for a paranoid/high-security site.

---

## JUST FINISHED (trail for a fresh Claude)
- **2026-12-18 — orientation fix.** Re-gated CLAUDE.md's ORIENT block on the *compaction summary's presence*
  (not "session start"), forbade answering the pending message before running the path, made "open FLIGHT
  PLAN.md" a numbered step. Stripped this file to the current plan; snapshotted the old 53 KB to HISTORY.
- **2026-12-18 — verified the cut→relay→reassemble chain myself** (sha256 all `2e477a18…`) and traced the
  three proven modules in `cabinet_test/`.
