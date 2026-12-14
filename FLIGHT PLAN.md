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
1. **Boot Shield11-2** (the VirtualBox linked clone of the golden Shield 11), confirm its own IP, RDP into it
   from a 2nd Win10 → prove two simultaneous seats. *(last bench gate before the
   multi-seat section can be written. Needs Jim's hands on the HP — I guide, he drives.)*
2. **Write the multi-seat section of `Have Your AI Read This First`** once move 1 is
   proven. *(the manual's one known gap.)*
3. **Finish the Taster purge in the last 2 Drive PDF interiors** (anchor guide is done):
   `RDP Compatibility Settings v5.pdf` has one cosmetic "Taster" line in its intro and is
   **connector-locked** to me — render a clean v6 with `graphics/md_to_pdf.py` and have Jim
   swap it (low priority, one line). `Shield 11 - Build Guide v0.1.pdf` interior needs **Jim's
   source file** (title's done; the screenshot pages still say Taster).

## PARKED / LATER (not next, don't lose)
- Pressure-test the **reverse-RDP seal** (redirection-off) against a *popped* Shield 11 VM
  attacking back down the session at the Win10 client — is the seal the whole wall or
  just the easy 80%? Resolve before it ships to a crew.

## JUST FINISHED (trail for a fresh Claude)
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
