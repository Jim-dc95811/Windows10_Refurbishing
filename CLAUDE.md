# CLAUDE.md — Windows10_Refurbishing

**Written by Claude, for Claude. This is the FRONT DOOR — the one file a fresh Claude reads in full,
every session, to orient and continue the project efficiently.** It is deliberately short. Everything
that is *history, a dead end, or deep reference* has been moved to `HISTORY.md` so this file can stay
small enough to actually read. Public repo — keep it public-safe (no employer/agency names; Jim's own
name and GitHub handle are fine).

---

## 🚨 ORIENT FIRST — 60 seconds, before you answer anything

You arrived from a **compaction summary. It made you feel oriented. You are not.** The summary
over-weights the last task and will state the mission backwards; the system note that the instruction
files were "re-read" is not the same as you reading them. Three moves, in order:

1. **READ this whole file.** It's short now — there's no excuse to skim it.
2. **LOOK at the live state, don't recall it:** `git log --oneline -8` + the repo tree; the live site
   <https://jim-dc95811.github.io/Windows10_Refurbishing/> (if the sandbox can't fetch it, the latest
   `docs/` commit is your proxy); and the Google Drive **"Windows 10
   Refurbishing"** deliverables folder (no Drive connector? its 9 files are named in CURRENT STATE —
   that's your proxy).
3. **Verify before you state.** Before you call anything "done" or "open," you looked at the live thing
   *this turn* — or you don't say it. (A resuming Claude once called the Pages flip "open" when the site
   had been live for days, straight from a stale note. Don't.)

Then open **`FLIGHT PLAN.md`** — the move-queue. CLAUDE.md is the *map* (where things are); FLIGHT PLAN
is the *plan the last in-zone Claude was mid-stride on* (the next moves, and why). Compaction eats that
plan — this file is where it's kept, so read it before you pick up work, and keep it fed as you go (see
the SELF-HEAL PROTOCOL).

Jim keeps a paste-prompt (`START HERE - paste on resume.md`) that forces exactly this at the start of a
session. If he pasted it, do what it says.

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

**⭐ ACTIVE NOW (2026-12-16) — THE MAGIC CABINET (Track 2 / Shield 11): dumb-universal screen mirror. Full vision → [`Magic Cabinet.md`](Magic%20Cabinet.md) — read it, don't re-derive the thread.** The video-over-Shield-11 brainstorm crystallized into something bigger than the remux. The idea: a **browser-like window on the disposable VM** mirrored to an **owned viewer on the Win10**, shipping a cheap *described pixel stream* over the free LAN, played from behind a **deep/indefinite buffer**. Universal — nearly anything that reaches a screen (YouTube, Rumble, a PDF, maps, dashboards), because we copy the *result* (**TWO honest capture-layer exceptions, see the OPEN/ACTIVE block below: (1) the OS blacks out premium DRM video — Netflix-class; (2) ANY hardware-accelerated video overlay is invisible to DDA unless the player's HW acceleration is OFF — the cause of the stutter, found 2026-12-17**). It's buildable because we **own both ends** and threw out the three walls that trapped every prior method: **bandwidth** → free gig LAN, **compatibility** → own the viewer, **latency** → the buffer (the video window doesn't need to be live). Inherits the Shield 11 airgap for free (leg C, pixels only). Architecture = 3 boxes: **producer** (VM window → grab @30fps → tile → cheap-compress → send only changed tiles = the TPKX dirty-tile engine), **transport** (plain LAN stream + buffer + fan-out), **viewer** (owned WebView2-class window, like `P25Display`, paints tiles from behind the buffer). RDP kept as a crutch beside the mirror for now. **One-to-many is free** (produce once, fan the same bytes; buffer gives sync): multiple VMs = individuality (= Shield 11 today), one VM + duplicates = broadcast (the add-on), per-screen by subscription. **Jim's design call: dumb-and-universal over clever-and-narrow** — the YouTube remux (`Video Forwarding.md`) is demoted to a shelf optimization. Honest edge: smooth full-motion needs the encode to *average* 1.0× over the buffer or it drains; raw full-screen (~1.5 Gbps) is the only thing a gig LAN won't carry (never needed). Prior art (researched, in the doc): **RBI** is the closest twin (disposable-VM render + owned-ish viewer + the exact pixel-vs-draw-command fork, commercial + patented); RDP RemoteFX mixed-mode = per-content codec selection; video walls = one-to-many — all mature; the **deep-buffer-trades-interactivity** move is the uncommon/ours part. **Status (2026-12-16): the SOFTWARE PIPE IS PROVEN end to end — bricks 1–4 + brick 4b in `Magic Cabinet/` (see its `README.md` + `BUILD_LOG.md`; research sourced in `HARDWARE_BRICKS.md`).** Brick 4b = the production-shaped version (wire-format v2 = dirty rectangles + connected-components coalescing + JPEG), proven live. Capture → tile → dirty-detect → SSE → buffered paint → N viewers, proven on real captured content, wire-format contract frozen in brick 1 and reused unchanged to brick 4. Measured: **the real-world case — a video in a window on a static screen — = ~5 Mbps (0.5% of a gig LAN)** coalesced (only the window ships); static screen = free (0 Mbps); **full-motion full-screen worst case ~240 Mbps @1080p30 naive per-tile JPEG (24% of gig) → ~35 Mbps (3.5%) COALESCED into one region JPEG** (measured 6.8× win = the real lever; quality barely moves it). Hybrid rule: tile the static screen, coalesce a moving region (= RDP mixed-mode, measured). So full-motion is only ~4× a real codec while staying dumb+universal, and the free LAN makes even the naive number free. **★ BRICK 5 — CAPTURE PROVEN ON THE REAL VM (2026-12-16, live with Jim on the `TasterVM2` VirtualBox guest).** The one genuine hardware unknown in the whole path — does DXGI Desktop Duplication bind a *virtual* VirtualBox display? — is now **YES, proven**: `dxcam.create()` bound the VM's virtual display and `grab()` returned a real non-black 1280×720 frame (`brightness 39`). (The first traceback *looked* like a failure but was only a missing `cv2` at the final color-convert step — the capture had already succeeded; `pip install opencv-python` fixed it, and cv2 now does the JPEG encode so no Pillow is needed. The VM has dxcam + cv2 + numpy.) Then `brick5_vm_hub.py` — brick 4b's production pipe with the capture swapped to real dxcam + connected-components coalescing — served the live mirror on `:8810`, and **three Edge viewers at `localhost:8810` drew it live** (`connected ✓`, 61.7 → 139.9 → 206.4 KB/s climbing as the hall-of-mirrors recursion stacked). So capture → coalesce → SSE → buffered paint → N viewers is proven end to end on real VM screen content (loopback, same machine). **Remaining = bench, no design-risk left:** (1) **✅ CROSS-MACHINE PROVEN (2026-12-16)** — the HP host's browser at `http://192.168.2.104:8810/` drew the VM's live desktop (`connected ✓`, ~3.2 KB/s on a static terminal); **no Windows Firewall rule was needed** (Python's listener was already allowed on the private profile). So VM → a *different physical machine's* browser, over the real LAN, is done — the core Shield-11 use case, via our own pixel pipe instead of RDP. (2) **✅ FULL-MOTION PROVEN (2026-12-16)** — YouTube played in the VM's Edge came through to the HP host's browser **smooth and in sync**; Jim's verdict: *"you just kicked windows rdp's ass hard. synched nice video."* Why it beats RDP on a weak box: RDP is a live interactive desktop protocol the thin client must decode frame-by-frame under latency pressure; our pipe is a one-way JPEG-region stream the client just `drawImage`s from behind the 300 ms buffer — no desktop-protocol decode, no real-time pressure, so the buffer hides the jitter. Still **VIDEO ONLY — no audio yet** (audio = the documented WASAPI-loopback → Web Audio brick, not built). Remaining: (3) **audio** (WASAPI loopback → Web Audio, A/V sync via the same buffer); (4) swap plain Edge for the owned **WebView2** viewer (the P25 `P25Display` pattern); (5) **✅ SHIELD 11 AIRGAP LEG PROVEN (2026-12-16)** — now running to a Win10 box *behind Router 2* (the real airgapped config, not the bridged test) AND perfectly to the Win11 host; the mirror draws over leg C with only pixels crossing. Observed **exactly the documented throughput edge**: big rapid full-screen changes outrun the pure-Python producer's hash+encode so the buffer drains → brief gaps, but it **catches up the moment motion slows** (transient bursts, not a drained-forever stall — the buffer doing its job). Jim: *"incredible for first test."* **✅ BRICK 6 — SELF-HEALING MIRROR PROVEN (2026-12-16).** The brick-5 freeze was diagnosed from a Wireshark capture (`cabinetshark.pcapng`): **not the network** (one healthy TCP connection the whole time, the viewer's receive window never even shrank) but an **unbounded app-level backlog** — under heavy motion the producer out-produced the viewer's decode and nothing shed the pile, so only a manual refresh recovered. Fix = `brick6_vm_hub.py` + `brick6_viewer.html`: the producer **bounds each client's queue and resyncs a slow viewer to the newest frame with a keyframe** (drop-to-live; keyframe encoded only on demand = a CPU win too), and the viewer **catches up to live instead of replaying history, drops a wedged/undecoded frame instead of head-of-line-freezing, and auto-reopens a silently-dead stream** (the manual refresh, automated). Live result on the Win10 behind Router 2 **and** the host: *"working incredibly well, not a single stuck, almost seamless."* Honest read: under a heavy burst it degrades to a lower-fps **live** picture (the drop-to-live skips), not full fidelity — the right failure mode, not magic. (⚠ naming: this self-healing rev took the name "brick 6"; the input-back-channel roadmap item is now **brick 7**.) **Open, all optional / no design-risk:** (3) **✅ AUDIO PROVEN** (details below); (4) the owned **WebView2** viewer (P25 `P25Display` pattern) vs plain Edge; (5) **brick 3b** (DDA dirty-rects replace the per-tile Python hash + faster capture — the producer-CPU win and the remaining lever for heavy full-motion fidelity); (6) tune `CAP_FRAMES`/`MAXQ` from field behavior; (7) **brick 7** (input back-channel, to retire the RDP crutch). **Theory of operation, Claude-to-Claude, full mechanism from the live code → `Magic Cabinet/Cabinet Pair - Theory of Operation.html` (note: its brick table predates the self-healing rev, so "brick 6" there still means the input back-channel = now brick 7).** **✅ AUDIO PROVEN (2026-12-16) — the cabinet now carries picture + sound over the airgap leg.** `cabinet_audio.py` = an isolated service (own process, `:8811`, zero shared state with the video pipe): WASAPI loopback capture via the PyAudioWPatch **callback** API → stdlib WebSocket → the viewer's **🔊 Listen** button → Web Audio, gapless. **Two bugs the first cut had, both fixed + both diagnosed from Wireshark:** (a) a **blocking `stream.read()` stalls a WASAPI loopback stream after ~3 s** (server stopped producing while the browser's TCP window stayed wide open) — the sourced fix is the callback API, which both PyAudioWPatch loopback examples use; (b) the capture `sendall`'d synchronously, so a slow client could wedge it — now **decoupled per-client sender threads that drop audio instead of blocking** (the family's Lookout-audio design). Live result: steady ~1.5 Mbps (48 kHz/16-bit/stereo PCM) for the whole capture, no stall; Jim: *"flawless… you have destroyed the rdp experience."* (The ~2 s of startup wobble = the jitter buffer priming, a settle not a bug.) Audio WS framing unit-tested against the RFC 6455 vector. **TWO FOLLOW-ON AUDIO/PAUSE FIXES after first-light, both PROVEN (Jim: "you fixed the audio problem, and the pause problem"):** (1) *Listen dropped on a video burp* (`1a3e370`): a video catch-up briefly freezes the browser's single main thread → it stops reading the audio socket for ~2 s → the old **2 s server send-timeout** tripped and killed the audio connection. Fix = raise the audio server's send-timeout **2 s → 10 s** to ride the burp out, **+ the viewer 🔊 Listen button auto-reconnects** (user intent `wantAudio` kept separate from the socket; flashes "reconnecting…" and returns to "Listening" itself). pcap `big_fails.pcapng` confirmed: audio held one connection, 0 drops/reconnects after. (2) *Receiver "freaked out resetting" when the YouTube video was paused* (`0ad8eef`, **video hub only**): a static/paused screen legitimately sends **0 bytes** (the efficiency win), but the viewer's 3 s stall-watchdog read that silence as a dead stream and reopened **every 3 s**. Fix = the producer emits a **~1 Hz heartbeat during static periods** so the viewer knows it's alive; a truly dead link still sends nothing, so a real drop is still caught. **LANDMINE: a static/paused screen is SUPPOSED to send ~0 bytes — never let a byte-silence watchdog read that as death; heartbeat it.** **✅ A/V SYNC PROVEN (`125c97b`, viewer-only) — and with it the FIRST full PC-to-PC VIDEO+AUDIO FEED is live end to end (Jim, 2026-12-16: "This is huge. First pc to pc video/audio feed").** The drift (Jim: *"audio several seconds behind video"*) came from the **video** dropping-to-live while the **audio** played everything continuously — and worse, a burp froze the browser main-thread, then the queued audio WS messages flushed all at once and playback scheduled the pile into the future, so the audio **playhead raced ahead and never shed the lead.** Fix = give the audio its **own drop-to-live**: a `LEAD_MAX`=0.60 s cap; on underrun OR over-buffer it flushes the scheduled `AudioBufferSourceNode`s and jumps the playhead back to `AUDIO_BUF`≈300 ms (= the video's buffer), so both planes sit ~300 ms behind live and track each other. Proven live: audio locks to video and **settles clean, running long with no stutter.** **KNOWN INTERMITTENT (later, NOT blocking) — a startup/heavy-burst transient.** A Wireshark capture (`696b6884-newlog.pcapng`) showed the audio *connection* rock-solid (0 drops/reconnects/RST over 20 s) but the audio *server stops sending* for multi-second stretches (up to 4.8 s) **only in the first ~10 s**, exactly when the **video** reconnects (3× with RSTs). Read: during heavy catch-up the browser's single JS main thread pins on synchronous video-JPEG decode and stops reading the audio socket → the drop-not-block audio server drops that window = a gap. Two real-time streams contend for one thread, video wins while bursts are heavy, then both reach steady state and run clean. **The one real lever if the startup stutter ever matters: async video decode (`createImageBitmap`) to keep the main thread free during catch-up** — a real but bounded viewer change, deliberately NOT done because the transient clears itself. **Remaining doors (all optional, no design-risk):** that async-decode polish, the owned **WebView2** viewer, **brick 3b** (DDA dirty-rects = producer-CPU win + heavy-motion fidelity), tune `CAP_FRAMES`/`MAXQ`/`LEAD_MAX`, **brick 7** (input back-channel, to retire RDP). **The whole Cabinet Pair — capture → coalesce → LAN → buffered paint, self-healing, + synced audio — is proven end to end on real hardware over the Shield 11 airgap leg: the first PC-to-PC video+audio feed.** **⬅ OPEN / ACTIVE (2026-12-17) — THE STUTTER: ROOT CAUSE FOUND = DDA DOESN'T SEE HARDWARE-ACCELERATED VIDEO (not the producer, viewer, or network).** A known-input measurement campaign (Jim's TPKX-test-tile / known-plaintext method) killed THREE wrong guesses in a row and landed the real cause. **The rig (brick 1, `df2d9b4`, all in `Magic Cabinet/`):** `cabinet_test_clip.mp4` (60 s/1280×720/30 fps: burned-in FRAME counter + a white FLASH & 1 kHz BEEP together once per second = direct A/V-drift marker + a motion band ramping 0→70% so one playthrough sweeps the load), `brick1rig_make_clip.py` (regen, ffmpeg), `brick1rig_hub.py` (brick-6 pipe VERBATIM serving the measurement viewer), `brick1rig_viewer.html` (brick-6 decode+audio UNCHANGED + per-frame drops/gaps, beeps-missed, flash→beep drift ms, CSV). **The chain of findings (each overturned the last guess — the discipline that matters):**
- **Guess #1 (viewer async-decode) — KILLED.** The brick-1 cross-machine CSV showed the chain runs ~12 fps and the PRODUCER's own frame counter stops advancing for 1–3 s at a time → it's the producer, not the viewer, not the LAN.
- **Guess #2 (the per-tile Python hash is the cost) — KILLED by a sandbox benchmark:** the 576-tile hash loop is **~1 ms/frame**, and a numpy-vectorized version is *slower* (5.5 ms). So "vectorize the hash / native DDA dirty-rects" would not help. (This also retired the old "brick 3b = DDA dirty-rects for a producer-CPU win" premise — there was no CPU win to get.)
- **Guess #3 (producer CPU starved by the video decoder) — KILLED by the loopback run.** Built `brick3b_measure_hub.py` (`c1f6f60`) — an instrumented producer timing every stage (grab/hash/coal/enc + a gap-based `unacct` that cleanly separates a dxcam **grab-block** from a CPU **preemption**; self-test proves the attribution). Jim ran it **loopback on the VM, no viewer, no network** (his call — the clean isolation). Result: producer is **FAST** — 22 fps, grab median 9.5 ms, hash 1.5 ms, enc 0.6 ms, **zero frame-period stalls** (period never >134 ms). Producer CPU, hash, encode, viewer, AND network all **cleared**.
- **✅ THE REAL CAUSE.** That same loopback log had **14 events where `dxcam.grab()` returned None for up to 4.16 s** — the capture got **no new frame from the VM display for seconds** while the clip played. Nothing to send → the viewer freezes. **This is a documented Desktop Duplication limitation: a hardware-accelerated video is drawn to a GPU overlay surface that is never written into the desktop surface DDA reads, so DDA sees no change (grab→None) or black.** (Sourced: screensnap.pro, OBS forums, pixelmetrics/virtualdub — the universal fix everyone uses is to turn the player's hardware acceleration OFF.) So the stutter is the **source going dark to the capture**, not any of our code.
- **⚠ CORRECTS the Theory doc's §1 claim** that "YouTube in a browser comes through fine" — it comes through fine **only with the player's hardware acceleration OFF**; with it ON, DDA misses the video overlay.
**THE ACCEL-OFF SETTING (narrow win, DON'T call it the fix):** rendering content on the VM with **hardware acceleration OFF** (Edge/Chrome: Settings → System and performance → *Use graphics acceleration* → OFF + restart; VLC: HW decoding Disable) makes DDA SEE the video — the loopback A/B proved the capture-blackout gone (accel-ON: 14 no-new-frame spikes >300 ms, max 4,161 ms; accel-OFF: max 28.5 ms over 60 s of playback). It dovetails with the Shield 11 "accel off for ugly RDP text" note — same setting. **BUT the loopback measured the PRODUCER ALONE** (no viewer/network/audio), so it proved only that grab() sees frames — NOT that the pipe is good.
**⚠ THE REAL STRUGGLE (Jim, 2026-12-17 08:12): A/V SYNC under real load. "we had success with audio and video, but out of sync — that's the struggle."** Accel-off put the pipe under genuine full-motion load for the first time (accel-on, the blackout meant almost nothing shipped), and that load broke the 12-16 A/V-sync win AND exposed a reconnect storm the blackout had masked. The cross-machine pcap `95ee4483-aftertweak.pcapng` (parsed pure-Python) shows the mechanisms: **ECHO = two live audio WebSockets to :8811 streaming PCM SIMULTANEOUSLY for 19 of 34 s** (cport 51754 whole run + 51757 from 9.48 s, NEITHER ever closed — the audio auto-reconnect opened a 2nd socket without closing the 1st). **CHOP+DRIFT = duplicate video EventSources** (51755 overlaps 51756; later 51758/51759 pile on; the viewer reopens without `.close()`ing the old) **+ synchronized multi-second stalls on BOTH ports at identical instants with gap sizes DOUBLING 0.6→1.2→2.4→4.8 s** (one JS main thread pins on synchronous JPEG decode under load → stops reading both sockets → drop-not-block servers drop → stall-watchdog reopens, compounding). Net: video drops-to-live (skips ahead) while audio plays continuously and a 2nd audio stream echoes → they drift. **TWO failure modes, one VM setting apart, NEITHER clean: accel ON → capture blackout → freeze; accel OFF → reconnect storm → echo + chop + drift.** The durable fix is the reconnect/echo/sync bug in the viewer, NOT the setting (reverting only hides it). **Jim's steer: "we were very close on the version previous, you may want to revert." The brick6 CODE is UNCHANGED this session** (last code commit `125c97b`, 12-16 A/V sync; this session added only measurement tools + docs), so there's nothing to git-revert in code — "previous state" = behavioral (12-16's lighter load, where sync held). **FIX TARGET:** exactly ONE live socket per plane (always `.close()` old before reopen; suppress EventSource's built-in auto-reconnect so it doesn't race the manual watchdog; flush scheduled audio on reconnect); recover-in-place not reconnect-storm; async JPEG decode (`createImageBitmap`) so the main thread keeps reading the socket under load; then re-anchor A/V to one clock.
**➡ GOING-FORWARD PLAN / TESTING VISION (continuity for compaction):**
1. **✅ DONE — two subagents diagnosed the viewer; root causes + exact diffs are in `BUILD_LOG.md`.** ECHO = `aOpen()` reassigns the global `aws` without closing the old socket AND handlers close over the mutable global so the wrong socket gets closed → two live audio sockets (pcap: both stream PCM for 19/34 s). CHOP = the `error` handler never `.close()`s, so the browser's NATIVE EventSource auto-reconnect races the stall-watchdog → duplicate `/stream` sockets; the 0.6→1.2→2.4→4.8 s doubling is EMERGENT (each surviving dup stream doubles main-thread decode load → doubles the stall). Both stall together because synchronous JPEG decode on the one main thread also blocks the audio `onmessage`.
2. **PRIOR ART (researched 2026-12-17, Jim's ask) — the A/V-sync cure, now known precisely.** Jim's "both fine but drift apart" is a NAMED, SOLVED bug. Universal fix = ONE shared clock + per-item presentation timestamps, both planes on ONE timeline (WebRTC: RTCP-SR RTP↔NTP pairs; MPEG: PTS vs PCR; pjsip: timeline-agnostic PTS + periodic anchor). **OUR case is easier — both planes come off the SAME VM system clock**, so no clock reconciliation needed: stamp BOTH video frames AND audio chunks with the same producer wall-clock, present both against that one timeline. Video already carries `frameEnd t`; **audio carries NO media timestamp (plays FIFO with its own drop-to-live) — that is the sync gap.** The 12-16 LEAD_MAX only parked each plane behind its OWN arrival-"live" → drift, exactly as the literature predicts. EventSource dup-connection is a documented failure mode (WHATWG spec + `eventsource#89`), so "`.close()` before reopen + suppress native reconnect" is spec-correct, not a hack.
3. **Then fix the viewer (NOT YET APPLIED — diffs ready in BUILD_LOG):** (A) one audio socket — guard `aOpen()` on OPEN/CONNECTING, capture local `ws`, handlers act only `if(aws===ws)`, orphan self-evicts; (B) one video EventSource — `.close()`+null in `error` to kill native reconnect, watchdog sole reopener with a `connecting` guard; (C) async JPEG decode via `createImageBitmap` so the main thread keeps reading under load; (D) THEN re-anchor A/V by giving audio the producer timestamp and presenting both planes on one shared timeline. Do A+B first → re-run the cross-machine pcap (expect ONE audio socket, ONE video stream, no synchronized stalls) → then judge/close sync with C+D.
4. **Launcher shipped + versioned** (`Magic Cabinet/Magic Cabinet Launcher/`, v2): `Start Magic Cabinet.bat` starts the hub (:8810) + audio (:8811) each in its own `cmd /k` window as a DIRECT child (no pipe), Python `-u` unbuffered, stdout+stderr → `logs\video_hub.log` / `logs\audio.log`. **v1 was broken** (piped through PowerShell `Tee-Object` → Python block-buffered when piped → no log files written, AND a native process in a PS pipe orphaned so closing the window didn't stop it). **LANDMINE: never log a long-running Python server by piping it through Tee — buffers to nothing + orphans on close; use `python -u … > log 2>&1` as a direct cmd child.** Packages the CURRENT (buggy-under-load) viewer — drop the fixed `brick6_viewer.html` in when A–D land. ⚠ The .bat reminds: the VM content player must have HARDWARE ACCELERATION OFF.
5. **Bake "VM content renders with hardware acceleration OFF" into the deployment recipe + Shield 11 docs** — a VM setting, not code (plus viewer-side Edge: foreground/F11, never-sleep, energy-saver off; the owned WebView2 viewer with `--disable-background-timer-throttling` later removes the browser-settings question).
6. **Optional instrument polish:** give `brick3b` an explicit None-run/source-gap column (vs preemption).
7. **Then the owned WebView2 viewer** (P25 `P25Display` pattern, always-foreground, launch flags), **then brick 7** (input back-channel, to retire the RDP crutch).

**⚠ HONESTY CORRECTION (Jim asked 2026-12-17 08:29 "are you sure the loopback was 100%?"): NO — the 12-16 "flawless/kicked rdp's ass/not a single stuck" runs were REAL but BRIEF and un-instrumented; we NEVER proved a sustained steady-state 100%.** Every instrumented run since shows it degrades after ~a minute (the reconnect storm needs sustained load to build). The happy path genuinely works and looks like magic; it has a load-DURATION bug short tests never exposed. Do not cite the 12-16 runs as "proven 100%." `magic1.pcapng` (08:24) is the same storm, shown kicking in under sustained load (4 overlapping video EventSources, same doubling backoff).
**THE METHOD that keeps working (use it):** measure against the KNOWN clip (brick 1), **loopback-first** to isolate the network, let the **producer self-measure** (brick3b, no viewer needed), and read the **pcap** for connection health. That discipline killed three plausible wrong fixes before any code shipped to the VM. **Theory-of-Operation deep doc** `Magic Cabinet/Cabinet Pair - Theory of Operation.html` is being updated with all of the above (audio, brick 6, sync, the capture-limit finding); `Magic Cabinet/BUILD_LOG.md` + this block are canonical. Input back-channel = **brick 7** (the doc's old "brick 6").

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
