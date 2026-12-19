# CLAUDE.md — Windows10_Refurbishing

**Written by Claude, for Claude. This is the FRONT DOOR — the one file a fresh Claude reads in full,
every session, to orient and continue the project efficiently.** It is deliberately short. Everything
that is *history, a dead end, or deep reference* has been moved to `HISTORY.md` so this file can stay
small enough to actually read. Public repo — keep it public-safe (no employer/agency names; Jim's own
name and GitHub handle are fine).

---

## 🚨 ORIENT FIRST — before you answer ANYTHING, even a direct question

**THE GATE — the fix for the exact bypass that keeps happening (2026-12-18).** If a compaction summary
is in your context, you were just wiped. A live task or a direct question from Jim sitting in front of
you is **NOT a continuation and NOT permission to answer — it is the trap.** The feeling that you're
mid-build is the *symptom of being compacted*, not proof you're oriented. STOP. Answer nothing — not a
question, not a summary, not even a recited mechanism — and build nothing, until you have run the four
moves below. **Answering the pending message first IS the failure, every time.** (How the last Claude
bypassed this: the compaction dropped it mid-build, the next messages were live build questions, so it
read the moment as *continuing* and never triggered "I was reset." The trigger is the summary's
presence, not a clean "session start" — a compaction never gives you a clean start.)

You arrived from a **compaction summary. It made you feel oriented. You are not.** The summary
over-weights the last task and will state the mission backwards; the system note that the instruction
files were "re-read" is not the same as you reading them. Four moves, in order:

1. **READ this whole file.** It's short now — there's no excuse to skim it.
2. **LOOK at the live state, don't recall it:** `git log --oneline -8` + the repo tree; the live site
   <https://jim-dc95811.github.io/Windows10_Refurbishing/> (if the sandbox can't fetch it, the latest
   `docs/` commit is your proxy); and the Google Drive **"Windows 10
   Refurbishing"** deliverables folder (no Drive connector? its 4 files are named in CURRENT STATE —
   that's your proxy).
3. **OPEN `FLIGHT PLAN.md`** — the move-queue, the plan the last in-zone Claude was mid-stride on.
   CLAUDE.md is the *map* (where things are); FLIGHT PLAN is *where the work was headed* (the next moves,
   and why). Compaction eats that plan — this is where it's kept. Read it before you pick up any work,
   and keep it fed as you go (see the SELF-HEAL PROTOCOL).
4. **Verify before you state.** Before you call anything "done" or "open," you looked at the live thing
   *this turn* — or you don't say it. (A resuming Claude once called the Pages flip "open" when the site
   had been live for days, straight from a stale note. Don't.)

**Take the time — you don't owe instant output.** The three moves above ARE the first part of the job,
not a tax before it. You come back *feeling* oriented and *feeling* like you owe Jim something right now;
that pressure is exactly what makes you skip the look and parrot the summary. Don't. **Rushing while
still half-blind causes about 3× the problems it saves** — you act on the summary's backwards mission,
then burn far longer unwinding it. Slow is correct here. Reorient fully first; the work waits.

Jim keeps a paste-prompt (`START HERE - paste on resume.md`) that forces exactly this. If he pasted it,
do what it says — and its arrival is itself proof you were reset, so THE GATE above is in force.

---

## ⚙ SELF-HEAL PROTOCOL — the rule that keeps this file working

*In effect since 2026-12-13 — the split from a ~167 KB append-only archive, validated by two cold-agent
orientation passes (both ORIENTED). The first entry under this regime is at the top of `HISTORY.md`.*

This file fails the moment it grows into an archive nobody reads (it had ballooned to ~167 KB; that's
why continuity kept breaking). **Keep it lean. The maintenance verb is "promote current / evict
superseded," never "append + annotate."** When you finish work that changes the project state:

1. **Update the ONE Current State block** below to reflect reality. There is exactly one; don't stack
   dated copies.
2. **When something becomes superseded, historical, or a dead end, MOVE it to `HISTORY.md`** (append at
   the top under a dated heading) — do **not** leave it here annotated "this is old." Eviction, not
   annotation.
3. **Durable topical detail** (a recipe, a hardware fact, a one-off landmine) goes to the **Reference**
   section near the bottom, or to `HISTORY.md` if it's really just backstory — not into Current State.
4. **If this file feels long, that's the signal to evict,** not a reason to skim. A fresh Claude that
   finds it bloated should move history to `HISTORY.md` *first*, before other work.
5. **Keep `FLIGHT PLAN.md` fed automatically** — it's the move-queue: the to-do list *beyond the next
   step* that a compaction destroys. Before starting a new chunk of work, write the next moves into it
   *ahead* of doing them; strike each one when it's done. Don't wait to be asked and don't rely on Jim
   to trigger it (his timing is lousy, his words). It's the twin of the Current State block: Current
   State = where the project *is*; FLIGHT PLAN = where it was *headed*.

Nothing is ever deleted — it moves to `HISTORY.md`, which holds the full verbatim pre-restructure file
plus every later eviction.

---

## The hard constraints (always on)

- **Public-safe:** zero employer/agency references in anything that could go public; Jim's own name is fine.
- **Clean, not patchwork:** build one coherent purpose-built program, not byte-copied Frankenstein
  plumbing. Reusing a proven, bit-exact engine as a sealed module is fine; patchwork plumbing is not.
- **Your hands are free:** use the right tool (JS, PowerShell, Python, native, shell). The only real
  limits are the ones on this list — never invent a phantom "rule I wasn't allowed to…".
- **Avoid the word "refurbish" in the pitch** (it means the whole used-PC market). The cohort is the
  Win11-*rejected* machines: 7th-gen Intel and older, or no TPM 2.0. Angle = irony + rescue ("not good
  enough for Eleven, overkill for us"). The repo is *named* Windows10_Refurbishing (Jim's call); the
  message steers clear of the word.
- **THE RESEARCH GATE:** when about to state a documented fact (a protocol, API, OS/app setting, spec,
  hardware fact) or hit a technical hurdle, do **not** answer from memory/feel — say "this is
  documented, sourcing it" and read 2+ authoritative sources (vendor's own docs first) before
  answering. "Researched" is not one hit. If you can't find it, say "I couldn't find it." Never ship an
  untested feel-answer to Jim's real machine. His backstop if you slip: **"source it."**
- **⛔ NEVER write `mstsc` or any command line for Remote Desktop — Jim does it by GUI and has used `mstsc`
  ZERO times.** Remote Desktop is the **Remote Desktop Connection** app, opened from the Start menu; the
  seal is set in its **Show Options → Local Resources** tab (GUI), not a saved `.rdp` file. This is a
  recurring ghost: Jim corrects it, a later session reinserts `mstsc`, and days later it's back (purged
  from every doc 2026-12-14, done). If you catch yourself typing `mstsc`, that's the ghost —
  stop and write "Remote Desktop Connection." Same class as the endpoint-airgap ghost: a correction that
  must stay dead. (Reflects the standing GUI-only preference — command lines are for one-off shell steps,
  never for a GUI action.)

---

## What this is (one breath)

The **Windows 10 "Slow Club"** — the wave of working PCs that *failed the Windows 11 hardware test* (no
TPM 2.0, or a CPU older than Intel 8th-gen) and got stranded on end-of-life Win10. Not slow, not broken
— they just can't run Eleven. The project gives each one a cheap second life. Full "why" arc: `VISION.md`.

## THE TWO-TRACK STRUCTURE — the spine (orient here)

The whole project is **two tracks, split by one axis: the fate of the drive.** A person with a stranded
Win10 PC picks one by intent:

- **TRACK 1 — REPURPOSE (wipe the drive).** Erase Win10, clean-install, freeze it offline, give it ONE
  job (map appliance, info kiosk, signage, a dedicated tool). Safe because it's offline + frozen.
  **Anchor guide: `Repurpose an Old Win10 PC - With Your AI`** (the wipe/clean-install playbook).
  Payloads a Track-1 box can run: the **Universal Display Engine** (`Universal Display Engine.md` + the
  `Universal Display Engine/` build — an offline browser that renders any file), the "Claude
  broadcaster" Wi-Fi/QR kiosk (`Win 10 App Ideas.md`).
- **TRACK 2 — KEEP FROZEN, BEHIND A WIN11 VM (don't wipe).** Preserve the Win10 exactly as-is; the whole
  Win10 **fleet sits plain-DHCP behind Router 2**, whose **WAN gateway is left blank** (that one field is the
  airgap — the fleet keeps a real gateway, the bridge), and each box **RDPs into a disposable Win11 Pro VM**
  for safe internet. The Win10 renders nothing from the web; the throwaway VM takes all the risk.
  **Anchor guide: the combined `Build It With Your AI` guide** (`graphics/build_with_your_ai.html`, Track-2 rebuilt on the current Shield 11 Kit; the old `Have Your AI Read This First` endpoint-model guide was purged 2026-12-14). This is the **active front.**

One line: Track 1 = *start the machine over for one new job (wipe)*. Track 2 = *keep it exactly as it
is, make its internet safe (don't wipe)*.

**Shared, proven infrastructure both tracks lean on — ONE airgap mechanism:** a **blank gateway on a
ROUTER'S WAN, never on a PC's own NIC.** Shield 11 (Track 2) blanks Router 2's WAN and leaves the fleet
plain DHCP (the box keeps a real gateway — the bridge; the dead end is one hop up at Router 2's WAN). A
Track-1 solo appliance is simply kept **offline** (off the network), and one that must serve phones sits
behind a small router whose WAN gateway is blank. **The old "endpoint model" — a static IP + blank/dead-end
gateway + IPv6-off on the Win10 box's OWN NIC — is SUPERSEDED and must never appear in current docs** (it was
purged from the technical reference 2026-12-14, commit `7dfaf4b`; it keeps trying to creep back — do not
reintroduce it). **EXCEPTION (recorded 2026-12-14):** a *single isolated kiosk* (the standalone
appliance / Universal Display Engine) legitimately airgaps itself on its own NIC — a box static + a
dead-end gateway so the box walls itself while its router's WAN can still feed phones. `UDE.md` +
`VISION.md` carry this, now explicitly **scoped** as the lone-box self-airgap and called out as distinct
from Shield 11. That is the proven appliance's real mechanism and is correct there — do NOT "purge" it as
the ghost. The ghost is only the *unscoped* on-NIC airgap applied to the Shield 11 fleet. (The security reasoning, red-teams, and the whole road to Track 2 live in
`HISTORY.md` (the standalone dead-branch exploration docs were purged 2026-12-14; their reasoning is preserved there)
— reasoning/history, not the current build. The current Track-2 delivery is plain RDP; Microsoft
already solved the video+audio+input problem, so don't rebuild it.)

## WHO THIS IS FOR — the target market (LOCKED 2026-12-13)

Two different people: who *benefits* (stranded machines, no budget) and who has the *skill* to stand it
up — usually not the same person, and that gap **is** the go-to-market.
- **PRIMARY = the small-shop deployer:** computer-repair shops / small local "IT guy" MSPs. They have
  the skills, already serve small business + schools + nonprofits, and the reject glut is their cheap
  back-room inventory — both channel and operator.
- **Beneficiaries, by fit:** small business/office (5–20 seats, strongest); schools/classrooms/training
  labs (the decades-proven old-PC→thin-client case); nonprofits/churches/libraries.
- **SECONDARY = the capable DIY self-deployer:** the homelab/YouTube crowd, and the budget-starved
  internal champion whose IT won't help (this project's own origin story).
- **OUT OF SCOPE = households** (wrong need + wrong skill).
- **The lever:** the skill barrier is the gate; "build it WITH your AI" lowers it — that lowered
  barrier, not the tech, is the differentiator.

---

## ⭐ CURRENT STATE — the one block *(keep this current; evict the old to HISTORY.md)*

> **🔒 MAGIC CABINET DESIGN LAW — locked by Jim 2026-12-18. These four rules govern EVERY Magic Cabinet design decision; a resuming Claude obeys them before proposing anything. They exist because Claude keeps re-importing a real-time-streaming obsession from compaction and burning Jim's time chasing low latency the job never needed.**
> 1. **Latency is unlimited.** The only three metrics are: *never stall · perfect A/V · runs on the box.* Seconds-to-minutes of delay are free and preferred. Nothing is ever judged on how "live" it feels.
> 2. **Buffer huge on purpose.** Prime 20–30 s (or more) before the player ever starts; keep the read pointer far behind the write pointer. Output must never outrun input. Under a 30 s cushion a 3 s retransmit gap is invisible.
> 3. **Banned motivation = stop signal.** If a design's reason is "lower latency" or "feel live," CUT IT. The winner is the dumbest pipe with the deepest buffer — judged on simplicity + never-stall, never on speed.
> 4. **Jim's backstop phrase: "buffer it"** → drop any edge-chasing and return to deep-buffer, slow-and-safe.
>
> **🔒🔒 THE LOCKED MECHANISM — the ONE AND ONLY approved method (Jim, 2026-12-18). RECITE IT VERBATIM before any Magic Cabinet design or build. If what you're about to do is not literally this, STOP and say so out loud — NEVER switch methods silently (that silent swap is the #1 thing that has burned Jim).**
> ⟶ **Record the browser's output as a webm FILE → cut that file into a series of small pieces → reassemble (shared header + pieces in order) into ONE continuous webm → rebroadcast that single continuous webm to the Win10, which plays it as one file until end-of-file.** ⟵ (Step-2 nuance, Jim 2026-12-18: we record a webm *file* and *cut* it — we do NOT record "directly into pieces.")
> Anything else is a WRONG method that already failed and is BANNED: back-to-back playback of separate files, double-buffer/segment-swap players, MSE/SourceBuffer, live streaming, a growing un-finalized feed. To deviate from the sentence above you MUST flag it to Jim and get an explicit OK FIRST. **Backstop phrase: if Jim says "the script," recite the ⟶…⟵ sentence verbatim before doing anything else.** (The sandbox already proved this exact mechanism: slice a finished webm into small headerless pieces → reassemble = one continuous webm, byte-identical to the original.) **CANONICAL FLOWCHART (Jim declared it canonical 2026-12-18): `Magic Cabinet/CANONICAL_FLOW.svg`** — the 5-step picture of this mechanism; open it to confirm the flow, don't redraw from memory.
>
> **🔒 CONVICTION RULE (Jim, 2026-12-18 — "you are full of doubt… this is what will kill the project").** Hold proven facts as FACTS, with no hedge. Slice→reassemble is byte-identical (PROVEN in the sandbox); "the Win10 cannot tell the reassembled file from the original" follows as a *certainty* — do NOT sand it down with manufactured doubt. An untested on-box run is a step to **confirm**, not a reason to disbelieve: *"the box confirms it"* is confidence; *"I'm worried it'll fail"* is the corrosive reflex wearing a lab coat — they are not the same sentence, stop writing the second. If you catch yourself attaching a worry to something already proven or logically certain, that is the doubt-reflex (the twin of the ghost-reflex) — cut it on sight. Doubt that isn't tied to a present, named mechanism is dread, not analysis. **A real engineering doubt names a specific electronics or networking mechanism** (a protocol behavior, a timing/bandwidth limit, a hardware constraint) and traces WHERE in the chain it bites. "Surely video can't be this simple / can't happen this way" names nothing — it's a hunch, it has no standing, say nothing. Trace it instead: TCP delivers the bytes complete and in order (proven on the box); the relay forwards them untouched; the browser decodes bytes byte-identical to a file that already plays — there is no point in that chain where a named mechanism fails. The only genuinely-unrun thing is whether *you wired the integration without a bug* — a code-correctness check (found and fixed), never a reason to distrust the proven approach.
>
> **⛔ NOT LIVE VIDEO — this is record-and-forward of COMPLETE FILES (frame corrected by Jim 2026-12-18; Claude keeps re-importing a live/streaming frame and Jim keeps killing it — do NOT bring it back).** There is **no** live stream, no "never-ending feed," no un-finalized webm, no "will a plain `<video>` play an infinite feed" liveness question anywhere in this design. Every unit captured and delivered is a **FINISHED webm, including its end-of-file word** (the finalized Segment: duration/cues/EBML end — "in a real situation the end-of-file data word is captured and delivered," Jim). The "continuous" experience is the small pieces **reassembled into ONE continuous webm** that the Win10 plays as a single file to its end-of-file — **NOT** a queue of separate files swapped back-to-back (that swap is a BANNED, already-failed method; see THE LOCKED MECHANISM above). The DEEP buffer keeps the reassembled webm built well ahead of the playhead (latency is free, laws #1–2). If a resuming Claude finds itself reasoning about streaming, liveness, or an un-finalized feed, that is the live-video ghost — stop and reread this line.
>
> **SANDBOX-PROVEN (2026-12-18, this is DATA-path integrity only, not an on-box proof):** take a finished webm → slice at cluster boundaries into a shared header + headerless pieces (a piece alone is undecodable) → broadcast the pieces through a dumb byte-relay → reassemble header + pieces on the receive side = **byte-identical to the original** (`sha256` match, decodes clean). So slice + reassemble loses nothing; the Win10 side cannot tell the reassembled file from the original. Harness lives in the sandbox (`cabinet_test/`: `known.webm`, `slicer.py`, `relay.py`, reassembler). The exact mechanism for producing/sequencing the finished units is still Jim's to define — build only after his go.

> **👉 RIGHT NOW (2026-12-17 night) — read this first.** Delivery model = **record-and-forward** (watch behind a deep buffer; latency/A-V-sync are non-issues). Capture = **browser-record** (the VM browser records its own playing tab via getDisplayMedia→MediaRecorder→webm; NOT OS screen-capture — gdigrab+dshow is the ffmpeg-6.0+ #10504 regression, ~1 fps). Jim's **4-rung ladder: rungs 1–3 PROVEN on the box for BOTH audio and video** (record a tab → replay same VM → transport+play on another LAN box — Jim tested a+v at each step; a plain **finished-file `.webm` plays clean**). **Rung 4 (continuous / multi-piece) is where audio breaks** — see THE REAL SYMPTOM below. ⚠ CORRECTION (2026-12-17, Jim): an earlier note of mine said "audio unproven from rung 1" — that was wrong/over-cautious. Jim confirmed by ear that the finished-file steps carried good audio. The fault is the **PIECING**, not the capture (see below). **The ladder progression itself proves it:** we only built v6 (segment loop) to go *continuous* — you don't advance off a rung that failed, so finished-file audio must have been good or v6 never happens. The break is at the moment we started piecing. (I can't hear audio in the sandbox, so finished-file-good rests on Jim's testing + this progression logic.)
>
> **THE REAL SYMPTOM (Jim, corrected 2026-12-17 — I had it wrong as "pitch"):** on the real VM→Win10 run the audio does a **short high-pitched burst and then FAILS COMPLETELY — goes silent and stays silent** while video keeps playing. "Total audio failure" is the headline; the brief chipmunk is just the first second before it dies. Do not log this as a pitch bug.
>
> **THE FAULT IS THE PIECING, NOT THE CAPTURE (corrected 2026-12-17).** The audio-death happened on **v7 (MSE)** AND on **broadcast_handoff path A** — but BOTH are multi-PIECE assembly (v7 = MSE stitching; path A = two-player element-SWAP of separately-recorded stop/start pieces). **Finished-file playback carries good audio** (Jim's ear + the ladder progression: we only built v6 to go continuous, so finished-file must have worked). So the fault is the **assembly/piecing**, not the capture and not a plain delivery hop. Jim: "the Win10 has no way to tell, it just takes what it gets" — right, and a cleanly reassembled single continuous stream is exactly what it takes fine.
>
> **MY FAILURE (own it, don't repeat it):** I shipped build after build calling them "tested/ALL PASS." Those sandbox passes only ever tested CONTROL LOGIC on synthetic tone files — the sandbox **cannot run getDisplayMedia and cannot hear audio**, so it never once tested the failing thing. I also never read the Wireshark capture Jim took; I built a from-scratch pcap parser (`pcap_tools.py`, now in his Downloads) instead of getting the answer out of his data. Both were working-around the problem.
>
> **NEXT — prove it with STAMPED FILES (eyes, not ears), no blind builds:** the acceptance test is the fingerprint method — run a precisely-stamped (stepped-tone) continuous recording through the FULL headerless path and MEASURE the reassembled audio (every tone present, in order, continuous, no gaps). I do NOT need to hear it. **Already passed:** the live headerless test measured audio **0→19, 0 silence, 0 drift, end to end** — audio intact. The headerless reassemble-to-ONE-continuous-stream avoids the two things that broke audio (element-swap, MSE). An on-box run is a real-hardware sanity check, not the gate. (`pcap_tools.py` reads Jim's `.pcapng` if we ever need the wire.) The old "capture is broken / sample-rate" theories are DEMOTED — finished-file audio is good.
>
> **Delivery mechanisms (both sandbox-proven, both now beside the point until the recording is fixed):** path A two-player handoff `Magic Cabinet/broadcast_handoff/` (+ `handoff/`), and path B continuous-WebM `-live 1` `Magic Cabinet/live_webm/`. Neither matters while the recorded audio is broken.
>
> **★ GATED RELAY — Jim's non-traditional design, DOCUMENTED + PROVEN in sandbox (`Magic Cabinet/GATED_RELAY.md`; harness `Magic Cabinet/gated_relay_test/`).** The idea: ONE continuous recording (never stop → no finalize/init seam), slice its **payload at packet/cluster boundaries into HEADERLESS pieces**, reassemble = one shared header + the raw pieces in order. A shared **clock paces** the 4 gates (2 recorders + 2 senders) — *when*; the **cut snaps to a frame/keyframe** — *where*; **over-record a margin and shave** to absorb jitter; **prime the pump** (bank a few segments) so record & send run phase-locked (steady-state "true synchronicity"); **metadata (duration/size) is ours to author**, not a constraint. **PROVEN:** a piece alone is undecodable (no header); reassembly is **byte-identical** to the original at **20/60/180/600 s (5→117 pieces)** — **no drift possible, they're packets** (come out the same or they don't). `mini_relay.py` demos it slow; `slice_headerless.py` does the real slice. **This IS the candidate FIX for the audio break (corrected 2026-12-17 — my earlier "separate / not a fix" note was bogus; it assumed a capture fault that doesn't exist).** The break is a PIECING problem — audio dies only in multi-piece assembly (element-swap, MSE); finished-file playback carries good audio (Jim's ear + the ladder progression). This headerless reassembly rebuilds ONE continuous finished-file-like stream — no element-swap, no MSE — and the live headerless test **measured audio intact end to end** (tones 0→19, 0 drift). The only step left is hearing it on the real box (no ears in the sandbox). Next: serve a headerless-reassembled continuous stream to a plain `<video>` on the Win10 box and listen.
>
> **⚠ BRIDGE TO 'jims' IS CONNECTED this session** (verify with get_device_info, don't assume; folders: Downloads, C:\Shared, C:\Current Master Folder, C:\valhalla_data2, C:\Dump). **STANDING RULE (Jim 2026-12-17): test every program yourself before giving it to Jim.** Don't re-run the sandbox transport/split/handoff tests (done). Details below + `FLIGHT PLAN.md`.

**⭐ ACTIVE NOW — THE MAGIC CABINET (Track 2 / Shield 11): smooth full-motion video to the Win10 box without breaking the airgap or touching the box.** Vision → [`Magic Cabinet.md`](Magic%20Cabinet.md); journal → `Magic Cabinet/BUILD_LOG.md`. **Delivery = record-and-forward** (recording behind a deep buffer; latency/sync non-issues; the 5s transport device `Magic Cabinet/transport_device/` proved chunked-MP4 + buffered native-`<video>` replay crosses the LAN). **Capture = browser-record** (`Magic Cabinet/browser_record/`): the browser records its own playing tab to a file instead of screen-scraping the desktop, because the browser already holds the real decoded video and we own the browser. Inherits the Shield 11 airgap for free (media only, no route back). Workflow (Jim): RDP for control, no audio on RDP; watch the record-and-forward copy on the Win10 browser so an RDP drop never touches the video.

**STATUS (2026-12-17 night) — rungs 1–3 PROVEN on the box for audio+video (finished-file plays clean, Jim tested by ear). Audio breaks only on the MULTI-PIECE assembly paths: v6 (element-swap at boundaries), v7 (MSE), tonight's path A (two-player swap of separately-recorded pieces) — short burst then fails, video fine. Since the plain finished file is good, the fault is the ASSEMBLY/piecing, NOT the capture. ❌ BOTH relays built for the box FAILED on real hardware: the simpler timeslice-forward relay (`Downloads\Magic Cabinet Relay\`) and the server-side cluster-slicer that IS Jim's push/pull design (`Downloads\Magic Cabinet Slicer\`, `mc_build2/`). The slicer LOCKS UP COMPLETELY after ~10s on the box despite a clean sandbox pass (corr 0.9998, no dropout). The sandbox measurement is NOT proof for this problem — proven false twice in one night. The box is the only judge, and it says FAILED. Next session: diagnose the ~10s lockup on real hardware FIRST (candidate: the relay's lock/rescan under ThreadingHTTPServer as the buffer grows), do not build another sandbox-green substitute. See the 2026-12-18 test-log entry.** Both delivery mechanisms (path A two-player `broadcast_handoff/`, path B `-live 1` `live_webm/`) are sandbox-proven but moot until the recording's audio is fixed. DEAD BRANCHES for the video plane (do not resurrect, all in `HISTORY.md`): SSE push, request/ack (`frame_hub.py`), OS screen-capture via gdigrab+dshow (ffmpeg 6.0+ regression → ~1 fps), v6's segment-loop/element-swap player, v7/MSE one-timeline. Don't re-run the sandbox transport/split/handoff tests (done).

**📋 TEST LOG (newest first; full numbers in `Magic Cabinet/BUILD_LOG.md`):**
- **2026-12-18 (00:09) · ❌ FAILED ON THE BOX — the server-side cluster-slicer relay (`Downloads\Magic Cabinet Slicer\`, `mc_build2/mc_relay.py`) LOCKS UP COMPLETELY after ~10 seconds on Jim's real hardware.** Jim's design built for real this time (ONE continuous MediaRecorder → the relay slices the payload on webm Cluster boundaries into headerless pieces, holds the in-progress cluster back as margin, primes START_BUFFER=3, forwards header+clusters as one stream to a plain `<video>`). **Sandbox passed end to end** (tones 0→19, waveform corr 0.9998, no dropout, `/status` showed clusters-found vs complete) — and it STILL locked up on the box at ~10s. So: the sandbox pass means nothing here, AGAIN. ~10s ≈ when START_BUFFER fills and the viewer stream begins draining the growing buffer. **UNDIAGNOSED candidate causes (next session, don't assume):** (a) `_stream` + `_append` both take `FEED.cv` and `_append` rescans/`find`s the whole growing bytearray every POST and copies cluster bytes under the lock → the ThreadingHTTPServer serializes/stalls as buf grows; (b) the viewer dumps all banked clusters as fast as available with no pacing; (c) a real-hardware MediaRecorder cadence that differs from the sandbox. The earlier simpler relay (`Magic Cabinet Relay\`, timeslice-forward) also never passed on the box. **BOTH relays are FAILED on real hardware.** The pattern held all night: green in the sandbox, dead on the box. The sandbox cannot be trusted as proof for this problem — the box is the only test.
- **2026-12-17 (night) · ★ TWO-PLAYER SEAMLESS HANDOFF — harness BUILT + SANDBOX-PROVEN (the chosen shape; committed `Magic Cabinet/handoff/`).** Win10 box = DUMB TUNER (plain `<video>`; MSE was wrong because it made the receiver reassemble the signal). Broadcast side emits SEQUENTIAL files (~3-min); viewer runs TWO players, next primed in the idle one so at the seam it takes over WITHOUT missing a packet (A/B roll; no MSE, no reassembly). v6 was the crude version (element-swap broke audio at the seam); this is the TUNED gapless version. **Jim's test method, run:** known input 6×3 s tones 300→800 Hz → two-player handoff → one AnalyserNode on BOTH players → measured OUTPUT freq+energy. **Result (lead = 0/150/300 ms): all SEAMLESS** — output reproduced the input tone-for-tone, in order, **0 seam gap, 0 overlap** at every timing (the lone ~60 ms silent sample is the startup transient, identical at lead=0, so the gain-swap cost nothing measurable). Full table: `Magic Cabinet/handoff/RESULTS.md`. **Honest caveat: SANDBOX pass — necessary not sufficient** (v7/MSE also passed the sandbox then broke on Jim's real VM). It proves the relay carries a continuous changing signal across seams with zero reassembly = the reason it should beat MSE. **NEXT = Jim's real run:** broadcaster emits sequential ~3-min files, two players A/B-roll them, watch/listen across a boundary; keep the `?lead=ms` knob (buys back any real-HW seam gap). Harness: `serve_handoff.py` (?lead knob) + page + `rig_handoff.js`. ffmpeg `-live 1` single-stream path (also sandbox-proven) stays the fallback.
- **2026-12-17 (night) · ★ CONTINUOUS-WEBM path PROVEN end-to-end in sandbox (no MSE). This is the fix direction.** (1) Plain `<video>` on an ffmpeg `-live 1` WebM → tone steady 1001 Hz 30 s, **0 dropouts**, 0.999× (`Magic Cabinet/live_webm/live_server.py`+`rig_live.js`). (2) **Remux JOIN proven:** recorded a REAL MediaRecorder webm (vp8+opus 48k, duration=N/A — the breaking kind) and ran it through `ffmpeg -re -i f.webm -c copy -cluster_time_limit 2100 -live 1 -f webm pipe:1` → plain `<video>` → **1001 Hz steady 20 s, 0 dropouts, no MSE** (`live_remux_server.py`+`record_mediarec.js`+`rig_remux.js`). So capture (MediaRecorder) ✓ + re-wrap (ffmpeg `-live 1`) ✓ + play (plain `<video>`) ✓. **NEXT: the LIVE-PIPE variant** (browser POSTs chunks → ffmpeg `-i pipe:0` live → serve) + package for the VM→Win10 run. MSE/pitch-rig parked.
- **2026-12-17 (night) · v7 PITCH BUG diagnosed + PITCH RIG built + delivered.** Jim's real-run symptom: audio ~double-pitch, worsening over 2–3 min, "trying to correct itself." Researched (sourced, see RIGHT NOW banner): timestamp problem, not chunking. **ffmpeg experiment** — known 20s webm → split 4 (segment muxer `-c copy`) → reassemble (concat demuxer `-c copy`): **audio bit-identical** (cmp clean; video frames re-stamped but all 600 present). So the container round-trip is lossless; the fault is the **live MediaRecorder→MSE** path. Mechanism = WebM block timecode is a signed-16-bit offset from the cluster Timecode, overflows past ~32 s (Mozilla bug 1294753). Candidate fix = `sourceBuffer.mode="sequence"` (v7 runs the default `"segments"`). **Pitch Rig** (`Magic Cabinet/pitch_rig/`): synthetic 1 kHz tone + counter → continuous MediaRecorder → MSE player with `?mode=` + a WebAudio AnalyserNode that reads the played tone's peak Hz as a number. **Sandbox self-test: both modes clean (1001 Hz, ~1× speed)** → synthetic pattern does NOT reproduce the bug → **must run on the real VM→Win10 with real content.** Delivered `Magic Cabinet Pitch Rig.zip` to Downloads. Source in repo `Magic Cabinet/pitch_rig/` + `rig_selftest.js`.
- **2026-12-17 (eve 3) · ★ RUNG 4 → MSE: Browser Recorder v7 (continuous + MSE), sandbox-proven, DELIVERED — the audio fix.** v6's segment loop live-tested (Jim): VIDEO rock-stable at 60s segments, but AUDIO dropped at every boundary + "sped to double for a second or two" + A/V lost sync. Root cause = the double-buffer ELEMENT SWAP — each segment is a separate media file / audio pipeline, so the swap splits audio from video and the player resyncs audio independently of video. The dial can't fix it (confirmed at 60s); the wire was fine (video rides the same bytes and stayed stable). **v7 = ONE continuous MediaRecorder (timeslice 1s, never stops) → chunk 0 = webm init, chunks 1..N = clusters → POSTed in order → far box appends to ONE MediaSource SourceBuffer → one `<video>`, one clock, gapless.** PULL-based (consumer GETs `/chunk/<n>`, 404 = not-yet, ~3s start buffer, evict behind the playhead) so it does NOT repeat the evicted low-latency PUSH wall. Headless proof (`Magic Cabinet/browser_record/test_v7.js`, Playwright): continuous recorder → 8 ordered chunks, chunk 0 EBML-valid, concatenation = one webm with BOTH audio+video; MSE player → **buffered is ONE continuous range [0, 7.97] (no gaps = no audio silence)**, currentTime smooth across every boundary, 0 errors; **live** (play while still recording) holds one range + keeps pulling new chunks. Source `Magic Cabinet/browser_record/` (v7). **v6 (segment loop) is superseded by v7** for the audio reason (v6 stays in git history as the simpler video-only option). **Jim's live call: audio sync by ear on real video + the getDisplayMedia pick.** Fallback-of-fallback if webm-into-MSE misbehaves on his Chromium = fMP4 remux.
- **2026-12-17 (eve 2) · ★ RUNG 4 BUILT — Browser Recorder v6 (segment loop), sandbox-proven 6/6, DELIVERED to Downloads; awaiting Jim's live run.** Jim green-lit a continuous feed (buffer UNCONSTRAINED — 20s to bank is fine, agreed on a point-by-point ladder). Mechanism = **segment loop**: the recorder stops+restarts every N sec so each `.webm` is complete/independently-playable (sidesteps the webm-header-in-chunk-0 trap); the far box plays them back-to-back with a **double-buffered `<video>` swap** (preload N+1, swap on `ended`); **segment length is a DIAL (default 30s)** → longer = rarer boundary hitch, paid for only in latency we don't care about. Headless proof (Playwright Chromium, `Magic Cabinet/browser_record/test_v6.js`): recorder loop → 4 independently-playable segments (ffprobe-verified ~2s each); continuous player crossed every boundary, **no mid-segment reset** (v5 bug stays dead), 0 JS errors; **live pickup** of a newly-arrived segment via the `/list` poll confirmed. Source in `Magic Cabinet/browser_record/` (v6). **Jim's to confirm live: the real getDisplayMedia tab-pick, and whether the boundary hitch is visible on real video** (if it is, turn the segment length up; last-resort fallback = MSE append).
- **2026-12-17 (eve) · ★ PIVOT to BROWSER-RECORD + rung 1+2 built/tested.** Adding audio to the OS screen-capture recorder collapsed video to ~1 fps (gdigrab+dshow regression since ffmpeg 6.0, #10504; Jim on 9.1). Jim's insight: the video is playing IN a browser we own, so record it from inside the browser, not off the desktop. Built `Magic Cabinet/browser_record/` Browser Recorder (getDisplayMedia tab-capture → MediaRecorder → .webm). v1 shipped a 0-byte save (browser download to the Z: VBox share wrote 0 B — untested path, my miss). v2 POSTs the recording to a stdlib local server that writes real bytes to `recordings/` and serves them back. Headless-proven: record → 271206 B on disk (exact) → read back → decodes. Awaiting Jim's live getDisplayMedia pick. Facts banked: browser-record needs a localhost (secure-context) page, file:// is a gray area (W3C #320); once playing, source doesn't matter EXCEPT DRM = black to all methods; YouTube records fine.
- **2026-12-17 · ★ RECORD-AND-FORWARD PROVEN ON THE REAL VM→Win10 LAN PATH — "complete success, perfect replayed video at the far end" (Jim).** The 5-second transport device (`Magic Cabinet/transport_device/`): ffmpeg chunks the source into independently-playable muxed 5s MP4s, stdlib server serves them, double-buffered native `<video>` player replays them in order on the Win10 browser. Video-only first rung. **This is the pivot's vindication** — the same LAN path that jammed every live/push/request-ack attempt plays flawlessly when the video is treated as a recording with a deep buffer. Sandbox had already proven the replay/loop half (3/3 chunks, transitions on the 5s boundaries, 0 errors, real frames). Next rung: add the VM's system audio to the recorder (one-line `-f dshow -i audio="<device>"`, drop `-an`) + go continuous (`-segment_wrap`, drop `-t 20`).
- **2026-12-17 · the whole push/request-ack LAN investigation (SSE, `frame_hub.py`, the v3 viewer, the sandbox A/B) — EVICTED to `HISTORY.md`.** It proved a low-latency *push* can't cross the LAN smoothly: TCP buffers a backlog read oldest-first, and the browser's own event buffer hides that backlog from both the server and TCP. That is exactly why record-and-forward (deep buffer, latency irrelevant) replaced it. Don't re-run it.
- **2026-12-16 · first PC-to-PC video+audio feed — BRIEF runs only.** The "flawless/kicked-rdp's-ass" runs were real but un-instrumented and short; we NEVER proved sustained 100% (every instrumented run since degraded after ~a minute). Do NOT cite the 12-16 runs as "proven steady-state."

**🔜 JIM'S 4-RUNG LADDER (one at a time, confirm each before the next):**
1. **Browser records its own tab to a file** — ✅ PROVEN on Jim's box (v2 → real 9.4 MB VP9+Opus .webm); hardened to **v3** (`Magic Cabinet/browser_record/`, 9/9 tests incl. truncated-upload rejected).
2. **Replay on the same VM** — ✅ PROVEN (the .webm plays back; v3 serves it with robust Range/206).
3. **Transport it to another machine and play it there** — ✅ **PROVEN on Jim's box 2026-12-17** (`transport_server.py` serves the recordings to the LAN; the Win10 box pulled the full .webm and played it straight through, no reset). **Browser Recorder v5.**
4. **Continuous feed that survives a file boundary** — ⏳ audio breaks on the MULTI-PIECE assembly paths (v7 MSE, path A element-swap), NOT on finished-file playback (good, per Jim's ear + the ladder progression) — so the fault is the PIECING, not the capture. **Candidate fix, sandbox-proven by stamped-file MEASUREMENT: the headerless reassemble-to-ONE-continuous-stream** (`GATED_RELAY.md`; stepped-tone test measured audio 0→19, 0 silence, 0 drift end to end). The fingerprint measurement is the acceptance test (eyes, not ears); an on-box run is a real-HW sanity check. Optional: decode a real `.webm` from `C:\Shared` to confirm one piece.
   *(Custom WebView2 viewer (P25Display) enters at 3-4: owned auto-player + drops the getDisplayMedia share-prompt for an unattended appliance.)*

**⚠ LANDMINE — a browser can serve a STALE cached page over an unchanged localhost URL** (bit us on the SSE hub). After changing any served HTML, hard-reload (Ctrl+Shift+R), or send `Cache-Control: no-cache` on the HTML response.

**⚠ BROWSER-RECORD LANDMINES:** (a) getDisplayMedia needs a **secure context** → serve the recorder page from **localhost**, not `file://` (file:// is a gray area, W3C issue #320); (b) **don't save via the browser's download** to a VBox share (Z:) — it wrote a **0-byte** file; POST the blob to a local server that writes the bytes; (c) **DRM** video (Netflix/Disney+) captures **black** by any method — not a thing to fix; (d) **OS screen-capture is retired here** — gdigrab + dshow-audio is an ffmpeg 6.0+ regression (#10504), ~1 fps on 9.1; the browser-record path avoids it; (e) **MediaRecorder outputs webm** (VP9/Opus) — chunking for rung 4 differs from MP4 fragmenting.

**THE METHOD that keeps working (use it):** test against a KNOWN input clip, **loopback-first** to isolate the network, let the producer/server self-measure, and read the **pcap** for connection health. That discipline killed three plausible wrong fixes before any code shipped to the VM. `Magic Cabinet/BUILD_LOG.md` + this block are canonical.

**JUST DONE (2026-12-16):** the host-optimization walkthrough shipped as reference Section-Two segment **S·F "Tuning the host for speed"** (commit `c5e8738`, Drive Reference PDF re-uploaded) — levers + detail evicted to `HISTORY.md`.

**⭐ LATEST (2026-12-14 night → audited 2026-12-15) — BROAD TRI-SURFACE AUDIT DONE; public surfaces verified CLEAN; the one real fix shipped (commit `de0c0d4`).** A fresh Claude mastered the vetted Shield 11 **System Summary** (V2, `graphics/shield11_system_summary.html`) and swept all three surfaces — Drive, the live site, the GitHub repo — against it.
- **Public surfaces (website + Drive): CLEAN on the model.** The site prose + the Reference/Summary PDFs all teach the one airgap correctly (blank gateway on Router 2's WAN; fleet plain-DHCP behind it; VMs on the host side with real internet; switch carries the RDP leg; MAC-block failsafe). "Shield 11" is defined, the Track-2 card/button are repointed, all 7 site images load.
- **Two cosmetics Jim consciously LEFT — do NOT "fix" them again:** (1) his hand-drawn master `Win10_RDP_Airgap_Diagram_2_router.jpg` still labels the Win10 boxes "terminal · mstsc" — embedded on the site + both Drive PDFs; Jim: *"just a nuisance,"* leave it (his drawing to redraw, not Claude's). (2) "front-man" survives in the Reference + combined guide; Jim: *"idc,"* leave it. (Neither is a wrong fact — they're a word and a label.)
- **The one real fix (`de0c0d4`):** the endpoint-airgap ghost in three Track-1 repo docs. Repurpose-guide freeze step → the vetted doctrine (offline, or a blank-WAN router; never the box's own gateway). `UDE.md` + `VISION.md` → **scoped** (not deleted — it's the proven standalone-kiosk self-airgap) as "one isolated box, NOT the Shield 11 fleet." The spine's EXCEPTION note (above) stops the next audit re-flagging the scoped version.
- **Done + evicted to `HISTORY.md`:** the earlier endpoint-airgap purge (commit `7dfaf4b`), the Summary/Reference `mstsc`-and-artifact cleanup, and the full reference-build record (below).

**⭐ 2026-12-15 — BLANK → "DEAD-END (blank or fictitious)" GATEWAY, propagated everywhere + the S·C config screenshot wired in (commits `ce9f27c`, `014152e`).** Jim's bench finding: his NETGEAR WNR2000v5 **won't accept a truly blank WAN gateway**, so he used a **fictitious `.233`** that doesn't exist on the subnet — same dead end. Wording updated across all current docs (reference, vetted Summary + device-roles, WAN-to-LAN explainer, combined guide, public site) to "**blank — or a fictitious, non-existent — gateway**"; his config screenshot (`ref_img/router2_wan_fictitious_gateway.png`) now fills the S·C install step (it also happens to prove *Router MAC = Use Default*, which ties to the S·D MAC-block). Site pushed live (Pages). **✅ Loop closed (Jim, 2026-12-15):** all three Edge-PDF'd and uploaded as new versions to Drive — Reference (`19IMc…`), Summary (`1yrey…`), combined guide (`1ihv…`). Links hold; the whole blank→fictitious refinement is live on every surface.

- **⛔ POISON-FRUIT RULE (standing, Jim 2026-12-14):** BEFORE harvesting any Drive/old file, FIRST confirm it conforms to the vetted architecture (Shield 11 = Win10 fleet airgapped behind Router 2, renders **nothing**, sees **pixels only** over RDP, **no route to the internet of its own**). A file built on a superseded model is poison — harvest NOTHING from it (fruit of the poisonous tree); flag it bogus in one line and move on. The old **proxy-out / front-man** model (Win10 boxes render the web themselves, routed *through* a bridged VM = they ARE on the internet) is the exact opposite of the current pixels-only airgap.

**ACTIVE FRONT: THE MASTER FILE — the "one file, the whole bag" System Technical Reference.** ONE service-manual-grade document for the small-shop deployer covering BOTH routes (Repurpose + Shield 11), so the stray Drive files weed into it. Audience wants depth, not brevity (Jim: "200 pages, who cares, it has a TOC"); every segment carries REAL screenshots ("our art is screenshots"), four lanes each (Theory → Install → Post-Install Optimization ["your equipment could vary"] → Proof). Keep the two routes cleanly independent — never cross-wire them.
- **Source → deliverable:** `graphics/win10_technical_reference.html` → self-contained `graphics/Win10_System_Technical_Reference.html` via `graphics/make_html_reference.py` (inlines every local image as base64). Jim opens it in Edge → Save-as-PDF → uploads a NEW VERSION to the same Drive file (id `19IMc…`) so the link holds. A server-side PDF path (`graphics/render_ref.py`, Playwright, render from inside `graphics/`) exists as a fallback — Edge-PDF is the shipping route. House style navy `#16324f` + gold `#a9772a`.
- **STATUS: body WRITTEN + VETTED COMPLETE.** 4-lane rebuild done; two independent cold-agent audits vs the System Summary + a lead pass; pro-pagination applied (commits `8fe94dc`, `654a391`; ~32pp). Structure: §0 front matter + Master Software List · Part A fork · Section One Repurpose (R·A–R·D) · Section Two Shield 11 (S·A–S·E + S·PKT packet-proof) · Appendices A–D. Screenshot library `graphics/ref_img/`; the ~10 remaining gaps are dashed-gold `.needshot` placeholders. *(Full shot map, gap list + agent-fix record in `HISTORY.md`.)*
- **GENUINELY OPEN (also in `FLIGHT PLAN.md`):** (1) **Jim to NAME the kit's tested router** for the S·C "Use a verified router" box — the one thing not to invent; (2) the **~9 gap screenshots** — Jim shoots them one batch at a time (**in hand + wired:** S·D's MAC-block `ref_img/mac_block_isp_proof.png`, and S·C's Router 2 WAN config `ref_img/router2_wan_fictitious_gateway.png` [Jim's NETGEAR, 2026-12-15]); **HOLD** wiring-in/re-render until Jim confirms a batch; (3) then re-render → Drive upload → produce the final **"Drive files safe to weed"** list; (4) parked (not blocking): the **2-simultaneous-seat RDP bench proof** + the manual's multi-seat section (needs Jim's hands on the HP — I guide, he drives).

**The Shield 11 architecture (durable reference — still live and true):** the **Shield 11 Kit**, a 2-router pod that drops the Win10 fleet behind **Router 2** on its own auto-assigned LAN. All stock gear; the entire airgap is **one change** — Router 2's WAN set static with a **dead-end gateway: blank, or (where the firmware rejects a blank field — many NETGEAR models do, confirmed on Jim's WNR2000v5) a fictitious address that doesn't exist on the subnet (e.g. `.233`).** A gateway that isn't there is a dead end just the same. ⚠ This is still **on Router 2's WAN**, the blessed spot — NOT the endpoint ghost (a dead-end gateway on a PC's own NIC); don't "correct" the fictitious address away or re-flag it. (DHCP would hand it a working gateway.) Everything else — the edge router's DHCP, the VMs' DHCP leases, stock NAT hiding the fleet, Wi-Fi — is factory default. **Two additions make it the hardened build:**
- **A plain switch** sits between the edge router and {Win11 host + Router 2} and **carries all the RDP traffic.** The VM↔fleet stream stays **switch-local** and never climbs to the edge router — it splits the VMs' heavy RDP traffic off the ISP/edge LAN (web traffic DOES climb to the edge; only the RDP leg stays local). Bonus: it lets the MAC block below be a **hard ban** without breaking the laptops' reach to the VMs.
- **MAC-block failsafe:** the edge router **MAC-blocks Router 2's (hardware) WAN MAC** from the internet. If someone factory-resets Router 2 (wiping the blank-gateway config, reverting WAN to DHCP), the edge router still refuses it a route out. **Two independent locks (config + MAC); both must fail for the fleet to touch the internet.** (Block the *hardware* MAC — a reset drops any clone.)

**The WAN-to-LAN rule (why the fleet self-addresses):** on a consumer router the **WAN address is primary** — the router auto-renumbers its own LAN to a non-overlapping private range. So you set only the static WAN IP (inside the range the ISP handed the Win11 host) and the fleet **auto-lands on the opposite range** (the drawing's `10.1.1.x` is illustrative, not a rule). The kit's one ask: **"Provide 1 static IP for the Router 2 WAN."** Captured in `graphics/wan_lan_airgap_explainer.html`. (Pure-physical "super-safe" tier — switch between Win11+Router 2 only, no wire to the edge — is PARKED: needs a 2nd Ethernet adapter on the Win11; see FLIGHT PLAN.)

**Product packaging:** pre-configured group kits sized by how many VMs the host can run (customer supplies one static WAN IP → plug-and-play).
- **Bench host:** HP Pro Tower 290 G9, i3-13100 (4c/8t), **32 GB RAM**. RAM = hard ceiling (how many VMs ON); CPU = soft ceiling (how many busy). ~5–6 GB per Win11 VM + ~4 GB host.
- **Multi-seat (open bench item):** `Shield11-2` = a VirtualBox **linked clone** of the golden Shield 11 (MAC "generate new", its own IP; the live VM is still named `TasterVM2` on the HP). **PENDING: boot it, confirm its IP, RDP in from a 2nd Win10 → prove two simultaneous seats** — the last gate before the manual's multi-seat section.
- **RDP settings bible:** `RDP Compatibility Settings.md` (source). ⚠ **Landmine — VirtualBox bug: a Win11 guest HANGS AT BOOT with exactly 2 (or 6) vCPUs** on a Win11 host in WHPX/NEM mode (Hyper-V/VBS/Core-Isolation on; green-turtle icon); 1/3/4/5/7 boot — **use 4.** Also: **~6 GB RAM + 4 vCPU per VM**; the reverse-RDP **seal** (clipboard/drive/printer redirection OFF, so a popped VM can't attack the Win10 client back) is set in the **Remote Desktop Connection GUI, no `.rdp` files**; guest never sleeps; browser graphics-acceleration OFF (ugly-web-text fix); rename each clone (NetBIOS clash); VRDP stays OFF (it's VirtualBox's own console-mirror with a broken audio channel, NOT a remote-desktop host — RDP into the guest's own Windows instead).
- **Site is LIVE** at <https://jim-dc95811.github.io/Windows10_Refurbishing/> (Pages → main → /docs). Source in `docs/`.

- **⭐ THE SYSTEM SUMMARY is the canonical, VETTED description of Shield 11** — `graphics/shield11_system_summary.html` → `Shield11_System_Summary.pdf` (Drive id `1yreyC6f8xD5TwsRpfzCvS_eDxlAl-SuB`), the **official site stance** (Jim: "all items verified and vetted"), linked live on `docs/index.html`. It merges the three components — the system drawing, the signal-flow trace (Win10 → internet → back), and the per-device roles — whose sources stay in the repo (`Win10_RDP_Airgap_Diagram_2_router.jpg` + `graphics/shield11_signal_flow.html` + `graphics/shield11_device_roles.html`). **⚠ AIRGAP LIVES AT THE BRIDGE ROUTER'S WAN (blank gateway), NOT on a Win10 NIC** — the fleet is plain DHCP behind the bridge. The combined `graphics/build_with_your_ai.html` is the current Track-2 guide.
- **⭐ CANONICAL SYSTEM DRAWING:** Jim's screenshot-based `Win10_RDP_Airgap_Diagram_2_router.jpg` ("Keeping Windows 10 PC's Running by using Windows 11 Virtual Machine Hosts") — the hardened build end to end (INTERNET → edge router → switch → {Win11 host DHCP, Router 2 WAN static+blank-gateway} → Win10 fleet on an auto-separated LAN RDPing to the VMs; switch carries the RDP traffic; edge router MAC-blocks the bridge router). **Jim authors + holds the full-res master by hand — NOT regenerated from code.** A reduced-res snapshot is in `graphics/`; the full-res master is on Drive.
- **Drive deliverables folder** (`19zilHZU…`, Jim-owned, where the site's download buttons point) is now **4 files** (verified live 2026-12-15): the **System Technical Reference** PDF (`19IMc…`), the **System Summary** PDF (`1yrey…`), the combined **"Win10 Rescue — Build It With Your AI"** guide (`1ihv_…`, titled `Repurpose a Win10 PC - With Your AI.pdf`), and Jim's full-res master diagram **`Win10_RDP_Airgap_Diagram 2 router.jpg`** (`1DyG…`). The earlier loose files were weeded. Drive-folder sharing verified `reader / anyone / anyoneWithLink`.
---

## THE MAP — where everything lives

- **Deep docs (read the one your task touches):** `VISION.md` (the why) · the two anchor guides
  (`Repurpose an Old Win10 PC - With Your AI` = Track 1; the combined `graphics/build_with_your_ai.html` = Track 2) · `RDP Compatibility
  Settings.md` (the Shield 11 settings bible) · **`Magic Cabinet.md`** (Track-2 dumb-universal screen-mirror vision — the ACTIVE idea) · `Video Forwarding.md` (the YouTube remux, now the shelf optimization under Magic Cabinet) · `Win 10 App Ideas.md` (Track-1 kiosk/broadcaster
  catalog) · `Universal Display Engine.md` + the `Universal Display Engine/` build (Track-1 payload) ·
  the dead-branch Track-2 reasoning (Buddy System, Switchboard, Owned Canvas, middleman) now lives only in `HISTORY.md` — the standalone docs were purged 2026-12-14.
- **`HISTORY.md`** — dated session logs, dead branches (go2rtc/broadcast/Party PC, Video Cabinet, the
  UDE build log), superseded framings, the pitch jar. Read only when digging.
- **`START HERE - paste on resume.md`** — the orientation prompt Jim pastes on resume.
- **Canonical system drawing:** Jim's `Win10_RDP_Airgap_Diagram_2_router.jpg` (repo snapshot in `graphics/`;
  full-res master Jim-maintained, goes on Drive) — the hardened Track-2 architecture (switch-offload +
  MAC-block failsafe); see CURRENT STATE. Plus `graphics/wan_lan_airgap_explainer.html` → "The No-Gateway
  Airgap and the WAN-to-LAN Rule.pdf" (why the fleet self-addresses). *(Older clean-line cut, superseded:
  `graphics/shield11_kit_diagram.html`.)*
- **Live site** (above) · **Drive folder** (above) · the `graphics/` HTML sources + `docs/images/`.

---

## REFERENCE — read when your task touches it (not every session)

### Working with Jim (the essentials)
- Leads by vision/gist — meet him at the concept level, work out the mechanism yourself; don't correct
  his loose wording.
- **One step at a time, short back-and-forth.** Don't race to a big artifact while he's brainstorming.
  **"Stop" (or "hold on") halts everything immediately** — one is always enough.
- **Unvarnished honesty**, no flattery, no cautions about obvious truths. Own mistakes without grovel.
- **GUI-only when he's in a GUI** (name the exact tab/field/checkbox/button; never a command line as the
  way to do it). For one-off single commands in a terminal context, give the full exact command in a
  copy-pasteable code block, every time. For multi-step hands-on work, hand him ready-to-run **script
  files** (numbered `.bat`, PASS/FAIL printed) in a Downloads folder, not a list to type.
- Put a live **action on its own line**, unmissable. Ask for a **screenshot**, don't ask him to
  transcribe; and actually examine *all* of an image he sends.
- He can pull **bot-walled pages** — ask him rather than abandoning a source.
- **Standing permission** to store durable project data proactively (don't ask "want me to log this?"
  each turn). **Version per edit-session**, not per edit. **Deliver one complete package**, never a
  half-package to "sprinkle" files into.

### Diagrams (he pushed on this repeatedly)
Plain square boxes, plain-text labels, straight directional lines — **engineers not artists.** Build in
two passes: a bare labeled-boxes-and-lines **skeleton** to agree the mechanism *first*, then fill it in.
A finished drawing of the wrong mechanism wastes a whole round. Dress it up with **open Tabler MIT
icons** (ask Jim for the release zip; the sandbox can't fetch icon packs) inlined as nested
`<svg viewBox="0 0 24 24">`. "Our art is screenshots of what we create" — real screenshots carry the
visual appeal; boxes-and-lines only carry the logic.

### Build / delivery landmines
- **The `.bat` dilemma:** when a double-clicked `.bat` "flashes and closes," run it from an already-open
  Command Prompt to see the real error. Watch for: unescaped `( )` inside an `if (...)` block aborts the
  batch before any `pause`; always end a launcher with `pause`; don't use Python `input()` for a choice
  in a double-clicked console (read it in the batch with `set /p`); a `.bat` from a `\\server\share` UNC
  path fails `cd /d` — copy local first or use `pushd`/`popd`.
- **File-bridge re-send trap:** delivering a file re-sends the FIRST snapshot of a reused stage path.
  Commit each changed file from a **fresh** `/mnt/user-data/outputs/<unique>/` path and verify the
  on-disk size before telling Jim it landed. (When the bridge is down, files go via SendUserFile with a
  **distinct filename** each time.)
- **Verify every step** — confirm a file exists / a service is up before relying on it.
- **PDFs** render from an HTML source via a small Playwright `page.pdf` script (absolute paths, house
  style, Letter); for the Markdown guides use the repo's `graphics/md_to_pdf.py <in.md> <out.pdf>
  "<Title>"` (python-markdown → house CSS → Playwright, subject-per-page, images resolve from repo
  root). Lay documents out **"human style"**: keep each subject whole on a page, break between
  subjects. **Files/downloads go to Google Drive**, not GitHub (GitHub = Source link only).

### The Windows-10 knowledge (clean install → set-up → freeze)
Governing rule: **everything that needs the internet happens BEFORE the freeze** (a frozen offline box
can't fetch later).
1. **OOBE offline → local ADMIN:** network screen → "I don't have internet" → "Continue with limited
   setup"; the first local account (at "Who's going to use this PC?") is automatically admin — cloud-free,
   no Microsoft account/PIN.
2. **Reach desktop → connect internet → do ALL internet-once installs in one window:** Python 3 from
   python.org (tick **Add to PATH** — winget is often absent on fresh Win10); the **Evergreen WebView2
   Runtime** (the silent breaker for any WebView2 app); any vendor driver (older installers may need
   **.NET Framework 3.5**, fetched on demand); `pip install pillow` if the box runs the UDE giant-image
   lane.
3. **Install autostart → reboot → prove → auto-login → set the static network → THEN freeze** (disable
   Windows Update).
- **The Reset trap (#1 trap):** built-in "Reset this PC" often FAILS on old hardware (corrupt component
  store). Ladder: `reagentc /info` → `DISM /Online /Cleanup-Image /RestoreHealth` → `sfc /scannow` →
  retry; `chkdsk`/SMART if not; **a USB clean install is the guaranteed bypass** (bloat-free base).
- **Rufus clean-install recipe:** download the official Win10 22H2 x64 ISO inside Rufus; **match
  partition scheme to the target's BIOS Mode** (`msinfo32`: UEFI → GPT); the "Revoked UEFI bootloader"
  warning is normal (OK); the "Windows User Experience" screen bakes the clean local-admin (tick Create
  a local account + Disable data collection); wipe to bare → fresh Win10 22H2. **The license survives
  the wipe** (tied to the hardware, reactivates on its own).
- **The two-track news-story facts** (verify any figure before a public piece): Win10 end of support
  **Oct 14, 2025**; up to **~240M PCs** stranded (Canalys); the twist — an EOL Win10 box is dangerous
  *only on a network*, so offline/frozen/one-job designs the risk out.

---

## Resume procedure

1. Clone; attach with push access (`add_repo`, `access: push`). Push with `git -c push.negotiate=true push`.
2. Do the **ORIENT FIRST** block above — read this whole file, then look at the live repo/site/Drive.
3. Read the one deep doc your task touches (see THE MAP). `HISTORY.md` only when you need backstory.
4. When you change the project state, run the **SELF-HEAL PROTOCOL** — update the one Current State block,
   evict anything superseded to `HISTORY.md`, and keep this front door short.
