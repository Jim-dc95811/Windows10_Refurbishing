# FLIGHT PLAN — the move-queue

## CURRENT — Shield 11 stock live-media path (December 19, 2026 evening)

**Completed on the real LAN:** OBS Studio 33.0.3 Window Capture + application audio → WHIP → MediaMTX 1.22.1 inside the Win11 avatar → WebRTC playback in existing Win10 Edge. Jim: “plays beautifully.” The revised 62-page manual (new S-G chapter) and original configuration backup package were delivered; Jim reported uploading them to the [Drive folder](https://drive.google.com/drive/folders/19zilHZUTCSo5df1Hr6edaghP6K80c5Vv?usp=drive_link). No Python is required for Shield 11. The initial successful single-seat playback is the evidence, not a sustained or fleet test.

**Companion file-sharing capability (Dec 20):** Jim reports established private-network Windows SMB sharing, with `vmshare` physically on the Win11 host (VM access) and `win11` physically inside the VM (Win10 access). Password-protected sharing was disabled in the bench arrangement. This is a distinct retrieval path, not RDP redirection. Document exact named share/UNC paths, scoped permissions, and how the selected download is scanned before local use. No automated scanning gate is claimed. The browser window's rendered documents are viewable through OBS; separate application windows require an appropriate capture source or RDP.

**Viewing-only option (Dec 20):** Optional shares can be omitted altogether for higher isolation. Keep RDP drive/file and clipboard redirection disabled; users can open and inspect downloads inside the VM without an intended file-copy path to Windows 10. Document as a distinct deployment option, not as the bench configuration with existing shares.

**Next when Jim is ready:**
1. **DONE: simultaneous RDP connection and WebRTC streaming.** Jim verified both running together; 10.054-second LAN capture corroborates TCP 3389 (10 packets) and UDP 8189 (7,431 packets, ~6.38 Mbit/s outbound UDP payload) overlapping. Follow-up: check active-control responsiveness and duplicate audio under load, not yet measured.
2. Test a sustained real-machine playback run and record observed CPU/RAM, dropped packets and responsiveness.
3. Restore the saved profile, scene and YAML on a fresh avatar; confirm its correct LAN IP and playback.
4. Add additional simultaneously streaming seats, measure host capacity, and qualify the manual's sizing guidance.
5. If revising the original HTML source manual, integrate S-G and rebuild the previous source pipeline to match the current December 19 PDF. Keep the existing Drive source/links until the actual current file IDs are confirmed.

**PARKED / HISTORICAL:** All earlier Browser Recorder / Magic Cabinet custom live or near-live build queues below are retained for their evidence, not the next task. The finished-file and segmented-file experiments are distinct alternatives, not dependencies of the current Shield 11 WebRTC design. Do not resume the older queues without Jim's direction. The other base-network and documentation threads are still separate.

---

## v5.9 — CLEAN AUDIO + SPEED-FREE DRIFT RE-SYNC, DELIVERED + TESTED 2026-12-19 (Jim "clean, 5.9")
v5.8 confirmed clean audio by Jim's ear. v5.9 = v5.8's clean playback (ZERO playback-speed changes) PLUS
a speed-free fix for the slow buffer drift, replacing the dead governor.
MECHANISM: priming is now interval-driven (tryPrime every 100ms) instead of a parked await, and the swap
checks readiness. Normal seam = smooth swap, unchanged. At a true STARVATION (next clip not ready at a
seam), the player HOLDS the current last frame (clean pause, audio silent, NOT a glitch, NO speed/pitch
change), rebuilds the cushion to LEAD, then resumes ("⟳ re-syncing… rebuilding buffer N/3" on the readout).
Rare + clean instead of a ragged seam break. No playbackRate anywhere.
TESTED HARD in a real browser (generated real webm clips, fed at a controlled rate):
  - smooth path: plays every clip once, strictly in order [0..11], no skips/dupes, 0 errors.
  - starvation path: forced mid-play starve -> last frame HELD (cur paused, not black), rebuilt, resumed
    past the starve point, 0 errors.
  - full lifecycle (smooth -> starve -> re-sync -> resume to end): PASS.
  - one bug caught+fixed in test: startup race where the tryPrime interval stole clip 0 before Start
    consumed it (played 1 before 0) -> guard added: tryPrime no-ops until curName is set.
DELIVERED C:\Users\dc958\Downloads\Browser Recorder v5.9\ (segment_server.py 12846, index.html 3259,
bat 529, readme 1558). Source /home/claude/v59/. Recorder byte-identical to v5.8 (relabeled). LEAD=3 is
both the start cushion and the re-sync rebuild target.
NEXT if v5.9 proves out live: fold into the customer build (strip readout -> replaces the OLD-governor v6.0).
STILL QUEUED (WALL 1 resilience, unbuilt): recorder drop empty clips (<~1KB) + re-enable Start on source-
stop; viewer already won't glitch on starvation now but a <video> onerror->skip for a truly CORRUPT clip
is still worth adding; server flow-through cap (newest ~40).


## ⛔ GOVERNOR IS DEAD — speed-based drift correction wrecks this audio (2026-12-19). v5.8 = clean baseline.
Hard-won across two builds, both confirmed BAD by Jim's ear: correcting cushion drift by changing the
video playbackRate is audio-hostile for real screen+audio content, in EITHER form:
  - v5.6 TOGGLED 0.97<->1.0 on the live element -> audio CUT in and out.
  - v5.7 held 0.97 steady per-clip (baked at muted prime) -> pitch-preserving time-stretch WARBLE ("Donald Duck").
So do NOT reintroduce ANY playbackRate manipulation as a drift fix. The mechanism itself is the problem,
not where/when it's applied.
v5.8 (DELIVERED to C:\Users\dc958\Downloads\Browser Recorder v5.8\; = the proven-clean v5.5 playback,
no governor, constant 1.0x, readout kept; segment_server.py 11712, index.html 3259) is the clean-audio
baseline. Source rebuilt from the staged v5.5 at /mnt/user-data/uploads/Downloads/Browser Recorder v5.5/.
REMAINING ISSUE = the slow buffer drift (behind-live erodes toward 0 over ~20+ min -> one seam glitch;
a viewer tab-refresh resets it). Must be solved WITHOUT touching playback speed. Candidate speed-free fixes
to propose/try (Jim's call, no more surprise speed hacks):
  1. Clean auto re-sync: when behind hits 0 (starvation), do ONE controlled re-buffer instead of a messy
     glitch (a brief clean pause, every ~20-40 min) — far better than a per-clip artifact.
  2. Bigger starting cushion (LEAD 5-6) so the drift takes much longer to matter (costs latency).
  3. preservesPitch=false experiment (0.97 would become a clean ~3% pitch drop, no time-stretch warble,
     but a tiny pitch STEP at seams when correcting) — UNTESTED by ear, lower priority after two speed failures.
Also still queued (WALL 1 resilience, unbuilt): recorder drop empty clips (<~1KB) + re-enable Start on
source-stop; viewer <video> onerror->skip; server flow-through cap (newest ~40).
v6.0 customer build in Downloads still carries the OLD governor — do NOT ship it; rebuild from v5.8 when a
drift answer is chosen.


## v5.7 — AUDIO-SAFE GOVERNOR (the "sound cutting in and out" fix), DELIVERED 2026-12-19
Jim hit two walls in a live session, both diagnosed from packet captures (pure-Python pcapng parser,
/home/claude/capwork/diag.py; captures in /home/claude/cap2 "cant restart", /home/claude/cap3 "sound in/out"):
  WALL 1 "cant restart": a source-side video stall made the recorder emit an EMPTY 110-byte webm (header,
    no media) — PROVEN by reassembling the clip bytes from the wire (seg-000397 = 110 bytes, no Cluster;
    seg-000398 = full 1.27MB). The guard-less viewer choked on the empty clip and FROZE; recorder kept
    producing (397->420 growing), nothing drained (zero /played), backlog piled = the wall. Jim's own theory
    ("vm video might have stopped") confirmed by the bytes. Immediate recovery = restart the server (clears
    segments/) + hard-refresh both browser tabs.
  WALL 2 "sound cutting in and out": diagnosed via the 5.5->5.6 DIFF (Jim's instinct). Recorder + server are
    BYTE-IDENTICAL 5.5->5.6; the ONLY change was the cushion governor, whose one audio-touching line set
    A.playbackRate/B.playbackRate 0.97<->1.0 on the LIVE element. Changing playbackRate re-times (pitch-
    preserving time-stretch) the audio; toggling it ~1x/sec as behind-live crossed 1<->2 chopped the sound.
    Clean during the "all 7's perfection" run because the cushion was high (7) -> governor dormant. Broke this
    session because the cushion ran thin (VM producing ~4s/3s-clip) -> governor engaged -> toggled -> chop.
FIX (v5.7, option B, Jim "b go"): the governor now only DECIDES a targetRate; that speed is baked into the
  NEXT clip during its MUTED prime (primeNext onloadeddata: nxt.playbackRate=targetRate), so the clip you
  HEAR never changes speed mid-play. Wide hysteresis: slow@behind<=1, resume@behind>=3. Recorder/server
  untouched. VERIFIED in a real browser (generated real webm clips, sampled A/B (playbackRate,muted)
  throughout): governor engaged (targetRate hit 0.97), ZERO rate changes while audible, 0 pageerrors, core
  5 playback lines intact. Delivered to C:\Users\dc958\Downloads\Browser Recorder v5.7\ (segment_server.py
  13477, index.html 3259, bat 542, readme 1500). Source /home/claude/v57/.
STILL OPEN (the resilience fix I was mid-building when WALL 2 arrived — queued, still needed):
  (a) recorder: drop clips too small to hold media (b.size<~1KB) + re-enable the Start button on a real
      track-end (fixes literal "cant restart" without a reload); (b) viewer: <video> onerror -> skip the bad
      clip instead of freezing (Finding A); (c) server: flow-through cap (keep newest ~40, delete older even
      without /played) to enforce pipe-not-a-bucket so a stalled viewer can't pile a backlog. All three are
      justified by WALL 1's evidence.
NOTE: v5.7 keeps the on-screen readout (test line) so Jim can watch the governor + confirm clean audio. Once
  proven, fold into the customer build (v6.0 strips the readout). v6.0 in Downloads still has the OLD governor.


## v6.0 CUSTOMER BUILD — BUILT + DELIVERED (2026-12-19), governor edge-proof still pending
Built while context was fresh (Jim: "wouldnt hurt to have you build it now while you have it in your ram").
Source: /home/claude/v60/ . Delivered to C:\Users\dc958\Downloads\Browser Recorder v6.0\ (sizes verified:
segment_server.py 12399, index.html 3259, bat 546, readme 2022). = proven v5.6 + the two bundled customer mods:
  1. On-screen session-log counter REMOVED (showStatus + lowWater + #s-during-play gone). Startup "buffering… N/3"
     text kept, then #s hidden once playback begins (S.hidden=true in the onclick). Clean viewing screen.
  2. Governor trigger bumped: slow@behind<=2, resume@behind>=3 (holds a ~3-segment cushion = 2-seg safety margin
     vs v5.6's 1). Governor itself unchanged (0.97x, one-way, playbackRate only). Core playback byte-for-byte v5.3.
Real-browser verified: behind=1/2 -> 0.97x, behind=3/4 -> 1.0x, startup text hides on play, button works, 0 pageerrors,
5 core playback lines intact, JS parses, versions consistent (v6.0 across index/server/player title + bat + readme).
STILL PENDING before this SHIPS: the governor must be edge-proven on a FRESH/immediate-start run (small cushion ~2-3)
so behind drives to the trigger at the ~22-min mark where v5.5 fell to 0 and glitched. Prove on v5.6 (it has the
on-screen readout to watch); v6.0 has no readout, so it can't be used to watch the proof. v6.0 ships only after that.
LANDMINE: never name a top-level browser JS function/const top/status/name/open/length (window globals -> SyntaxError,
whole player script fails to parse, Start button silently dead). Node misses it; real-browser Playwright pageerror catches it.


**⛔ SUPERSEDED 2026-12-19 — both the WebM (v8–v12) and the MP4-recorder move-queues below are PARKED.** The browser-recorder/stitcher approach burned a day and failed on the real machine (MediaRecorder MP4 freezes in Edge at ~20s; I could not diagnose or fix it because I can't play video in my sandbox — see TEST VISION). Jim's own questions then showed the simple truth: a **finished file in an SMB share just plays directly on the Win10** with its built-in player — no recorder, no stitcher, no server. The real open question is **LIVE (watch while still being written) vs WHEN-DONE (play the finished file)** — and that's Jim's call, not a build to resume unasked.

## 🧭 TEST VISION — how video work gets done here (Jim's teaching, 2026-12-19)

**Sandbox capability map — each line PROVEN today by test, not assumed:**
- ✅ **Generate known test signals** — solid-color, soundless clips + controlled events (ffmpeg `color=`; built a red→blue-at-t=3 clip).
- ✅ **Decode + verify to the PIXEL** — extract any frame (ffmpeg), assert per-channel min==max (uniform) + exact color. Detected the red→blue event to the second and the pixel (t=1.5 red `(253,0,0)`, t=4.5 blue `(0,0,254)`).
- ✅ **Run the transport + log every byte** at the app layer = my "wireshark" (there is **no tshark/tcpdump/dumpcap** here — checked).
- ⚠️ **PARTLY CAN test browser video — CORRECTED 2026-12-19.** The old blanket "CANNOT play any video" was WRONG. Two separate paths:
  - ❌ Playing a **finished file** (`<video src=clip.webm>`) — headless Chromium errors 4 / 0 frames (codec-stripped for file decode). Not testable.
  - ✅ The **live MSE append path** (MediaRecorder → `SourceBuffer.appendBuffer` → `<video>`) — **WORKS in headless Chromium (Playwright, v158).** `currentTime` advances, `readyState` reports, and I **reproduced Jim's exact Edge freeze** (`rs=1`, stuck) AND the working case (`rs=4`, smooth). So live-pipe playback LOGIC is testable here; only the final on-Edge *paint* is Jim's. Harness: `/home/claude/pipe/repro.py` (late-join freeze), `repro_fresh.py` (fresh-join works), `mse_probe.py`.

**The method (encode this; today's failure was ignoring all of it):**
1. **Known signal first.** Start every test with a solid color, no audio — a video *test pattern*. It tests the CHANNEL, not the payload. Add ONE variable at a time: color-change event → motion → audio → real content. Diving into real video = guessing.
2. **Simplest nut first.** Rank formats/approaches by COMPLEXITY; crack the simplest one that works — not the one with the feature you wish for. (MediaRecorder MP4 = newest/most-fragile = worst nut; I bet the day on it.)
3. **Characterize the channel to the byte and the pixel.** A delivered file is "good" iff byte-identical to a known-good baseline, OR its decoded frames are pixel-exact vs source at the right times. The solid color makes any fault a non-uniform pixel.
4. **The render check is Jim's, always.** I can't play video in a browser here. The final "does Edge actually play it" is ALWAYS on the real machine. I hand over a file + exact byte/pixel evidence; Jim does the one check I can't.
5. **The baseline trick:** get ONE file Jim confirms plays in Edge → prove every transform keeps it byte/pixel-identical → byte-identical to a working file = works, with no need for me to play it.

## 🟢 ACTIVE NOW — THE BAKE-OFF + CUSTOMER-READY PLAN (Jim's call, 2026-12-19 16:54)

**✅ VERDICT IN (Jim, 2026-12-19 16:55): v5.5 FAILED — session low hit 0 at 22 min into the test and the glitches came back.** Full drift mechanism CONFIRMED end-to-end on real Edge: cushion erodes behind-live 2→1→0 over ~22 min → seam underruns at 0 → visible/audible glitch (refresh resets). So the simple build is OUT; **v5.6 (the CUSHION GOVERNOR) is the path.**
**★ CUSTOMER-READY BUILD SPEC (Jim, 2026-12-19 17:09 — bundle BOTH into one cut, build only after the governor is edge-proven):** (1) **strip the on-screen `#s` session-log readout** (the "behind live · buffered · session low · holding" counter + its JS) → clean screen, just the video; (2) **bump the governor trigger from behind≤1 to behind≤2** (hold the cushion at ≥3 instead of ≥2) for a 2-segment safety margin instead of 1 — change `if(behind <= 1)` → `if(behind <= 2)` and `else if(behind >= 2)` → `else if(behind >= 3)` in `govern()`. KEEP the governor itself. Costs ~4s more latency, buys daylight.

**→ NEXT: Jim runs v5.6 (already built + delivered `Browser Recorder v5.6`) through the SAME long test.** The governor should hold behind-live off 0 (slows to 0.97× at behind≤1, readout shows `· holding (0.97×)`), so `session low` should stay ≥1 and NO glitch past 22 min. **If v5.6 holds → build the CUSTOMER-READY build = v5.6 with the on-screen `#s` session-log readout stripped** (remove the top-center "behind live · buffered · session low" text + its JS/governor-readout; KEEP the governor itself — it's not a readout, it's the fix). Clean screen, just the video. (Supersedes the earlier "v5.7 from v5.5" plan — v5.5 lost, so customer-ready is v5.6-based.)
- **HOLDING on the customer-ready build until v5.6 is PROVEN to hold over a long run on real Edge** (the governor is real-browser-verified for the rate logic, but "no glitch past 22 min" is Jim's Edge proof, same as every #2 claim). Keep the readout IN v5.6 for this test — it's how Jim confirms the governor works.
- **★ STATUS 17:04 — v5.6 HOLDING STEADY, "APPROACHED PERFECTION" (Jim's words; docs updated).** v5.6 test started 4:57; Jim **purposely delayed the browser start** to build a big cushion → readout "all 7's across" (behind 7 / buffered 7 / session low 7), holding. ⚠ This run does NOT isolate the governor (it's **dormant at 7** — only engages at behind≤1; the big delayed-start cushion is carrying it, ~70+ min of runway before it'd even reach the edge). So "no glitch" here proves the delayed-start cushion works, not the governor. **The governor's direct edge-proof still needs a FRESH/immediate start (small cushion ~2-3, same conditions v5.5 died under) → watch `· holding (0.97×)` appear and session low pin at 1.** Teaching moment Jim enjoyed: the whole win is *refusing to chase low latency* — the latency is the feature; the governor's fix for the last flaw is literally "play slower."

---

## 🟢 HARDENING PASS on v5.3 (the ACCEPTED broadcaster), Claude is LEAD (Jim, 2026-12-19)

**WHERE IT STANDS:** approach #2 is **PROVEN COMPLETE + accepted** (Jim, after a long Edge/LAN stretch: "a new way to distribute high quality video and audio in sync, browser to browser on the LAN. Perfect performance, no visible transitions, quality matches source."). **v5.3** is the accepted live build — source `/home/claude/v52/` (`segment_server.py` + `index.html` + `player.html`, the player also embedded as the `PLAYER` string in the server), delivered + verified at `C:\Users\dc958\Downloads\Browser Recorder v5.3\`, port **8825**. Jim then asked for a **hardening pass, two agents, NO security (trusted LAN), Claude is LEAD on edits.** Next hardened build = **v5.4** (bump the visible version — his tell for what's running).

**⭐ THE #1 REAL SYMPTOM TO FIX (Jim, live, 2026-12-19 — outranks any theoretical finding):** over a LONG view, **transition glitches slowly creep in**; **refreshing the Win10 browser tab clears them and it's steady again.** A fresh page cures it ⇒ the creep is **player-side state/resource accumulation over thousands of swaps** (decoder/media buffers from re-assigning `video.src` ~1,200×/hour, and/or swap-timing drift), NOT the server. (Reconciles with the server: one steady viewer holds only ~3-4 segments — the rest auto-delete as watched — so a refresh lands back near-live, which is why refresh = steady.) **LEAD FIX DIRECTION (verify before building):** make the player do automatically, on a quiet beat, what the manual refresh does — **release the old media** (clear each `<video>`'s buffered source, e.g. `src=''; load()` when it's off-screen between swaps) and/or **periodically re-sync near live** — so the creep never accumulates. A full silent self-reload is the blunt fallback if targeted release isn't enough.

**AGENT 1 (server + recorder) — REPORTED. Findings I judge real (verify each against the code before editing):**
1. **CRITICAL — `segments/` grows unbounded with no viewer / closed tab** (only `/played` deletes; recorder POSTs ~1,200/hr regardless). **Rule-#1 violation (pipe→bucket).** FIX: **server-side bounded-retention sweep owns deletion** — keep only newest N, evict oldest on each `/seg` commit; `/played` becomes advisory. N must be ≥ LEAD + margin (e.g. 10) so a viewer's current segment can't be evicted from under it.
2. **CRITICAL (multi-viewer) — two Win10 watchers delete each other's not-yet-played segments** (`/played` is a global `os.remove`); slower viewer 404s on `/seg/<name>` → `play()` rejects (only `.catch(()=>{})`) → freezes black, no recovery. FIX: deletion owned by the server sweep (#1), not per-viewer `/played`; + player **404/`error`-skip to next queued segment** so one missing file never wedges playback.
3. **MAJOR — late-join / reconnect replays from the OLDEST segment, never jumps to live** (`lastQueued=-1`, plays `queue.shift()` from seq 0). Only bites when a big undeleted backlog exists (made possible by #1). FIX: on Start, init `lastQueued` to current tail − LEAD → begin near live, discard backlog. (Also the resync in the creep fix.)
4. **MAJOR — recorder TAB RELOAD resets `seq`→0** → existing viewers (lastQueued high) ignore all new `seg-00000X` (`>lastQueued` fails) → freeze; + name collisions / cross-run mix (server only clears folder at its own startup). FIX: **session-unique naming** (epoch/random prefix, or server-assigned monotonic id); player keys "newness" off that. (Clicking Start again WITHOUT reload is fine — seq persists.)
5. **MINOR→MAJOR (Windows) — `os.remove` of a segment being Range-served fails silently** (`except OSError: pass`; Windows won't delete an open-handle file) → never retried → slow leak. FIX: the swept reaper (#1) naturally retries.
6. **MINOR — write error in `POST /seg` (disk full/IO) leaves a `.part` orphan + kills the handler thread** (only `BrokenPipe/ConnectionReset` caught; cleanup is in the `else`). FIX: `.part` removal in a `finally`; return 507/500 so the recorder shows "disk full" not generic.
7. **MINOR — no client resync-to-live (latency creeps if decode ever lags); seq-width sort inversion past 999,999 segments (~34 days).** FIX: "if >K buffered, jump to newest"; fixed-width-safe / server-assigned naming.
Agent 1 confirmed already-solid: handler exceptions can't down the server (`daemon_threads=True`); server RAM/threads bounded (growth is DISK only); normal mid-upload disconnect handled (`.part` removed); startup clears folder; `/manifest` excludes `.part`.

**AGENT 2 (player) — REPORTED. Findings I judge real:**
- **A (CRITICAL latent):** no `<video>` `onerror`/stall handler — the pipeline advances ONLY on `onended`, which never fires on a load/decode error → one bad/404/truncated segment freezes playback forever (button already hidden = manual reload only). NOT Jim's symptom (his glitches recover) but a real multi-hour freeze risk. FIX (safe, additive): treat `error`/stall like `ended` → skip + advance.
- **D (MAJOR) = LEADING CREEP CAUSE:** ~0.22s pre-roll per swap + sub-3s segments → playback runs a few % faster than production → the `LEAD` cushion erodes toward the live edge over a long run; at the edge seams underrun → glitches. Matches Jim's symptom (creep in over a long time; refresh resets cushion → steady). Agent 2's "1-2 min erosion" is too fast (Jim ran long glitch-free) → real drift is GENTLE → measure first. FIX (only after Jim's behind-live data): tiny cushion governor (nudge playbackRate / hold a beat when low; skip toward live when high). DO NOT size blind.
- **C (MAJOR):** at the live edge / feed pause, `onended` swaps with no new segment primed → replays the just-deleted segment ("playing null"), leaks a `primeNext` per cycle. FIX: gate swap on `nextName!=null && nxt.readyState` high; at most one in-flight primer.
- **E/F/G (MINOR):** backgrounded-tab throttle floods backlog on refocus (never skips to live); no readiness gate → occasional black-flash on a slow segment; page growth only under C. (No listener leak — handlers are property-assignment.)

**SYNTHESIS + JIM'S STEER (2026-12-19):** both agents converge — creep = cushion drift to the live edge (D) → seam underrun (C). Jim: near-perfect, change VERY carefully, leave the rest alone, nervous, witnessed once; **"I need to watch the (how many behind live) number."** So **INSTRUMENT FIRST, fix only on confirmed data.** DONE this turn → **v5.5 is the delivered build** (`Browser Recorder v5.5`): v5.4 added a DIAGNOSTIC-ONLY real "behind live: N seg · session low: M" readout (playback path byte-for-byte unchanged); v5.5 = v5.4 + the VM `.bat` auto-opens the recorder page (`start /min powershell Start-Sleep 3; Start-Process localhost:8825/`) so Jim doesn't paste the local address. **★ DRIFT (D) CONFIRMED + FIXED → v5.6 is the live build.** Jim's long run (started 4:33): behind-live drifted 2→1 and `session low` hit 1 over ~12 min (= player ~<1% faster than recorder — GENTLE, matching "witnessed once"); it then hovered at the 1-edge ("mocking us, never dipping too low") without glitching, because the drift is so slight it plateaus near the edge. **v5.6 = v5.5 + a CUSHION GOVERNOR** (`Browser Recorder v5.6`): when behind-live ≤1, playback slows to `SLOW=0.97` (3%, imperceptible) to rebuild; at ≥2, full speed (hysteresis). **ONE-WAY — only ever slows, so it can NEVER skip content or glitch; worst case = a few % of latency briefly.** Keeps behind-live oscillating ~1↔2, never 0. Touches ONLY `playbackRate` — record/buffer/swap/delete path byte-for-byte unchanged (5 core lines verified). Readout shows `· holding (0.97×)` while correcting. **VERIFIED in a real browser** (govern(): behind 0/1→0.97, behind 2/3→1.0, A&B synced, button works, 0 pageerrors). Delivered + size-verified. Knob: `SLOW=0.97` + `LEAD=3` in segment_server.py.
**STILL OPEN (optional, HELD — Jim: leave the rest alone unless needed):** Finding **A** (no `<video>` onerror/stall handler → a bad/404 segment could freeze playback forever; safe additive skip-guard) — real latent multi-hour risk but NOT observed; offer, don't force. Finding **C** (starvation swap-with-no-primed-segment) — the governor makes it far less reachable by holding off the edge. Finding **B** (multi-viewer `/played` cross-delete) — only with 2 simultaneous viewers. These are the next hardening candidates IF Jim wants belt-and-suspenders; none are in his observed failure path.

**✅ HEALTHY-BASELINE MEASURED 2026-12-19 (v5.5 "working good" run — Jim's pcapng `working_good_5-5.pcapng` [Win10↔VM LAN leg, 17.2s] + VM Task Manager shot). KEEP as the reference to compare any future creep against:**
- **The wire proves the "fake":** NO stream — Win10 just GETs a COMPLETE ~1.1 MB `.webm` file every ~4s (plain HTTP byte-range; sizes min 925 KB / max 1.3 MB / avg 1.16 MB ≈ 2.3 Mbps), polls `/manifest` ~5×/s (every 200ms) for the next filename, POSTs `/played` to delete each. A flipbook of 3s files fools the eye as live video.
- **Steady state MATCHED, no drift in-window:** production=consumption=**~4.0s/segment** (new-seg fetches 2.06/6.09/10.05/14.05; `/played` 2.04/6.04/10.08/14.04). **Behind-live pinned at 2** the whole run. **Backlog bounded 4-5 segs** sliding (22..25→26..30) — auto-delete working, Rule #1 honored.
- **VM healthy under load:** CPU 37%, **Memory 2.9/4.9 GB flat at 59% (NOT climbing → server side not leaking)**, Disk 16%, Ethernet ~26 Mbps bursty peaks / near-idle between (~2-3% of the gigabit NIC). **VM IP = 192.168.2.104 (DNS "home") = the working `/watch` host** (the "same VM IP as v5" — note it; beats the `lan_ips()` wrong-adapter landmine).
- **Creep NOT present in this capture** (17s, healthy) → confirms it's slow/rare and **player-side** (Win10), not the VM. The behind-live readout (v5.4+) is the right gauge: a creep event would show behind drift 2→0. Baseline to beat: behind≈2, ~4s cadence, ~1.1 MB segs, VM mem flat.

**MY PLAN AS LEAD (intended v5.4 edits — NONE built yet; verify every finding against the live code first, then build, then headless-prove server+control-flow, then deliver to `Browser Recorder v5.4\`, then Jim long-run tests esp. the creep):**
- **(A) Server bounded-retention sweep** keeps newest N (≥ LEAD+margin), evicts oldest on each `/seg` commit, retries failed deletes → fixes #1, #2(server half), #5. Stays true to Rule #1 (bounded transient cache, flow-through — #2 caches complete segments BY DESIGN, never unbounded).
- **(B) Player 404/error-skip** → missing/late segment skips forward, never wedges (#2 player half).
- **(C) Player starts near live tail + resync-if-too-far-behind** (#3, #7) — but **respect the #11 landmine: never shave the one-segment startup pause**; "start near tail" means skip stale backlog, still play only COMPLETE buffered segments one behind.
- **(D) THE CREEP FIX** (top priority): release off-screen `<video>` media between swaps and/or periodic near-live resync so the hours-long creep never builds. Verify the exact cause with Agent 2 + the code before choosing targeted-release vs periodic-soft-reset.
- **(E) Robust `POST /seg` cleanup** (`finally` + 507) (#6); **(F) session-unique naming** (#4).
- **Guardrails:** DO NOT regress the proven happy path (v5.3 is accepted — the perfect long-steady-stretch behavior must survive every edit); keep each piece diffable against v5 native path; bump visible version → **v5.4**; headless proves logic + server only, **Edge long-run is Jim's proof** (the creep only shows over hours on his real machine). Version per edit-session.

**FILES:** source `/home/claude/v52/` (edit `player.html` then re-splice into `segment_server.py`'s `PLAYER` string via the `re.sub(r"PLAYER = r'''.*?'''", ...)` one-liner used in this session; bump version strings; `py_compile` check; headless click + real-fetch control-flow test against the running server). Deliver via bridge to a FRESH `/mnt/user-data/outputs/<unique>/` path → `C:\Users\dc958\Downloads\Browser Recorder v5.4\` → verify on-disk sizes with `device_list_dir`.

---

## 🟢 ACTIVE NOW — approach #2 (chunked-segment near-live) on the Browser Recorder v5 foundation — DECISION LOCKED (Jim, 2026-12-19)

**⛔⛔ THE #11-FAILURE LANDMINE — DO NOT TRY TO ELIMINATE THE FIRST-SEGMENT PAUSE (Jim, 2026-12-19: "10 failures because of an obsession to simulate streaming and start playing right away").** In #2 a segment is playable ONLY after it is a COMPLETE file (header + duration). Therefore playback of segment 1 **cannot begin until segment 1 finishes recording** → there is a **mandatory, permanent startup delay of one segment length.** THAT DELAY IS THE DESIGN, not a bug. Every prior Claude failed by trying to shave it ("start playing the first one as it records") — which means playing an unfinished file = **live-MSE = #3 = the whole bug catalog.** The pause is the wall between #2 (works) and #3 (fails); killing it = abandoning #2. **The ONLY knob is segment length** (shorter = smaller startup delay + closer to live, never zero). v5.1 rule, non-negotiable: **record segment 1 to a complete file → THEN start playing → stay exactly one segment behind, continuously.** No instant-start, no simulated streaming, no peeking at a half-written segment.

**✅ CORE MECHANISM PROVEN (headless, `/home/claude/seg_test/`):** restart-MediaRecorder-per-segment (`r.start()` no timeslice → `setTimeout(r.stop, N)` → `onstop` saves the complete blob → start the next) yields **complete standalone .webm segments** — 3 × ~1.5s, 45–47 frames each, ffprobe duration present, **0 decode errors.** Each segment is independently playable. This is the engine for move #1.

**THE DECISION (Jim):** go **#2 — record in short segments → serve each finished segment → play back-to-back** — built on **Browser Recorder v5** (the proven record-whole-file-then-serve engine). NOT #3 (true live / MSE / WebRTC — parked; every bug lived there). The three models + why #2: CLAUDE.md CURRENT STATE.

**THE BASELINE (proven flawless on Jim's REAL Edge over the LAN) — `Browser_Recorder_v5_2.zip`, extracted `/home/claude/baseline/`:**
- `index.html` (recorder, :8823): `getDisplayMedia`→`MediaRecorder`, `ondataavailable` **accumulates ALL chunks**, on Stop `new Blob(chunks)` = the COMPLETE file → `POST /save` (verifies full length, commits).
- `transport_server.py` (LAN, :8824): serves `recordings/*.webm` as a **static file with full HTTP Range** (`Accept-Ranges`, `206`, `Content-Range`) to a plain **`<video controls src>`** on another machine. Threaded; `lan_ips()` prints the address.
- **WHY IT WORKS:** a **finished, seekable file** played by the **native `<video>` element** + Range — the most battle-tested media path (complete EBML header, real duration, random access). **None of the live-MSE gotchas touch it** — that's the whole point.

**WHY #2 (not #3):** #2 is **#1 in a loop** — each segment is a COMPLETE file played the exact native way v5 proved, so it inherits ZERO live-MSE bugs (late-join keyframe freeze, background power-pause, fetch sniff-buffer 1-chunk stall, audio-gesture-gate — ALL live only in #3). The one new problem is the **seam** between segments — a native-video technique, not MSE.

**THE SEAM FIX — double-buffer two `<video>` elements:** A plays the current segment while B silently `preload`s the next; at A's `ended`, show B + start A loading the one after. The join lands on an already-buffered ready file → blip shrinks toward invisible, still 100% native video + Range (the HLS idea, no MSE/HLS.js dependency).

**#2 MOVE-QUEUE — v5.1 BUILT + DELIVERED 2026-12-19 to `C:\Users\dc958\Downloads\Browser Recorder v5.1\` (source `/home/claude/v51/`): `segment_server.py` + `index.html` (recorder) + Start bat + README. One server on the VM: `/` recorder, `/watch` player (embedded), `/seg` POST, `/manifest`, `/seg/<name>` Range, `/played` delete. Port 8825, 3s segments.**
1. [x] **Segmenting recorder** — restart-MediaRecorder-per-segment, real content via `getDisplayMedia` + tab audio, Start-broadcast gesture, POST each `seg-NNNNNN.webm`. (Core proven in `seg_test/`.)
2. [x] **Serve segments + manifest** — reuses v5's Range transport verbatim (206/Content-Range confirmed); `/manifest` ordered list.
3. [x] **Double-buffered player** — two `<video>`, preload-next, swap-on-`ended`, **Start button** (Jim: Win10 needs the gesture every time), **one-segment startup wait honored**, and **auto-deletes each segment after it plays** (Jim's directive; `/played` → server `os.remove`). Headless-proven (playback stubbed): plays in order, deletes each, manifest ends empty, 0 JS/console errors. *Real video decode + seam smoothness = Edge's proof.*
4. [x] **PROVEN ON REAL EDGE OVER THE LAN 2026-12-19.** Reached once Jim used the **same VM IP as v5's :8824** (only the port changed). ⚠ **LANDMINE: `lan_ips()` auto-prints the internet-route adapter's IP; the VM is multi-homed, so the printed `/watch` IP is often NOT the one the Win10 fleet can route to** — always use the known-good v5 VM IP. Playback worked; blips at each ~4s seam were "pretty bad" but instant-recover.
5. [~] **v5.2→v5.3 2026-12-19** (`Browser Recorder v5.2`, source `/home/claude/v52/`) — three seam/buffer fixes, server + control-flow proven, **seam smoothness = Jim's Edge test (OPEN GATE)**:
   - Recorder: **restart next segment BEFORE uploading** the finished blob (`onstop`) → lost footage between segments drops from a whole upload to a few ms. (v5.1 bug: `await fetch` then restart = every upload's worth of footage thrown away.)
   - Player: **real buffered queue, `LEAD=3` segments (~10-12s) before start + stay that far behind** (Jim's "increase the buffer" ask) → a decoded next segment always in hand. Proven: waits for 3, ordered advance, auto-deletes played, holds 3-behind.
   - **v5.3 FIX (Jim: "start button not working"):** v5.2's player named a function `top()`, clobbering browser built-in `window.top` → fatal parse error → Start handler never attached. Renamed `top`→`front`, `status`→`showStatus`. Headless click now fires (Node missed it; real browser caught it). **Don't name top-level JS `top`/`status`/`name`/`open`.**
   - Player: **primed swap** — both `<video>`s keep decoding (opacity, not display:none); next revealed only after its first frame paints → kills the black flash.
   - Two knobs exposed: `SEG_MS` (recorder, segment length) + `LEAD` (player, buffer depth). Total delay ≈ LEAD × (SEG_MS + a bit).
6. [x] **ACCEPTED by Jim 2026-12-19** after a long play stretch on real Edge over the LAN: perfect performance, no visible transitions, A/V in sync, quality matches source. Approach #2 is PROVEN COMPLETE. Residual content gap between segments is invisible at `LEAD=3`/`SEG_MS=3000` — no tuning needed. If ever revisited: if seams still show, raise `LEAD`/`SEG_MS` or add a short crossfade; the residual content gap between independent segments is intrinsic to #2 (only a dual-overlap recorder would remove it — don't, yet).

**DO NOT:** resume the live-MSE `/home/claude/pipe/` (#3, parked — bug catalog in CLAUDE.md); trust headless Chromium as proof; add MSE/HLS.js unless #2's native double-buffer genuinely can't hide the seam. **Keep each piece diffable against the proven v5 native path.**

**THE ANALYSIS Jim asked for (why finished-file-native-video beats live-MSE):** native `<video>`+Range (v5/#1/#2) = complete file, real duration, native seek → no keyframe / background-pause / sniff-buffer / audio-gate problems, ever. Live-MSE (#3) = Infinity duration, append-only, keyframe-disciplined → every one of those gotchas. **The bugs are a property of LIVE-MSE, not of video-over-the-LAN.** v5 avoids them by not streaming live; #2 keeps that same native path and just loops short finished files.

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
