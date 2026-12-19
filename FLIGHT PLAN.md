# FLIGHT PLAN — the move-queue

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

## ⭐ ACTIVE THREAD — Magic Cabinet, Browser Recorder v8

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

**✅ v8 BUILT + SANDBOX-TESTED + DELIVERED (2026-12-18) — awaiting Jim's box run.** Source in repo `Magic Cabinet/v8/`
(+ delivered to `C:\Users\dc958\Downloads\Magic Cabinet v8\`). One obvious `.bat` + `System Files/`
(`relay_server.py` = live reassembler + prime/hold-back deep buffer; `recorder.html` = ONE continuous
MediaRecorder, 1s timeslice, ordered live POST; `viewer.html` = plain `<video src="/feed">`). **Both self-tests
PASS** (`test_datapath.py`, `test_recorder.py` in that folder): (A) live producer→`/feed` = **byte-identical**
(sha `2e477a18…`), deep buffer primes; (B) a real continuous MediaRecorder with audio → server → `/feed` =
ONE valid continuous webm, **vp8+opus, zero decode errors** (one timeline → audio intact).
**Jim's box run (the only unproven step):** on the VM run the `.bat` → recorder opens on localhost → play a
video in another tab → Start the cabinet → pick that tab + Share tab audio; on the Win10 open the printed
`http://<vm-ip>:8830/` → Watch. The two live-only pieces: the getDisplayMedia tab-pick, and a plain `<video>`
playing the growing feed progressively (real-HW confirm, not a doubt — ffmpeg decoded it clean).
Deep-buffer knobs: `MC_PRIME` (default 20s), `MC_HOLD` (default 10s). **Tag-team second recorder = resilience
overlap, NOT yet built** — core correctness comes from the single continuous timeline; add the overlap only if
a recorder stall shows in the field.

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
