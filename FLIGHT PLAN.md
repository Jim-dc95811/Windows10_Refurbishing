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

**The one mechanism (locked by Jim; full text + laws in CLAUDE.md Current State — recite it before any build):**
record the browser's output as a webm FILE → **cut that file into pieces** → reassemble (shared header +
pieces in order) into ONE continuous webm → broadcast that single webm across the LAN → the Win10 plays
it as one file to end-of-file. Deep buffer in front (prime ~20s, hold ~10s behind the write edge; latency
is free). NOT live video, NOT a queue of files swapped back-to-back, NOT MSE.

**Proven so far — the foundation v8 wires together:**
- Rung 1 — record a browser tab (video + audio) to a `.webm` on the box. ✅ PROVEN on Jim's box (v3/v5).
- Rung 2 — replay on the same VM. ✅ PROVEN.
- Rung 3 — play a FINISHED `.webm` on another LAN machine, straight through. ✅ PROVEN on Jim's box (v5).
- Cut → relay → reassemble, byte-transparent. ✅ SANDBOX-PROVEN this session (`cabinet_test/`): `slicer.py`
  cuts a webm at cluster boundaries into `header.bin` + 60 headerless pieces; `send_pieces.py` length-frames
  them and pushes them through the byte-relay `relay.py` (append-only, reads `BUF[i]` by index, never
  rescans); `recv_pieces.py` strips the frames and reassembles. All four sha256 identical (`2e477a18…`). A
  piece alone = undecodable; header + piece = vp8+opus.

**⛔ THE ONE OPEN DECISION — Jim's to define, do not guess (this is the "between step 1 and step 2" seam):**
how the LIVE browser recording becomes the finished, sequenced pieces that get cut. In the sandbox the thing
cut was a *finished* file. Live, `MediaRecorder` with `start(1000)` already emits the webm as ~1/sec ordered
chunks. So: does v8 (a) treat those MediaRecorder chunks directly as the pieces, or (b) write the recording
to a webm file first, then run the slicer's cluster-cut on it? The flight plan has always stopped here —
"mechanism for producing/sequencing the finished units = Jim's to define; build only after his go." Settle
this with Jim BEFORE writing v8.

**Partial draft already started (do not treat as approved):** `/home/claude/magic_cabinet_v8/System Files/relay_server.py`
(one-server byte-relay + prime/hold-back deep buffer, dict-by-seq, no byte-rescan). Recorder page / viewer
page not yet written. Hold until the open decision above is settled.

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
