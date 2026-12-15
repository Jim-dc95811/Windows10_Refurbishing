# The big vision

*What this project is really for — the whole arc, start to end. Written to be read cold by a person
or an AI picking this up for the first time. Honest throughout about what is proven today versus what
is still ahead.*

---

## One line

**Take the computers the world is about to throw away, wall them off from the internet, and give each
one a single useful job — serving information to any phone, with no app, no internet, no cloud, and no
fees.**

A dead-ended Windows 10 laptop becomes a dependable little appliance. The web browser already on every
phone becomes the screen. The thing that makes it all work is one piece of software that can *show
anything* without reaching the network — the Universal Display Engine.

> **Scope note (read before you take this as the whole story).** This document tells the **offline /
> Repurpose (Track 1)** arc — the box that goes dark and renders everything itself. That is **one of two
> tracks.** The other is **Shield 11 (Track 2)**: a Win10 that *keeps* its old job but reaches the web only
> by driving a **disposable Windows 11 VM over Remote Desktop** — pixels only, the VM takes all the risk,
> never a direct connection. For the current two-track model, read `CLAUDE.md` first. Don't mistake
> "offline forever" for the entire project — it's half of it.

---

## 1. The problem — the Slow Club

Windows 10 reached end of support on October 14, 2025. A huge population of working machines — industry
estimates run to **~240 million PCs**, hundreds of millions of kilograms of would-be e-waste — cannot
move to Windows 11. Not because they're slow or broken. Because they **failed one compatibility
checkbox**: no TPM 2.0, or a CPU a year or two older than the line Microsoft drew (8th-gen Intel /
Ryzen 2000). The machine runs fine. It failed a test.

Call them the **Slow Club**: too slow for Eleven, and — this is the whole point — *overkill for the job
we have in mind*. A full offline stack (radio decode, voice, an offline map, GPS) measures around 17%
of a modest fanless chip. These "obsolete" machines run the entire thing idling.

**The twist that flips the liability into a feature:** an end-of-life Windows 10 box is dangerous
*only on a network*. The thing that makes an unpatched OS risky is exactly the thing we remove. Take it
offline, freeze it, give it one job, and the risk is designed out — the attacker has no road to a
machine that never touches a road. "Can't be updated" stops being a problem the moment "never needs
updating" becomes true.

So the Slow Club isn't a pile of junk to recycle. It's a supply of free, capable, single-purpose
hardware — if we have something worth running on it.

---

## 2. The platform — the "Claude broadcaster"

The job we give each machine: **be a broadcaster.** It stands up its own Wi-Fi, and it serves
information to any phone that joins — the phone points its camera at a printed QR code, the content
opens in the phone's own browser, and that's it. Nothing installed on the phone. No account. No
internet behind the box. No monthly anything.

One box, countless jobs. A trailhead kiosk that hands a hiker the map and the rules. A museum placard
that opens the full exhibit. A job-site board that serves the drawings and the safety sheet. A shop,
a classroom, a boat, a fire line. The flagship shape is the **Wi-Fi info kiosk**: a sign with a code,
and whatever a phone needs is one scan away — reaching people who have a phone and a camera and nothing
else.

The broadcaster is the delivery model. But a broadcaster is only as good as *what it can actually
serve.* And here is where almost everything like this falls down.

---

## 3. The keystone — the Universal Display Engine

Hand a phone a PDF and it opens. Hand it a Word doc, a spreadsheet, a slide deck, a CAD mesh, a
gigapixel map — and you're into "install this app," "sign in," "we couldn't open this file," or a
preview that stops at a thumbnail. Every offline file viewer in the world eventually throws up its
hands and says *this one's too dangerous / needs the cloud / needs an app.*

The Universal Display Engine is the answer to that: **one offline engine that shows anything, and is
not afraid of the dark.** A plain browser page — the universal screen every phone already has — that
sniffs a file and renders it in place:

- the **native tier** the browser already does (images, PDF, video, audio, HTML, text);
- a **library tier**, one small pre-bundled viewer each, for Word, Excel, PowerPoint, Markdown, source
  code, TIFF, EPUB, and 3D meshes;
- and **two box-served deep-zoom lanes** — offline map tiles (TPKX / MBTiles) and gigapixel images —
  tiled by the box and panned in the browser like a slippy map.

Every piece is vendored locally and version-pinned *before* deployment, because the box has no internet
to fetch from. The discipline that makes it real is **ruthless honesty about offline**: if a format
would quietly reach the internet for a decoder (as some CAD libraries do), the engine refuses to phone
home and says so with an honest card — it never fakes it, and it never silently blanks.

This is the keystone. The Slow Club gives us the hardware; the broadcaster gives us the delivery; the
Universal Display Engine is what makes a free, frozen, offline box able to hand a phone *the actual
document* instead of an apology.

As far as we can find, nobody is selling this exact thing — a genuinely offline, install-nothing,
universal file *viewer* served off a box to any phone. Browsers have been circling that role for years;
this is a focused, honest run at it.

---

## 4. The architecture spine (how it holds together)

- **The box serves; the phone renders.** The primary mode is broadcaster: the box hands the browser the
  page and the data, and the viewer's own browser does the work. The same handlers also run in a local
  windowed viewer on the box — so the handlers stay plain and portable, never tied to one shell.
- **Default browser, Python only when it must.** Nearly everything renders in the browser. The box's
  Python does only the specialist jobs a browser can't — tiling a gigapixel image or a map pyramid —
  and caches every result so it's done once.
- **Walled off on purpose.** As a single isolated box (not the Shield 11 fleet), it airgaps itself: a
  static address with a dead-end gateway and its own Wi-Fi radio off, so it serves the local network but
  has no route to the internet — enforced on the box itself, not trusted to a firewall rule. (The Shield 11
  fleet puts that wall on a router's WAN instead; a lone box does it on its own NIC.) Phones on the box's little network still reach the
  map; the box never reaches out.
- **The only thing that ever crosses in is light.** A QR code carries a destination or a document
  reference as *pixels a camera reads* — an optical one-way hop, no cable, no pairing, no network path
  from the outside into the box.

---

## 5. Why this, why now

- **The hardware just became free.** The Win11 cutoff created the supply; it won't repeat at this scale
  soon. The window to give these machines a second life is open now.
- **The phone is already in every pocket.** We don't ship a screen; we borrow the one everyone carries.
  A browser + Wi-Fi is the most universal runtime there is.
- **Offline is a feature, not a limitation.** For the people this serves — a fire crew on a ridge, a
  site with no signal, anywhere the cloud isn't — "works with nothing" beats "works if the network's
  up" every time.
- **A GIS spine most viewers lack.** The deep-zoom map lane isn't a bolt-on; it's the hard part done
  right — the same offline map package panned in a plain browser, which is exactly what the field needs.
- **Built by a human-AI pair, in the open.** Domain knowledge driving, an AI building and proving each
  piece headless before it ships, everything public and free. The discipline shows: each format is
  proven to render with the network cut before it's called done.

---

## 6. Where it goes (the ladder)

1. **The viewer** — the Universal Display Engine opens anything offline. *(Proven today for the native
   tier, 8 document/library types, and both deep-zoom lanes.)*
2. **The broadcaster** — wrap it so a non-coder stands up a box with one click and serves it to phones
   by QR. *(Next build.)*
3. **The kiosks** — the catalog of single-purpose jobs, each a box with a sign and a code.
4. **The fleet** — Slow Club machines given second lives at near-zero cost, by anyone, anywhere, with
   their own AI partner walking them through it.
5. **Back online, safely, when wanted** — the 10/11 Buddy System: pair a frozen Win10 box with a
   patched Win11 "buddy" that stands in front of it as a filtered gateway, so a box can reach a cloud or
   an allowlisted service through an airlock without exposing itself. *(Banked, explored, not built.)*

---

## 7. Who this is for — the target market

Locked with Jim (2026-12-13). The decisive read: the system has **two different people** in it — who
*benefits* (stranded machines, no budget) and who has the *skill* to stand it up. They are usually not
the same person, and that gap is the strategy — you sell to the skill-holder, who serves the beneficiaries.

**Primary target — the small-shop deployer:** computer-repair shops and small local "IT guy" MSPs. They
already have the skills (VMs, networking, imaging), they already serve small business, schools and
nonprofits, and the reject glut is literally their cheap back-room inventory. They are both the channel
and the operator.

**The beneficiaries they serve, by fit:** small business / small office (5–20 seats, stranded by Win10
end-of-life, can't afford a new fleet — the strongest fit); schools, classrooms and training labs (the
decades-proven old-PC-to-thin-client segment); and nonprofits, churches, libraries and community centers
(donated machines, no budget, a few seats).

**Secondary target — the capable DIY self-deployer:** the homelab / YouTube crowd, and the budget-starved
internal champion inside an organization whose IT won't resource the work (this project's own origin
story). A market of ones, but real — and exactly who the "hand it to your AI and build it together"
approach is written for.

**Out of scope — households:** wrong need (they don't own ten PCs or need a farm) and wrong skill.

**The lever:** the skill barrier is the gate — standing up a VM host, the networking and the imaging has
kept this a pro-only move for fifteen years. Lowering that gate with an AI partner is what could widen the
target from "only MSPs" toward anyone willing to work at it. That lowered barrier, not the tech, is the
real differentiator.

---

## 8. The honest line

**Proven today:** the Universal Display Engine renders the native tier, Word/Excel/PowerPoint/Markdown/
code/TIFF/EPUB/3D-meshes, and the TPKX-map and gigapixel-image deep-zoom lanes — all verified rendering
with the network cut, nothing installed on the viewing phone. The offline refurbish-and-freeze path for
a Win10 box is documented and field-run.

**Still ahead:** the one-click packaging that puts it in a non-coder's hands; vendoring the last
decoders (CAD, DICOM, RAW/HEIC) so "universal" has fewer honest holes; the broadcaster kiosk wrapper;
and the Buddy System if we decide a box should ever touch the world again.

The vision is big, but it's grounded: every claim above that says *proven* was proven by running it.
The rest is clearly marked as the road, not the destination reached. That line — big ambition, no
bluffing about where we actually are — is the whole way this gets built.

*"One ring to rule them all, that isn't afraid of the darkness."*
