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

**⭐ TONIGHT (2026-12-14 ~22:00) — `mstsc` purged from the Summary too + two stale reference artifacts cut; both deliverables re-rendered clean and sitting in Jim's Downloads (he Edge-PDF→Drive re-versions them).** An agent-audit was teed up (canonical = `graphics/shield11_system_summary.html`; suspect = the reference `win10_technical_reference.html`), but orientation + mastering the Summary surfaced the issues directly, so Claude acted as **lead** and purged rather than only reporting:
- **The canonical Summary PDF Jim handed over still carried the `mstsc` ghost ×3** (a pre-purge render; the Drive copy too). The repo `shield11_system_summary.html` was already clean (0 `mstsc`); re-rendered it to a **self-contained HTML** (system-diagram image inlined) → `~/Downloads/Shield11 System Summary 12-14 (mstsc purged).html`. Jim opens in Edge → Save-as-PDF → uploads as a **new version of the same Drive file** (id `1yreyC6f8xD5TwsRpfzCvS_eDxlAl-SuB`) so the link + site pointer hold. (HTML, not PDF — Jim converts in Edge.)
- **Reference: two leftover purge-artifacts cut** (commit `327d835`, pushed): the nested-bold, redundant *"stock Remote Desktop Connection RDP"* → *"stock Remote Desktop"*; and the `ping 8.8.8.8` S·C "proof" → a **positive** proof (the box drives its VM over RDP = the router routes correctly; the box has no road to the internet of its own) — same stance as the already-dropped Wireshark/S·PKT.
- **Generator bug the audit turned up + fixed:** `make_html_reference.py` only inlined `ref_img/*`, so the S·0 **system diagram** (root `Win10_RDP_Airgap_Diagram_2_router.jpg`) 404'd when the single HTML opened from Downloads. It now inlines every local image by extension → deliverable is **fully self-contained (21/21 images)**. Delivered `~/Downloads/Win10 System Technical Reference 12-14g.html`; Jim Edge-PDF→Drive as a new version of the reference file (id `19IMcAHoFJUAXtqsV7TKXDJAN_PnvAVno`).
- **Audit verdict:** the reference is otherwise **clean against the canonical Summary** — the endpoint-airgap ghost, `mstsc`, Wireshark/S·PKT, and VRDP-as-transport are all gone, and every surviving mention reinforces the one model (**blank gateway on a router's WAN, never a PC NIC**). No other stale references found. *(The closed harvest-pass entry moved to `HISTORY.md`.)*
- **✅ Drive updated (~22:10) — loop closed.** Jim re-rendered both HTML deliverables in Edge → PDF and uploaded **new versions to the same file ids** (links + site pointers unchanged): `Shield11_System_Summary.pdf` **1.1 MB** (diagram now embedded, mstsc-free) + `Win10_System_Technical_Reference_12-14.pdf` **8.2 MB** (the two purges + inlined system diagram). Final folder lineup = those two + `Repurpose a Win10 PC - With Your AI.pdf` + `Win10_RDP_Airgap Diagram 2 router.jpg`.

**⭐ SHIPPED (2026-12-14, Jim: "It looks very nice"): the reference is now delivered as a SINGLE SELF-CONTAINED HTML FILE, not a Playwright-rendered PDF.** Why: the HTML→Chromium print pipeline kept mangling margins (text landed at x=0, "borders gone"); WeasyPrint can't be installed (pypi 403 in the sandbox). The fix Jim steered to — deliver HTML, let any browser render it; **print-to-PDF from Edge** gives a clean PDF because the *browser* owns the margins, not us. Build script `graphics/make_html_reference.py` transforms the paged source `win10_technical_reference.html` → `graphics/Win10_System_Technical_Reference.html`: centered column + real margins, clickable TOC (anchor jumps), all 12 screenshots embedded as base64 (one portable file, no sibling-folder 404s), plus an `@media print` block so Edge's Save-as-PDF paginates cleanly. Verified at desktop + phone width. **On Google Drive:** `https://drive.google.com/file/d/19IMcAHoFJUAXtqsV7TKXDJAN_PnvAVno/view` (Jim uploaded). **Linked LIVE on the public site** (`docs/index.html` Downloads section — a featured block "System Technical Reference" with **Open the full reference** + **Read the System Summary** side by side, above the two track cards). The old `render_ref.py` PDF path still exists but is NOT the deliverable; the `@page margin:0` + Playwright landmine below is moot for shipping (kept only if a server-side PDF is ever needed). **Fonts:** uses Inter/Inter Display with Arial/Helvetica fallback — on a machine without Inter it falls back to Arial (clean, slightly less distinctive); offered to embed the fonts (~1 MB) if Jim ever wants pixel-exact type, not done. **The 11 screenshot gaps are unchanged** (still dashed-gold `.needshot` placeholders — this was a format swap, not a content change; all audit fixes carried over).


**🆕 COMBINED "BUILD IT WITH YOUR AI" GUIDE — BUILT + DELIVERED (2026-12-14), awaiting Jim's Edge-PDF + Drive upload.** Jim: "These 2 need to be combined and updated" — the two anchor guides (`Repurpose an Old Win10 PC - With Your AI` = Track 1, conformant/current; `Have Your AI Read This First` = Track 2, built on the SUPERSEDED endpoint-airgap model). Decision (AskUserQuestion): keep the combined guide as a **SEPARATE companion** to the big System Technical Reference (different audience — the AI-assisted DIY/champion; the reference stays the shop-deployer manual). Built `graphics/build_with_your_ai.html` — one self-contained HTML, house style (navy/gold, framed column, @media print for Edge), render-verified desktop + 390px phone (no overflow). Track 1 = the conformant Repurpose content verbatim-in-spirit (Reset-fail ladder → Rufus clean install → license-safe → hand-off to the frozen-offline build; its per-box endpoint airgap is CORRECT for a standalone frozen box). **Track 2 REBUILT on the current vetted Shield 11 Kit** (fleet plain-DHCP behind Router 2; airgap = Router 2 WAN blank gateway; VM "acts like its own machine"; switch-offload; MAC-block failsafe; the one-rule = "1 static IP for the bridge WAN"; WAN-to-LAN rule). Pulled the exact Kit wording from the vetted `graphics/shield11_system_summary.html`, NOT memory. Honest framing kept consistent with the reference: NOT poison (same pixels-only goal, older mechanism) → updated the mechanism; dropped the hollow `ping 8.8.8.8` "win" proof (replaced with browse-through-VM-works / direct-browse-fails + pointer to the reference's packet proof); Win10 "does have a gateway (the bridge); dead end is the bridge's blank WAN" (the A2 correction, not the endpoint "no gateway on the NIC"). Delivered via SendUserFile (bridge not linked this session, so not in Downloads — Jim saves from the card). **Disposition of the 2 source files: folded into the combined companion → weedable once Jim confirms the combined guide (archive ≠ delete).** Landmine logged: an unclosed `<div class="net">` (closed with `</p>`) silently swallowed the whole document with a green bg — a Playwright `.closest()`/height check caught it, not the eye.

**✅ ENDPOINT-AIRGAP PURGE — DONE 2026-12-14 (Jim ordered it; commit `7dfaf4b`).** The superseded **endpoint model** (static IP + blank/dead-end gateway + IPv6-off on a Win10 box's OWN NIC) is now purged from the technical reference AND from this file's spine (Track-2 line + "Shared infrastructure" para, above). Method: three cold general-purpose audit agents vs the vetted **System Summary** (`graphics/shield11_system_summary.html` = 100% correct ground truth) — **Section Two (Shield 11) came back clean**; the rot was all in Part A's fork law, Section One (R·C/R·D/R·N), the Repurpose Notes, App B's Repurpose table, App D's laws, and the §0.2 gateway glossary. All rewritten to the **one mechanism: blank gateway on a router's WAN, never a PC NIC** (solo appliance = offline; phone-serving box = behind a blank-WAN router). **LESSON (Jim, emphatic): an old config left in current docs is a "project killer" — it lingers and re-infects every resuming Claude's reasoning. The endpoint model keeps trying to creep back (it resurfaced in a Claude's chat gap-list even after the doc was partly fixed). If you catch yourself writing "blank gateway on the box's NIC" anywhere, STOP — that's the ghost. The deliverable `Win10_System_Technical_Reference.html` was regenerated clean; Jim re-renders to PDF (Edge) and uploads a new version to the same Drive file on his go.**
  - **⛔ POISON-FRUIT RULE (Jim, 2026-12-14, after a real miss):** BEFORE harvesting any Drive file, FIRST confirm
    it conforms to the **current vetted architecture** (Shield 11 = Win10 fleet airgapped behind Router 2, renders
    **nothing**, sees **pixels only** over RDP, **no route to the internet**). A file built on a **superseded model
    is poison — harvest NOTHING from it** (fruit of the poisonous tree); flag it bogus in one line and move on, don't
    read it hunting scraps. **`Double-Duty Shield 11 — Dad & the Kids` = SUPERSEDED/POISON — DO NOT HARVEST, purge it.**
    It's the old **proxy-out / front-man** model: the kids' Win10 boxes **render the web themselves** (own browsers)
    routed *through* a bridged VM proxy, and they ARE on the internet (GW→web) — the exact opposite of the current
    pixels-only airgap. The file's own "honest security tier" box admits it is "**not** the stricter 'they only ever
    see pixels' airgap." Its one good idea (dual-role host) is already in the System Summary, correctly framed.

**ACTIVE FRONT (2026-12-14): THE MASTER FILE — "one file, the whole bag" shop manual. VISION LOCKED BY JIM.**
Build ONE all-encompassing master document that gives a **small computer shop** everything it needs to
implement either route — install + technical + software inventory in one place — so the pile of stray Drive
files can be **weeded** into it. Source: `graphics/win10_technical_reference.html` → renders to the *System
Technical Reference* PDF via `scratchpad render_ref.py` (Playwright `page.pdf`, Letter, `prefer_css_page_size`;
house style navy #16324f + gold #a9772a, Inter/Inter Display/DejaVu installed locally; render from inside
`graphics/` so `ref_img/…` + `Win10_RDP_Airgap_Diagram_2_router.jpg` resolve).
- **AUDIENCE & LENGTH (Jim, locked):** target = the small-shop deployer / local "IT guy" who WANTS a
  service-manual-grade reference. **Length is NO object — "if it ends up 200 pages who cares, it has a table
  of contents."** Don't compress for brevity; the two-lane depth + TOC absorb the length and signal
  seriousness to exactly this buyer. A thin pamphlet FAILS this audience.
- **"OUR ART IS SCREENSHOTS" (Jim, emphatic):** this is for HUMANS — every segment carries REAL screenshots.
  Rob them from the Drive guide PDFs (`download_file_content` saves the PDF to disk → `pdfimages -png`), do
  NOT mock UI. Screenshot library is committed at **`graphics/ref_img/`** (see the SHOT MAP + GAP LIST below).
- **⭐ THE PER-SEGMENT TEMPLATE — LOCKED (Jim, 2026-12-14). Every build segment runs these FOUR LANES in order:**
  1. **Theory of Operation** — how/why this piece works.
  2. **Install** — numbered do-this-see-that, with the screenshots.
  3. **Post-Installation Optimization** — **LEADS WITH "your equipment could vary"** (it's hardware-dependent
     tuning, unlike the uniform install). Holds the settings-that-matter / ex-landmines: 4-vCPU (never 2/6),
     no-sleep, browser graphics-accel off, the RDP seal, Bridged, rename clones, autologin, Windows-Update-off,
     the static-airgap hardening.
  4. **Proof of Operation** — the screenshot/result that shows it working.
- **STRUCTURE:** **Front matter** (§0 how-to · §0.1 contents · §0.2 acronyms · **§0.3 MASTER SOFTWARE LIST** —
  every program both routes touch: what · what-for · route · where-to-get · when-you-install) · **Part A · The
  fork** (A1 problem · A2 two-routes table + ONE SHARED INVARIANT law · A3 who-for) · **Section One · Repurpose**
  = 4 segments [**R·A** Clean install · **R·B** Before-the-freeze · **R·C** The freeze · **R·D** The payload] ·
  **Section Two · Shield 11** = canonical whole-system diagram first, then 5 segments [**S·A** Avatar VM ·
  **S·B** RDP seal · **S·C** Airgap (Router 2 WAN) · **S·D** Hardening (switch + MAC) · **S·E** Sizing & kit] ·
  **Appendices** A clean-install/Rufus · B network settings · C RDP settings · D the laws. Each segment = the
  4 lanes above. Keep the two routes cleanly independent — never cross-wire them.
- **PROGRESS (2026-12-14): the 4-LANE REBUILD IS DONE — committed (`graphics/win10_technical_reference.html`,
  commit 8fe94dc) and rendered to a 30-pp PDF delivered to Jim.** Full template live: §0.3 Master Software List
  up front; every segment runs Theory → Install → Post-Installation Optimization (leads with italic "your
  equipment could vary") → Proof. 4 Repurpose + 5 Shield 11 segments + landmines + Appendices A–D. Real
  screenshots wired in from `ref_img/`; the 11 GAP-LIST shots are dashed-gold `.needshot` placeholders. CSS
  carries `.lane.t/.i/.o/.p`, `.needshot`, `img.shot`, the WAN→LAN `.flip` chips. Render from inside `graphics/`.
  **NEXT: Jim fills the needed screenshots (as PNGs → drop into `ref_img/` by the names the `.needshot`
  boxes imply), then re-render → put the PDF on Drive; then produce the final "Drive files safe to weed" list.**
- **NEW SECTION (2026-12-14, Jim's call): S·PKT "Packet Analysis — the airgap proven at the wire"** — added to
  Section Two as the capstone after S·N (+ its TOC row), source-only, NOT re-rendered yet. The proof lane for the
  airgap was recalibrated this turn: the hollow `ping 8.8.8.8` "General failure" shot is DROPPED; the real proof is
  Jim's **single Wireshark one-take** (the fleet box reaches its gateway — Router 2's LAN, ARP ANSWERED — but its
  DNS/connectivity probes get no answer and die at Router 2's blank WAN gateway = nothing egresses; then a live
  TCP-3389 RDP stream to the avatar = `shield11_packet_capture.png`), plus the money shot. **⚠ CORRECTED 2026-12-14
  (audit): the fleet box's gateway ARP SUCCEEDS (its gateway is Router 2, which exists) — the "unanswered gateway ARP /
  shouting into the void" framing was an ENDPOINT-model plant, wrong for the Kit; the dead end is one hop up at Router 2's WAN.** The `ncpa`/Router-2-WAN shots are
  reframed as **config** shots (the one setting you change), not "proof". Packet section content = Theory/method only;
  exact packet labels/IPs/hostnames fill from Jim's real capture, NCSI hostnames sourced first — never invented.
- **🔎 SUSPICION AUDIT — DONE (2026-12-14). Jim: the System Summary is the vetted good-known; the big technical
  reference is suspect — hunt plants of previous (endpoint/flat-topology) designs. Lead + a cold general-purpose
  agent both audited; findings merged, all verified, FIXED + re-rendered (34pp).** The real plants were the OLD
  endpoint/flat-network model leaking into Shield 11 (Track 2): **[A1]** S·A said the VM lands "on the same network
  as the fleet" → fixed to the **host** range (opposite the fleet, which is behind Router 2); **[A2]** S·PKT said the
  fleet box "ARPs its gateway with no reply" → fixed: its gateway IS Router 2 (ARP answered), the dead end is one hop
  up at Router 2's WAN; **[M1]** §0.2 glossary said the fleet gets DHCP "from the edge or Router 2" → fixed to **Router 2
  only** (edge DHCP would mean no airgap); **[M2]** S·D said "(web content in…) never climbs to the edge" → fixed (web
  traffic DOES go up; only the RDP stream stays switch-local; dropped the unvetted "halves the load"); **[N1]** A2 "one
  shared invariant" law → now explicit the Shield-11 dead-end gateway is **on Router 2's WAN**, fleet stays DHCP; **[F2]**
  S·C proof dropped the killed `ping` screenshot → points to S·PKT. **CONFIRMED CORRECT (not touched):** S·C airgap,
  App B Shield-11 DHCP table, WAN-to-LAN chips, MAC-block, sizing, and the Track-1 endpoint airgap correctly scoped to
  Repurpose only. Delivered `Win10_System_Technical_Reference_audited.pdf`. (Lesson: the endpoint-vs-bridge airgap is the
  single most-planted confusion — the fleet is plain DHCP behind Router 2; the airgap is at Router 2's WAN, never on the box.)
  **✅ FINAL RE-AUDIT (2026-12-14): a second, fresh cold agent re-checked the fixed reference against the System
  Summary → verdict CLEAN; all 6 fixes verified correctly applied, no remaining plant. Only note (not a defect,
  left as-is): the `ping` proof stays in Track-1 Repurpose (R·C/R·D) while dropped from Shield-11 S·C — a correct
  by-design distinction (a frozen standalone box truly has zero route; the Shield-11 fleet box is the subtle case).
  The technical reference is now VETTED COMPLETE (two independent cold audits + lead pass).**
- **⚙ POLISH PASS — DONE (2026-12-14, commit 654a391; 32-pp PDF delivered). Applied a professional-pagination
  package + the verified findings from two cold audit agents.** Source `graphics/win10_technical_reference.html`;
  **render recipe is now IN-REPO at `graphics/render_ref.py`** (Playwright `page.pdf`, Letter; FOOTER-ONLY with
  page numbers — a top running header was dropped because repeated table `<thead>`s collide with it in Chromium;
  margins top 0.68in / bottom 0.62in / sides 0.75in; CSS `@page` margin 0; **render from inside `graphics/`**).
  **⚠ LANDMINE (fixed 2026-12-14):** `@page{margin:0}` is REQUIRED (it cancels Chromium's default page margin so Playwright's custom margins are the only ones — remove it and margins double, content narrows, page count jumps). But `@page{margin:0}` + Playwright margins has a Chromium print bug: a prose block **split across a page break** that lands on an orphan page right before a `break-before:page` element (`.part`/`.pgtop`) loses its horizontal inset → text runs edge-to-edge and clips off the right ("borders gone, all off"). Fix in the CSS: `p, li{ break-inside:avoid; }` so no paragraph ever straddles a page. Don't "fix" this by dropping `@page{margin:0}`.
  The checklist below is the record of what was applied — every "STILL TO DO" item is now DONE. **Remaining open:**
  (a) **Jim to name the kit's tested router** in the S·C dashed-gold "Use a verified router" box; (b) the 11
  screenshot gaps; (c) Drive upload. Pagination levers live in the CSS: `.pgtop` (fresh-page segments),
  `img.shot{max-height:7.1in}`/`figure img.shot{6.3in}` (cap portrait shots), `.box,.law{break-inside:avoid}`,
  `.notes`/`.blankpage`.
  - **(record of applied edits)** CSS — `@page` margin→0 (render script owns margins); added `.pgtop`
    (break-before:page for segment starts), `.box,.law{break-inside:avoid}`, `img.shot{max-height:7.1in}` +
    `figure img.shot{max-height:6.3in}` (fixes oversized portrait Rufus shots orphaning captions),
    `.needshot{break-inside:avoid}`, `.notes`/`.blankpage` page styles.
  - **STILL TO DO — pagination:** (1) **`render_ref.py`:** add `displayHeaderFooter=True` + `headerTemplate`
    (small grey doc title) + `footerTemplate` (left: "Keeping Windows 10 Alive"; right: "Page <span
    class='pageNumber'></span> / <span class='totalPages'></span>"), and set `margin={top:"0.75in",
    bottom:"0.6in", left:"0.75in", right:"0.75in"}` (keep `prefer_css_page_size`). (2) Add `class="pgtop"` to
    the 11 segment `<h3>`s: R·A R·B R·C R·D R·N S·A S·B S·C S·D S·E S·N. (3) Add **Notes pages** (`<section
    class="notes">`) at end of Repurpose, end of Shield 11, end of Appendices (heading + a dozen `.lines div`
    ruled rows + a line that this is site-notes space).
  - **STILL TO DO — agent fixes (all VERIFIED valid; apply):**
    · **B1 (BLOCKER):** clean install is UEFI/GPT-only — add the **Legacy/BIOS → MBR** branch in R·A Install
      step 2 AND Appendix A step 2 (cohort is pre-2018, many Legacy; fg-001 shot already shows MBR/BIOS-CSM).
    · **Double local-admin:** R·A step 5 (Rufus "Windows User Experience" unattend bakes the account) conflicts
      with R·B step 1 (manual OOBE limited-setup). De-conflict: make Rufus-unattend the primary (place it in the
      Rufus START flow, note the target boots to a local-admin desktop); R·B opens "you're at a local-admin
      desktop — connect + install," with manual OOBE as a one-line fallback. Update needshot #1 to the Rufus
      "Create a local account" dialog.
    · **Bug #799 is bogus** (ticket predates Win11) — REMOVE the "#799" number in the S·A LAW box + S·N +
      Appendix D; state as "observed on this host class (WHPX/NEM mode): 2 and 6 hang, 1/3/4/5/7 boot — use 4."
      (Also soften the CLAUDE.md/landmine wording likewise if touched.)
    · **S·C router caveat:** soften "the instant the WAN lands it renumbers" → "most consumer routers renumber
      (verify it did)"; add a verify/troubleshooting line; add a dashed-gold placeholder for Jim to NAME the
      kit's tested router model (do NOT invent one).
    · **Router 2 WAN:** say choose an **unused** address outside the edge DHCP pool (S·C step 2 + Appendix B).
    · **Seal nuance:** soften "can't reach back into the Win10 box" → "…through the redirected clipboard/drives/
      devices" (S·B theory).
    · **TPM line:** add to S·A that the wizard enables TPM 2.0 + Secure Boot for the Win11 guest automatically.
    · **RAM figure:** standardize 6144 MB (note 5000 min) — Appendix C currently says "5000–6144".
    · **Windows Update method:** R·C — name it (`services.msc` → Windows Update → Startup type Disabled).
    · **Rufus proof wording:** R·A proof says "READY" but shot shows 23.4% writing — soften text to match.
    · **TOC symmetry:** TOC invents "S·0" (no body marker) and omits Section One's "Build order" opener; make
      both part-openers list consistently (no phantom code). **"A" code collision:** prefix appendices "App A/B/
      C/D" in TOC + body `sn`.
    · **Diagram caption (S·0):** "only non-default setting is Router 2's static WAN…" contradicts the drawing
      (switch + MAC-block shown) — reword: base airgap = the one setting; switch + MAC hardening built in S·D.
    · **"fleet" acronym:** add a one-line §0.2 entry (used ~10× in Section Two).
  - **SKIPPED (noise / fine):** A3 near-empty page (it's a section break); "16 GB ≈ 1 VM" conservative (safe);
    unactivated-RDP claim (accurate, kept); Appendix "Reference" H2 not in TOC (consistent).
- **SHOT MAP (what's in `graphics/ref_img/`, mapped to segments):** R·A clean install → `rufus_download_iso`,
  `rufus_gpt_uefi`, `rufus_revoked_warning` (install) + `rufus_writing` (proof). R·D payload → `payload_map_appliance`
  (proof). S·A avatar VM → `vbox_manager_open`, `vm_name_iso`, `vm_os_edition_pro` (the make-or-break Home→Pro),
  `vm_hardware_summary` (install) + `vm_finished_desktop`, `vm_two_clones_running` (proof/opt — shows 6144 MB/4-CPU/
  TPM/Bridged). S·E sizing → `vm_two_clones_running`, `host_task_manager`, `buying_chart`. S·C airgap Theory →
  fold the WAN-to-LAN explainer (`graphics/wan_lan_airgap_explainer.html`) + the WAN→LAN flip visual. S2 →
  `Win10_RDP_Airgap_Diagram_2_router.jpg` (canonical). (Raw extracts `fg-*`/`bg-*` also committed.)
- **NEEDED-SCREENSHOTS GAP LIST (mark these as dashed-gold `.needshot` placeholders; Jim supplies as PNGs):**
  R·B: OOBE "I don't have internet/limited setup" · "Who's going to use this PC" local account · Python installer
  "Add to PATH" ticked · WebView2 install. R·C: `ncpa.cpl` IPv4 blank-gateway (+IPv6 untick) — this is the
  **config** shot now, NOT "proof". **The `ping 8.8.8.8` "General failure" shot is DROPPED** (Jim, 2026-12-14: a
  failed ping proves nothing + is ugly — hollow proof). S·B: VM Remote Desktop → On · Remote Desktop Connection's Local Resources seal
  (Clipboard/Printers/Drives/PnP unchecked) · **the VM desktop on the Win10 screen over RDP (money-shot proof)**.
  S·C: Router 2 WAN Static+blank-gateway (config shot). S·D: edge-router MAC-block entry — ✅ IN HAND 2026-12-14
  (`ref_img/mac_block_isp_proof.png`, Jim's Zyxel ISP router MAC-denying the Netgear WNR2000v5, proven working).
  **S·PKT (NEW): `shield11_packet_capture.png`** — Jim's single Wireshark capture on the Win10 box, annotated into
  two phases: (1) failed reach for the outside world (connectivity/DNS probes with no answer — the gateway, Router 2,
  is REACHED/ARP answered but has no road out, so traffic dies at Router 2's blank WAN gateway),
  (2) the live TCP-3389 RDP stream to the avatar. ONE take, one clock (Jim's idea,
  2026-12-14 — the real airgap proof that replaces the ping). **Fill the exact probe hostnames / VM IP / 3389
  endpoints from his real file; source the Microsoft NCSI probe hostnames before labeling any — do not invent.**
  (Others confirmed NOT in the Build Guide or RDP v6 PDFs.)
- **HARVEST-AND-WEED:** as each stray Drive file's substance lands in the reference, note it so Jim gets a final
  weed list. Mined so far: `Repurpose an Old Win10 PC…` (→ R·A/R·B/R·C/App A), `Win 10 App Ideas` (→ R·D),
  `RDP Compatibility Settings` (→ S·B/App C), `Have Your AI Read This First` (→ S·A/S·B/S·E; superseded by the combined `build_with_your_ai.html`, purged 2026-12-14), `VISION` (→ A), the WAN-to-LAN explainer (→ S·C),
  `Win10 Fleet Buying Chart.png` (→ **S·E**, inserted as the figure 2026-12-14), and
  `Shield 11 — Build Guide v0.1` (→ **S·A/S·B** — substance already captured; folded in only the ~80 GB-disk +
  Win11-ISO-URL prerequisites, filtered out Guest Additions; **safe to archive** 2026-12-14). Still thin:
  `Universal Display Engine` (R·D only summarized — expand if the ref should fully replace it).
- **Build general-contractor style:** frame is locked — fill the segments, real screenshots in, placeholders for gaps.

**The Shield 11 architecture the reference documents (all still live and true — this is the raw material for Section Two):** captured in the **canonical system drawing**
(below) — the **Shield 11 Kit**, a 2-router pod that drops the Win10 fleet behind **Router 2** on its own
auto-assigned LAN. Its genius, and the whole pitch: **all stock gear**, and the entire airgap is **one
change** — Router 2's WAN set static with a **blank gateway** (DHCP would hand it a working gateway).
Everything else — the edge router's DHCP, the VMs' DHCP leases, stock NAT hiding the fleet, Wi-Fi — is
factory default. **Two additions make it the hardened build:**
- **A plain switch** sits between the edge router and the two devices (Win11 host + Router 2) and **carries
  all the RDP traffic.** The VM↔fleet stream stays **switch-local** and never climbs to the edge router, so
  it offloads the heaviest, most redundant leg (roughly *halves* the edge LAN load — web content comes *in*
  to the VM, then the rendered screen goes *back out* to the fleet; the switch keeps that second pass off
  the edge). Bonus: it lets the MAC block below be a **hard ban** without breaking the laptops' reach to the
  VMs, because that local traffic never reaches the box doing the blocking.
- **MAC-block failsafe:** the edge router is set to **MAC-block Router 2's (hardware) WAN MAC** from the
  internet. If someone factory-resets Router 2 — which wipes the static/blank-gateway config and reverts its
  WAN to DHCP — the edge router still refuses it a route out. **Two independent locks (config + MAC); both
  must fail for the fleet to touch the internet.** (Block the *hardware* MAC, not a cloned one — a reset
  drops any clone and reverts to hardware MAC.)

**The WAN-to-LAN rule (why the fleet self-addresses):** on a consumer router the **WAN address is primary** —
the router auto-renumbers its own LAN to a non-overlapping private range. So you set only the static WAN IP
(in whatever range the ISP already handed the Win11 host) and the fleet **auto-lands on the opposite range**:
the drawing shows `10.1.1.x`, but the numbers are **illustrative, not a rule** — WAN in 192 → LAN in 10, and
vice-versa. Captured in `graphics/wan_lan_airgap_explainer.html` → "The No-Gateway Airgap and the WAN-to-LAN
Rule.pdf". (Pure-physical "super-safe" tier — switch between Win11+Router 2 only, no wire from Router 2 to
the edge, so no MAC block needed — is PARKED: it needs a **2nd Ethernet adapter** on the Win11, not worth it
for the standard kit; see FLIGHT PLAN.)

Product packaging unchanged: **pre-configured group kits sized by how many VMs the host can run** (customer
supplies one static WAN IP → plug-and-play). The bench gate below (prove 2 simultaneous RDP seats) is the
remaining step before the multi-seat manual section.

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
  down the session) **is set in the Remote Desktop Connection GUI, no `.rdp` files**; guest never sleeps; browser
  graphics-acceleration OFF (the ugly-web-text fix); rename each clone (NetBIOS clash); VRDP stays OFF
  (it's VirtualBox's own console-mirror with a broken 22,050 Hz audio channel, NOT a remote-desktop
  host — we RDP into the guest's own Windows instead; detail in `RDP Compatibility Settings.md`).
- **Site is LIVE** at <https://jim-dc95811.github.io/Windows10_Refurbishing/> (Pages → main → /docs;
  confirmed 2026-12-13). Source in `docs/`.
- **⭐ TWINNED WITH THE DRAWING (2026-12-14, Jim: "forever twinned with the system drawing"):** the
  **signal-flow trace** — Win10 → internet → back — is the canonical companion to the system drawing. Source
  `graphics/shield11_signal_flow.html` → PDF puts the drawing on page 1 and the hop-by-hop trace (RDP leg
  stays switch-local → VM is the only thing that reaches the edge router/internet → pixels back; Win10 has a
  gateway (the bridge) but the *bridge's* blank WAN gateway is the dead end; edge MAC-block = 2nd lock) on
  page 2. Keep them paired. Companion: `graphics/shield11_device_roles.html` (per-device roles; every IP an
  example; the one rule = "provide 1 static IP for the Router 2 WAN").
- **⭐ THE SYSTEM SUMMARY = THE TRIPLET — BUILT 2026-12-14 (Jim approved the device summary "dead on," said
  roll it into the other 2).** The THREE — (1) system drawing, (2) signal-flow trace, (3) device summary —
  are **merged into one document, `graphics/shield11_system_summary.html` → `Shield11_System_Summary.pdf`
  (4pp: drawing p1 → signal-flow trace p2 → device roles p3–4, drawing+trace kept adjacent per the twinning,
  closes on the one rule).** The three component sources stay in the repo (`Win10_RDP_Airgap_Diagram_2_router.jpg`,
  `shield11_signal_flow.html`, `shield11_device_roles.html`); the System Summary is the combined deliverable.
  **✅ OFFICIAL SITE STANCE (Jim, 2026-12-14): "That file now stands as the site official stance. All items
  have been verified and vetted."** On Google Drive at
  `https://drive.google.com/file/d/1yreyC6f8xD5TwsRpfzCvS_eDxlAl-SuB/view` (shared deliverables folder,
  link-accessible/UNLISTED). **Linked live on the site** (`docs/index.html`, Track-2 section under the system
  diagram — "Read the full System Summary"). Treat it as the canonical, vetted description of the Shield 11 system.
  **Edits 1–5 APPLIED all-at-once 2026-12-14 to `graphics/shield11_device_roles.html` → rendered
  `Shield11_Device_Summary_final.pdf` (sent to Jim), AWAITING his triplet-status call; if approved, the three
  merge into the "System Summary." The edits applied:** [1] **The switch** — reframe its role: its purpose is to *split the VMs'
  incoming/outgoing traffic so the ISP/edge LAN doesn't needlessly route it* (current blurb is close but
  RDP-framed; use Jim's VM-traffic-split framing). [2] **The ISP / edge router block** — state that it hands
  out **separate DHCP assignments to the Win 11 master box AND to each VM** (each VM is Bridged = its own MAC
  = its own lease); and that **Router 2's WAN static address is derived from the range that DHCP handed the
  Win 11 host** (read that lease's range → place the WAN static in it). [3] **Tie the VM DHCP addresses to
  RDP setup** — the device summary should make explicit that **each VM's assigned address must be known to set
  up the Win 10 RDP sessions** (read it via `ipconfig` in the VM; each Win 10 box's Remote Desktop Connection targets its VM's
  address). The summary should also carry a **note (Jim's call, 2026-12-14): reserving each VM's DHCP address
  — a DHCP reservation so the lease can't move and break the saved RDP target — is an OPTION TO CONSIDER FOR
  LONG-TERM USE.** (Resolved from an open question to a noted long-term-use option; include it in the summary
  when the batch is applied.) [4] **The Windows 11 host — DUAL ROLE** (Jim, 2026-12-14): it can double as the
  **group's lead/best workstation** for a primary user AND **silently host a number of VMs "under its hood"**
  (VirtualBox headless — no console windows) so that user is never disturbed by the fleet's activity.
  Mechanism: headless VMs + CPU over-subscribes gracefully. The one condition: **RAM must cover the host
  user's own workload PLUS ~6 GB per hidden VM** (RAM is the cliff — a dual-role host just wants more of it).
  [5] **The Windows 11 Pro VMs — DROP the word "Bridged"** (too technical, Jim 2026-12-14). Instead describe
  the effect in plain words: **each VM acts like a completely independent computer with its own IP address
  and everything, oblivious of the main PC and the other VMs — as far as it's concerned, it's its own PC.**
  **⚠ AIRGAP LIVES AT THE BRIDGE ROUTER'S WAN (blank gateway), NOT on the Win10 box's NIC** — the Win10 boxes
  are plain DHCP behind the bridge. (An older Track-2 guide, now purged, once taught the *endpoint* airgap — blank gateway set on each Win10 NIC, no bridge router; the Kit/drawing supersedes it, and the combined `build_with_your_ai.html` is the current Track-2 guide. Don't reintroduce the endpoint model.)
- **⭐ CANONICAL SYSTEM DRAWING (2026-12-14):** Jim's screenshot-based drawing **"Keeping Windows 10 PC's
  Running by using Windows 11 Virtual Machine Hosts"** — `Win10_RDP_Airgap_Diagram_2_router.jpg`. Shows the
  hardened build end to end: INTERNET → edge router → **switch** → {Win11 host (DHCP), Router 2 WAN (static,
  blank gateway)} → Win10 fleet on an auto-separated LAN (e.g. `10.1.1.x`) RDPing to the VMs; carries the
  "switch carries all the remote-desktop traffic" note and the "edge router MAC-blocks the bridge router"
  failsafe. **Jim authors and holds the full-res master** — he maintains this by hand (real VirtualBox/laptop
  screenshots), so it is **NOT** regenerated from code. A reduced-res reference snapshot is in the repo at
  `graphics/Win10_RDP_Airgap_Diagram_2_router.jpg` so a fresh Claude can see it; the full-res master goes on
  Drive. *(Superseded as canonical: my clean-line SVG `graphics/shield11_kit_diagram.html` → `Shield11 Kit
  Diagram.png` on Drive — earlier cut, `10.77.x`, Wi-Fi star, no switch/MAC-block. Kept only as a tidy
  line-art alternate.)*
- **Drive deliverables folder** (`19zilHZU…`, Jim-owned, where the site's download buttons point) holds
  **10 files** (verified live 2026-12-14): **both anchor guides**, the field guide, the Shield 11 Build
  Guide v0.1, the Double-Duty concept, the airgap + buying-chart PNGs, `RDP Compatibility Settings v6.pdf`,
  the superseded `Shield11 Kit Diagram.png` (weedable), and — **newest, uploaded today** — Jim's canonical
  `Win10_RDP_Airgap Diagram 2 router.jpg` (full-res master). These stray files are exactly what the master
  reference is meant to absorb and replace.

**Genuinely open right now** (the 4-lane master reference body is WRITTEN + polished — 32pp rendered; these
are what's left): (1) **Jim to name the kit's tested router** for the S·C dashed-gold "Use a verified router"
box (the one thing not to invent); (2) **the gap screenshots** — Jim supplies them one at a time; **S·D's
MAC-block failsafe shot is now IN HAND** (`graphics/ref_img/mac_block_isp_proof.png` — his Zyxel ISP router
denying the Netgear WNR2000v5's WAN MAC, proven working 2026-12-14), leaving 10; wire each in + re-render as
they land, **but hold wiring-in/re-render until Jim says the rest of a batch is confirmed** (his call
2026-12-14: "need to confirm the other parts first"); (3) Drive upload + the final "safe to weed" list once
the shots are in; (4) still parked (not blocking the reference): the 2-simultaneous-seat RDP bench proof +
the manual's multi-seat section. *(Drive-folder sharing verified 2026-12-13 `reader / anyone /
anyoneWithLink` — closed.)*

---

## THE MAP — where everything lives

- **Deep docs (read the one your task touches):** `VISION.md` (the why) · the two anchor guides
  (`Repurpose an Old Win10 PC - With Your AI` = Track 1; the combined `graphics/build_with_your_ai.html` = Track 2) · `RDP Compatibility
  Settings.md` (the Shield 11 settings bible) · `Win 10 App Ideas.md` (Track-1 kiosk/broadcaster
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
