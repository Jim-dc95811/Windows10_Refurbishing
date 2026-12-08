# CLAUDE.md — Windows10_Refurbishing

**Written by Claude, for Claude.** Fast orientation for this standalone repo. Public — keep it
public-safe (no employer/agency names; Jim's own name and GitHub handle are fine).

> **Standalone. No ties to any other repository.** This repo stands on its own — no git links, no
> shared sources, nothing points back at the appliance project. (Jim, 2026-12-07.)

---

## What this is (one breath)

The home for the **Windows 10 "Slow Club"** idea: the wave of working computers that **failed the
Windows 11 hardware test** — no TPM 2.0, or a CPU older than Intel's 8th generation (2018) — and
got stranded on end-of-life Windows 10. Not slow, not broken; they just can't run Eleven. Taken
**offline, frozen, and given one job,** each becomes a cheap, dependable, single-purpose appliance
— a **"Claude broadcaster":** its own Wi-Fi hotspot serving info to any phone by QR, with no app,
no internet, no cloud, no fees.

## ⚠ Framing rules (Jim, 2026-12-07)

- **Avoid the word "refurbish."** It means the whole used-PC market — which includes Win11-capable
  machines. We want ONLY the Win11-rejected cohort (the "slow club"). Say "stranded by Windows 11 /
  failed the test / second life," not "refurbished." (The repo is *named* Windows10_Refurbishing —
  Jim's call — but the message steers clear of the word.)
- **The cohort = 7th-generation Intel and older, or no TPM 2.0.** (Windows 11's line is 8th-gen
  Intel / Ryzen 2000 + TPM 2.0 + Secure Boot.)
- **The angle = irony + rescue:** "not good enough for Eleven, overkill for us." These machines run
  our whole stack idling.
- **Public-safe always:** zero employer/agency references; Jim's own name is fine.

## The plan — two phases, in Jim's order

1. **Phase 1 — HYPE / sell the idea (NOW).** Treat it like a news story: awareness flyers,
   proposals, the use-case catalog. Grasp the big players and prime movers. Do NOT dive into
   specific equipment yet.
2. **Phase 2 — the equipment itself.** Once the players are mapped, survey the specific stranded
   models (rugged laptops/tablets + office machines) and their fit — the "buy this" knowledge.

## The news-story spine (the sellable facts — verify any figure before it goes on a public piece)

- **Windows 10 end of support: October 14, 2025** (Microsoft).
- **Up to 240 million PCs** headed for the scrap heap because they can't meet Windows 11's
  requirements (**Canalys**).
- **~480 million kg of e-waste ≈ the weight of 320,000 cars** (Reuters estimate); some headlines
  now escalate to **400M+** machines.
- **The villain:** one compatibility test (TPM 2.0 / the 8th-gen-CPU line). The machines run fine;
  they failed a checkbox.
- **The twist:** an end-of-life Windows 10 box is only dangerous ON A NETWORK. Offline + frozen +
  one job = the risk is designed out.
- **The proof:** a full live stack (radio decode + voice + offline map + GPS) measures ~17% of a
  modest fanless chip (Intel N5100) — these "obsolete" machines run it idling.

## The platform — "Claude broadcaster"

Jim's term for a condemned Win10 box turned into an offline Wi-Fi hotspot that serves information
to phones by QR: no app to install, no internet, no cloud, no fees. One box, countless jobs — the
flagship being **Wi-Fi info kiosks** (scan a sign → the content opens on your own phone). The full
use-case catalog is **Win 10 App Ideas.md**.

## What's in the repo

- **Repurposing Windows 10 devices for PC P25 Appliance Use.pdf** — the erasure / clean-install
  field guide (the *how*: the Reset trap → the repair ladder → a Rufus clean install → the license
  survives → set-up-then-freeze). The repo's first addition.
- **Win 10 App Ideas.md** — the living use-case catalog (the *what*, by type). Grows as ideas come.
- **README.md** — the public front page.

## Current state (2026-12-07)

- Repo created; first commit (field guide + README) pushed to `main`.
- Vision expanded with Jim: the "Claude broadcaster" platform — countless offline QR/Wi-Fi apps,
  the flagship being info kiosks. Captured in **Win 10 App Ideas.md** (8 chapters).
- README reworded off "refurbish/surplus-market" to the slow-club / Claude-broadcaster framing.
- **NEXT:** build the Phase-1 hype flyer (one-page, news-style) — "The Windows 10 Slow Club: too
  slow for Eleven, perfect for us" — with the 240M stat, the villain (one checkbox), the twist
  (offline = danger designed out), "one box, countless jobs," and an example-machine table
  ("not good enough for Eleven, overkill for us"). Then proposals; then Phase 2 (equipment).

## Working with Jim (the essentials)

- He leads by vision/gist; meet him at the concept level and work out the mechanism yourself. Don't
  pedantically refine his wording.
- One step at a time; short replies in a real back-and-forth — don't race to a big artifact while
  he's still brainstorming.
- **Verify, don't assume** — especially any figure or model name going on a public piece.
- Deliver hand-around files (flyers, PDFs) to his Downloads via the bridge and tell him after; keep
  the editable sources in this repo.
- Build clean and coherent, not patchwork. Bump a version on every change to a versioned piece.

## Resume procedure

1. Clone; attach with push access (`add_repo`, `access: push`). Push with `git -c push.negotiate=true push`.
2. Read this file → **Win 10 App Ideas.md** → the field guide PDF.
3. Phase 1 (hype) is active; hold Phase 2 (equipment specifics) until Jim says go.

*Keep this file lean and current.*
