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

## NEXT MOVES (in order)
0. **MASTER SYSTEM TECHNICAL REFERENCE PDF (in progress, 2026-12-14)** — modeled on Jim's P25 "Wizard Eyes
   Only" reference. Source `graphics/win10_technical_reference.html`, rendered Letter via Playwright
   (`scratchpad/render_ref.py`; Inter/Inter Display + DejaVu mono, navy+gold house style). **Cleanly divided
   into TWO self-contained routes** (Jim's call + names): thin shared front (cover / how-to-read / contents /
   acronyms / **Part A · the fork**), then **Section One · Repurpose** and **Section Two · Shield 11**, then
   shared appendices. **STYLE PROOF delivered** (front matter + Part A + Section One opening) — awaiting Jim's
   nod on the look. **Then fill:** R1-R6 (Repurpose: clean install/Rufus, before-the-freeze, freeze, UDE +
   kiosk payloads, landmines) + S1-S11 (Shield 11: the idea, the canonical drawing, static-WAN/blank-gateway,
   WAN-to-LAN rule, switch offload, MAC-block failsafe, physical tier, VM&RDP build, double-duty, sizing/kit,
   landmines) + Appendices A-D. **Wrap in the existing drawings** (canonical kit JPG, double-duty, buying
   chart, vbox shots, dead-end-gateway + frozen-in-time pictograms, WAN-to-LAN flip) + new vector diagrams.
   Pull real detail from `RDP Compatibility Settings.md`, `VISION.md`, the two anchor guides, `Universal
   Display Engine.md`. Render → deliver → Jim puts on Drive. *(Note: old `shield11_technical_reference.html`
   is the DEAD Party-PC/MJPEG approach — do NOT build from it.)*
1. **Boot Shield11-2** (the VirtualBox linked clone of the golden Shield 11), confirm its own IP, RDP into it
   from a 2nd Win10 → prove two simultaneous seats. *(last bench gate before the
   multi-seat section can be written. Needs Jim's hands on the HP — I guide, he drives.)*
2. **Write the multi-seat section of `Have Your AI Read This First`** once move 1 is
   proven. *(the manual's one known gap.)*
3. **Two Drive follow-ups for Jim:** (a) clean `RDP Compatibility Settings v6.pdf` is now on Drive —
   Jim deletes the old connector-locked `v5.pdf` (still has the one Taster line; I can't trash it).
   (b) `Shield 11 - Build Guide v0.1.pdf` interior needs **Jim's source file** (title's done; the
   screenshot pages still say Taster).

## PARKED / LATER (not next, don't lose)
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
