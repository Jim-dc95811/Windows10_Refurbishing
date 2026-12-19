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

**⭐⭐⭐ STATUS 2026-12-19 (LATEST — ★★★ APPROACH #2 PROVEN COMPLETE. Jim, after a long play stretch on real Edge over the LAN: "you have invented a new way to distribute high quality video and audio in sync, from a browser to another browser on the LAN. Perfect performance, no visible transitions, quality matches source." Built on Browser Recorder v5. Move-queue: `FLIGHT PLAN.md`.):**
> **★ v5.3 = the PROVEN, ACCEPTED playback build; v5.6 is the live build** (`C:\Users\dc958\Downloads\Browser Recorder v5.6\`): v5.4 added a real "behind live: N · session low: M" readout; v5.5 added the VM `.bat` auto-opening the recorder page; **v5.6 added the CUSHION GOVERNOR that fixes the slow creep.** THE CREEP (now diagnosed + fixed): Jim's long run confirmed behind-live drifts 2→1 over ~12 min (player ~<1% faster than recorder); at 0 the seam underruns → the rare glitch; a refresh reset it. **The governor**: when behind-live ≤1, slow playback to 0.97× (3%, imperceptible) to rebuild; at ≥2, full speed. **ONE-WAY — only ever slows, can NEVER skip/glitch, worst case = a hair of latency.** Keeps behind-live ~1↔2, never 0. Touches ONLY `playbackRate` — record/buffer/swap/delete path byte-for-byte unchanged; verified in a real browser. Readout shows `· holding (0.97×)` while correcting. HARDENING PASS (two cold agents; Claude LEAD); remaining optional fixes (A error-handler, B multi-viewer) HELD — not in Jim's observed failure path. Full detail: `FLIGHT PLAN.md` → "HARDENING PASS". **Jim's steer: it's near-perfect, change very carefully, leave the rest alone, he's nervous (witnessed the creep once).** THE CREEP: over a long run a few transition glitches slowly appear; a Win10 tab refresh clears them → steady. Both agents converge on the cause: the player runs slightly faster than the recorder (a ~0.22s pre-roll per swap + sub-3s segments), so the `LEAD=3` cushion slowly erodes toward the live edge and seams glitch as it nears 0; refresh resets the cushion. **v5.4's readout is the gauge to CONFIRM it before any timing fix** — shows real `behind live: N seg` + `session low: M`; if low hits 0-1 when glitches appear, drift is confirmed. **All actual fixes are HELD pending Jim's behind-live data** (don't size a timing correction blind on a near-perfect build). Full synthesis + held fixes + agent findings: `FLIGHT PLAN.md` → "HARDENING PASS". The chunked-segment broadcaster works end to end: VM browser → LAN → Win10 browser, A/V in sync, no visible seam, quality = source, stable over a long stretch. This is the deliverable the Magic Cabinet / Track-2 video-over-LAN problem needed. ~10-12s behind live by design (the `LEAD=3` cushion); that latency is the trade for the perfection (it is #2, record-then-serve, NOT the #3 true-live holy grail, which stays parked — "serious software, don't hand-roll"). Tuning knobs if ever wanted: `SEG_MS` (index.html, segment length) + `LEAD` (player, buffer depth; delay ≈ LEAD×(SEG_MS+~1s)). The build: (`C:\Users\dc958\Downloads\Browser Recorder v5.3\`, source `/home/claude/v52/`, port **8825**). v5.1 reached the Win10 box and played near-live; blips at each ~4s seam were bad-but-instant-recover. v5.2 added three seam/buffer fixes but its Win10 Start button was DEAD: a player function named `top()` collides with the browser built-in `window.top` → `SyntaxError: Identifier 'top' has already been declared` → the whole player script failed to parse → the onclick never attached. **⚠ LANDMINE: never name a top-level browser JS function/const `top`, `status`, `name`, `open`, `length` etc. — they clash with `window.*` built-ins; `top` throws a fatal parse error.** My Node sim missed it (Node has no `window.top`); **headless Chromium caught it** (`pageerror`) — real-browser load+click test is worth running. v5.3 renames `top`→`front`, `status`→`showStatus`; headless click now fires (button hides, status advances, no errors). The three v5.2 fixes stand: recorder **restarts the next segment before uploading** (was: `await fetch` first = a whole upload of lost footage per seam); player **buffers `LEAD=3` complete segments (~10-12s) and stays that far behind** (Jim's "increase the buffer" ask); player **primed swap** reveals the next `<video>` only after its first frame paints (kills the black flash). Server + buffer/advance/auto-delete + the Start handler proven here; **seam smoothness is Jim's Edge test.** Two knobs: `SEG_MS` (index.html, segment length) + `LEAD` (player, buffer depth; total delay ≈ LEAD×(SEG_MS+~1s)).
> ⚠ **LAN-reach LANDMINE:** the server's `lan_ips()` auto-prints the **internet-route adapter's** IP, but the VM is multi-homed and the Win10 fleet reaches it on a different adapter — so the printed `/watch` IP is often unreachable. **Use the same VM IP that worked for v5 on :8824**, only change the port. ("Can't reach this page" with the firewall ruled out = wrong adapter IP, not a server fault.)


> **⛔⛔ SPECIAL RULE #1 — THE MOST IMPORTANT RULE OF ALL (Jim, 2026-12-19). NO CACHING FOR BROADCAST. FLOW-THROUGH ONLY.** Once the broadcaster starts, a chunk of data lives in RAM **only long enough to make it out of the broadcaster, then it is gone** — freed immediately, never accumulated, never kept as history. A broadcaster is a **pipe, not a bucket.** Break this and memory fills and the whole thing crashes. No seek-back, no replay buffer, no "just in case" cache — the Win10 side is forward-only (rewind/re-feed happens at the RDP level). Any design retaining more than the few chunks in flight is WRONG, rejected on sight. (Woodchipper model: chips blow straight through the chute and out; nothing piles up behind it.)

- **THE THREE DELIVERY MODELS (Jim framed, 2026-12-19) + the pick:**
  1. **Record whole → serve the finished file.** ✅ PROVEN (Browser Recorder v5). Native `<video src>` + HTTP Range. Rock-solid; cost = full delay (watch only AFTER recording ends).
  2. **★ CHOSEN — record in short segments → serve each finished segment → play back-to-back.** Near-live (~one segment behind). The HLS model. **Why it's the pick: it's #1 in a loop — every segment is a complete file played the PROVEN native way, so it inherits ZERO of the live-MSE bugs.** The one new problem is the seam, solved by **double-buffering two `<video>` elements** (A plays while B preloads the next; swap on `ended`). **⛔ THE #11-FAILURE LANDMINE (Jim: 10 prior Claudes failed here): DO NOT try to eliminate the first-segment startup pause.** A segment is playable only once it's a COMPLETE file, so playback can't begin until segment 1 finishes recording — a **permanent one-segment startup delay that IS the design.** Shaving it = playing an unfinished file = live-MSE = #3 = all the bugs. Only knob = segment length (shorter = smaller delay, never zero). **CORE MECHANISM PROVEN** (`/home/claude/seg_test/`): restart-MediaRecorder-per-segment → complete standalone .webm files, 0 decode errors.
  3. **True live, browser→server→screen (holy grail).** NOT pursued now — the live-MSE/WebRTC path where every bug below lived; "serious software, don't hand-roll."
  (SPECIAL RULE #1's flow-through/no-cache governs the **#3 live broadcaster**; #1 and #2 are record-then-serve and cache complete segments BY DESIGN — that's the point, not a violation.)
- **THE FOUNDATION = Browser Recorder v5** (Jim's upload `Browser_Recorder_v5_2.zip`; extracted `/home/claude/baseline/`). `index.html` records a tab via `getDisplayMedia`→`MediaRecorder`, **accumulates ALL chunks**, `Blob`→`POST /save`→verified complete file. `transport_server.py` serves `recordings/` with **full HTTP Range** (`Accept-Ranges`, `206`, `Content-Range`) to a plain **`<video src>`** on another LAN machine. Ports: recorder **8823**, transport **8824**. **This is the engine #2 extends** (record SHORT segments instead of one long file; serve each via this Range transport; play back-to-back double-buffered).
- **PARKED: the live-MSE "direct pipe" (#3 attempt, Pipe Test v2–v6, `/home/claude/pipe/`).** Do NOT resume it for #2. Its bug catalog — **ALL exist ONLY in #3 / live-MSE, NONE in the native-file path #1/#2 use:** late-join mid-GOP freeze (`rs=1`); video-only **background power-pause** (`rs=2 AbortError` → needs silent audio); **fetch-stream sniff-buffering** → receiver stalls at **1 chunk** on real Edge (`nosniff`+`TCP_NODELAY` attempted, unproven on Edge); AudioContext **gesture-gating** stalls a silent-audio recorder. Why finished-file-native-video beats live-MSE: FLIGHT PLAN "ACTIVE NOW".
- **⚠ TEST LESSON (hard-won today, do NOT forget): headless Chromium ≠ real Edge.** It buffers `fetch` streams differently AND auto-resumes AudioContext under `--autoplay-policy=no-user-gesture-required`, so it **MASKED** the 1-chunk stall and the audio-gate — I shipped "proven" builds that failed on Jim's Edge. For #2: **test each piece against the proven v5 native path, and treat real Edge as the only proof.** Claude CAN test MSE logic in headless (reproduced the freeze), but the live bugs surface only on real Edge.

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
