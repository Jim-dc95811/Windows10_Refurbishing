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
- **TRACK 2 — KEEP FROZEN, BEHIND A WIN11 VM (don't wipe).** Preserve the Win10 exactly as-is, airgap it
  (static IP / dead-end gateway / IPv6 off), and let it **RDP into a disposable bridged Win11 Pro VM**
  for safe internet. The Win10 renders nothing from the web; the throwaway VM takes all the risk.
  **Anchor guide: `Have Your AI Read This First`** (the VM/RDP build manual). This is the **active front.**

One line: Track 1 = *start the machine over for one new job (wipe)*. Track 2 = *keep it exactly as it
is, make its internet safe (don't wipe)*.

**Shared, proven infrastructure both tracks lean on:** the **dead-end-gateway airgap** — a static IP
with a blank/dead-end gateway and IPv6 OFF, so the box has no route off its own subnet. Host-enforced,
not a firewall rule to trust. (The security reasoning, red-teams, and the whole road to Track 2 live in
`10-11 Buddy System.md`, `The Switchboard and the Sausage.md`, `The Owned Canvas.md`, and `HISTORY.md`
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

**Active front: Track 2 — Double-Duty Shield 11, delivered by RDP into a bridged Win11 Pro VM.**
(*Double-Duty* = one capable host does its owner's normal work AND hosts the VMs; *Shield 11* = the
throwaway Win11 VM that meets the dangerous internet so the frozen Win10 never does.)
Delivery is **stock `mstsc` RDP into the VM** — one Microsoft-synchronized stream (video+audio+input), so
there's nothing to re-sync. (The whole go2rtc / MJPEG / Party-PC browser-broadcast approach is **dead** —
RDP superseded it; see `HISTORY.md` before re-opening it.)

**Where it stands (2026-12-13 night):** the Track-2 architecture is now captured in the **baseline system
drawing** (below) — the **Shield 11 Kit**, a 2-router pod that drops the Win10 fleet behind **Router 2** on
its own `10.77.x` LAN. Its genius, and the whole pitch: **all stock gear**, and the entire airgap is **one
change** — Router 2's WAN set static with a blank gateway (DHCP would hand it a working gateway). Everything
else — the edge router's DHCP, the VMs' DHCP leases, stock NAT hiding the fleet, Wi-Fi — is factory default.
This is how the product packages: **pre-configured group kits sized by how many VMs the host can run** (the
customer gives one static WAN IP → plug-and-play). The mechanism, true wiring, and DHCP-vs-static logic are
all proofed in the drawing. The bench gate below (prove 2 simultaneous RDP seats) is the remaining step
before the multi-seat manual section.

- **Bench host:** HP Pro Tower 290 G9, i3-13100 (4c/8t), **now 32 GB RAM** (upgraded from 16 GB → the
  multi-seat gate is cleared). RAM is the hard ceiling (how many VMs can be ON); CPU is the soft ceiling
  (how many can be busy at once). ~5–6 GB per Win11 VM + ~4 GB host.
- **Multi-seat (the open bench item):** `Shield11-2` created as a VirtualBox **linked clone** of the
  golden Shield 11 (MAC policy "generate new", Bridged; the live VirtualBox machine is still named
  `TasterVM2` on the HP — rename it there too if you want them matching). **PENDING: boot it, confirm
  its own IP, RDP in from a 2nd Win10 → prove two simultaneous seats.** That's the last gap before the
  manual's multi-seat section is written.
- **RDP settings bible banked:** `RDP Compatibility Settings.md` (source) / `RDP Compatibility Settings
  v6.pdf` (Drive). ⚠ **Key landmine — VirtualBox bug #799: a Win11 guest HANGS AT BOOT with exactly 2
  vCPUs** on a Win11 host in WHPX/NEM mode (= Windows' own hypervisor is hosting VirtualBox — Hyper-V/VBS/Core Isolation on; VBox flags it with a green-turtle icon); 2 and 6
  hang, 1/3/4/5/7 boot — **use 4.** Also locked there: **5 GB RAM + 4 vCPU per VM**; the reverse-RDP
  **seal** (clipboard/drive/printer redirection OFF, so a popped VM can't attack the Win10 client back
  down the session) **is set in the `mstsc` GUI, no `.rdp` files**; guest never sleeps; browser
  graphics-acceleration OFF (the ugly-web-text fix); rename each clone (NetBIOS clash); VRDP stays OFF
  (it's VirtualBox's own console-mirror with a broken 22,050 Hz audio channel, NOT a remote-desktop
  host — we RDP into the guest's own Windows instead; detail in `RDP Compatibility Settings.md`).
- **Site is LIVE** at <https://jim-dc95811.github.io/Windows10_Refurbishing/> (Pages → main → /docs;
  confirmed 2026-12-13). Source in `docs/`.
- **⭐ BASELINE SYSTEM DRAWING (canonical, 2026-12-13):** `graphics/shield11_kit_diagram.html` (source) →
  **`Shield11 Kit Diagram.png`** on Drive (id `1rrumTqX2kl2SquWPYc-y9DUXaiiurrL1`). The Track-2 / Shield 11
  Kit architecture on one page: all **stock gear**, the Win10 fleet behind **Router 2** on its own
  `10.77.x` LAN, and the single change that *is* the whole airgap — Router 2's **WAN set STATIC with a
  blank gateway** (DHCP would hand it a working gateway). The Win11 VMs are **DHCP from the edge router**
  (so they get a gateway + full web, by design); each Win10 RDPs to its own VM. True per-device wiring
  (no T-cables), fleet is a Wi-Fi star off Router 2. Regenerate by rendering the `.html` to PNG with
  Playwright (2×), then re-export and replace it on Drive.
- **Drive deliverables folder** (`19zilHZU…`, Jim-owned, where the site's download buttons point) holds
  9 files incl. **both anchor guides**, the field guide, the Shield 11 Build Guide v0.1, the Double-Duty
  concept, the airgap + buying-chart PNGs, `RDP Compatibility Settings v6.pdf`, and the **baseline system
  drawing** `Shield11 Kit Diagram.png`.

**Genuinely open right now:** (1) the 2-simultaneous-seat RDP proof on the bench; (2) write the
`Have Your AI Read This First` manual's multi-seat section once (1) is proven. *(The Drive folder's
sharing was an open item; verified 2026-12-13 as `reader / anyone / anyoneWithLink` — closed.)*

---

## THE MAP — where everything lives

- **Deep docs (read the one your task touches):** `VISION.md` (the why) · the two anchor guides
  (`Repurpose an Old Win10 PC - With Your AI`, `Have Your AI Read This First`) · `RDP Compatibility
  Settings.md` (the Shield 11 settings bible) · `Win 10 App Ideas.md` (Track-1 kiosk/broadcaster
  catalog) · `Universal Display Engine.md` + the `Universal Display Engine/` build (Track-1 payload) ·
  `10-11 Buddy System.md`, `The Switchboard and the Sausage.md`, `The Owned Canvas.md`, `middleman.md`
  (Track-2 security reasoning + the road to RDP — reasoning/history, not current build).
- **`HISTORY.md`** — dated session logs, dead branches (go2rtc/broadcast/Party PC, Video Cabinet, the
  UDE build log), superseded framings, the pitch jar. Read only when digging.
- **`START HERE - paste on resume.md`** — the orientation prompt Jim pastes on resume.
- **Baseline system drawing:** `graphics/shield11_kit_diagram.html` → `Shield11 Kit Diagram.png` (Drive)
  — the canonical Track-2 / Shield 11 Kit architecture picture; see CURRENT STATE for what it shows and
  how to regenerate it.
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
