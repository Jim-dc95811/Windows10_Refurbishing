# Win 10 App Ideas

*A living catalog — what a condemned Windows 10 machine can become.*

## The premise

Windows 11's hardware cutoff stranded a generation of working computers on Windows 10 — the
**"slow club,"** machines that failed one checkbox (no TPM 2.0, or a CPU older than 8th-generation
Intel). They're not slow and not broken; they simply can't run Windows 11. Taken **offline,
frozen, and given one job,** each becomes a cheap, dependable, single-purpose appliance — a
**"Claude broadcaster":** its own little Wi-Fi hotspot that serves information to any phone,
triggered by a QR code, with **no app, no internet, no cloud, and no fees.**

This document collects the jobs it can do, grouped by type. It grows as ideas come.

## The shared pattern (what every app below has in common)

- **The hardware** — a condemned Windows 10 laptop or tablet: near-zero cost, out of the landfill.
- **Offline & frozen** — no internet, no updates, no attack surface. The thing that makes
  end-of-life Windows risky is designed out.
- **Its own Wi-Fi** — the box broadcasts a hotspot; phones join it directly.
- **QR triggers** — a scan opens the right page on the visitor's own phone. Nothing to install.
- **No cloud, no fees** — everything is served from the box; nothing phones home.
- **One job, done well** — a single-purpose appliance, not a general-purpose PC.

---

## The engine & the build (how every app above is powered)

Two ideas do the heavy lifting under all of these.

### The universal display engine
The box runs a **stripped-down browser engine** (a thin Chromium/WebView2 shell pointed at a local
page) as a **universal display device.** What it can show splits in two tiers:
- **Tier 1 — free, native, zero libraries:** images (JPG, PNG, GIF, WebP, AVIF, SVG, BMP, ICO),
  **PDF** (built-in viewer), video (MP4/H.264, WebM), audio (MP3, AAC, WAV, Ogg), HTML and text.
  That alone covers most of what people actually hand around.
- **Tier 2 — one small *offline, embedded* library each** unlocks the rest: Word (mammoth.js),
  Excel/CSV (SheetJS), PowerPoint, Markdown, EPUB e-books (epub.js), 3D models, and so on. Each
  ships inside the box — still no internet, still nothing "installed." The map was just the first
  file type; the same engine shows any of these.

### The two-box broadcaster (compute and radio, split)
The laptop stops being a radio and becomes **just the content engine** — it serves the page and the
files over HTTP on the wire. A small **travel router is the antenna:** it owns the Wi-Fi, hands out
addresses, and is the thing phones join. Why split them:
- **Ethernet hauls cheap and far** (~100 m, no gear between) — put the compute wherever it's
  convenient (a cool closet, a locked office) and the RF wherever it's useful (the glass at the
  front). Example: the laptop sits in an office and rides the building's Ethernet to the router at
  the front door.
- **Heat and noise leave the radio** — fanless old laptop tucked away, small cool router at the window.
- **PoE option** — if the router takes passive/802.3 PoE, one Ethernet run both powers and networks
  it at the front; no outlet needed up there.

### The network scheme (proven — the asymmetric airgap)
- **Laptop (content engine):** static **192.168.137.1**, gateway **192.168.137.233** — a *dead-end*
  gateway that doesn't exist, so the box has no route off its own subnet. It's airgapped by its own
  config, not by trusting the router (belt-and-suspenders with leaving the WAN empty). It serves the
  LAN all day but has no road to the internet.
- **Router:** LAN IP **192.168.137.2**; DHCP pool hands phones their addresses with the router
  (`.2`) as their *real* gateway — so phones route normally (and get internet too if a Starlink/ISP
  is ever plugged into the WAN) while the laptop never does. WAN is **optional, not required.**
- **Two pool sizes, one scheme:** small pool **`.3`–`.7`** for a private/office broadcaster; widen
  it (e.g. **`.3`–`.100`**) for a public-crowd kiosk where 20+ phones hit it at once. Only the pool
  grows — the laptop's static `.137.1` and the dead gateway don't change.
- **The QR sticker** just carries `http://192.168.137.1:<port>/` and is good forever, because the
  address never moves.

---

## Chapter 1 — Wi-Fi info kiosks (scan & read)

The flagship pattern: a sign or sticker carries a QR; a visitor scans it and the content opens on
their phone.

- **Zoos, aquariums, museums** — a code at each exhibit opens that animal's or artifact's page:
  photos, facts, a short video, a map to the next stop.
- **Parks, trailheads, nature preserves** — the trail map, rules, current conditions, "what you'll
  see," safety info — right where there's no cell signal.
- **Botanical gardens / arboretums** — scan a plant marker for its story.
- **Historic sites & self-guided tours** — a numbered walking tour, each stop a QR.
- **Visitor centers / welcome kiosks** — the "start here" directory.

## Chapter 2 — The after-hours storefront (the always-on door greeter)

You pull up after close; the door says CLOSED, but a little sticker says *scan me.* The owner's
broadcaster is wide awake:

- Hours and holiday schedule — "we're closed, here's when we're open."
- The full **menu / catalog / price list.**
- "**Text us / book online / leave a request.**"
- Today's specials, new arrivals, the FAQ he's tired of answering.
- Directions to the after-hours drop box, lockbox, or pickup.

A $30-of-hardware salesman working the front door all night, on a condemned laptop, for free.

## Chapter 3 — Service bay & shop floor

- **Scan a machine → its manual** — wiring diagram, parts list, safety sheet, lockout/tagout steps.
- Equipment SOPs and checklists at the point of use.
- A safety station: SDS/MSDS sheets and emergency steps, offline.

## Chapter 4 — Events, fairs & festivals

- The **schedule, site map, and vendor/booth list,** served to every attendee's phone.
- "Where am I / where's the stage / where's first aid."
- Works even when the cell network is swamped — it's all local.

## Chapter 5 — Wayfinding & directories

- Lobby and building directories, floor maps.
- Campus, hospital, and office-park wayfinding.
- Real-estate open house — the spec sheet, photo tour, "make an offer."
- Dealership / showroom — scan a unit for its full spec.

## Chapter 6 — Content & media serving

*(Any phone browser can receive a lot over Wi-Fi.)*

- An offline **document / manual library.**
- Audio tours, video galleries, image collections.
- Digital signage, or a looping display on the box's own screen.

## Chapter 7 — Public safety & field operations (our roots)

- **The P25 radio-fleet live map** — decode the fleet off the air and plot every unit on an offline
  map, with the radio playing out loud and dispatch dropping destinations by QR. The flagship
  appliance this whole idea grew out of.
- Incident info boards, staging-area kiosks, mutual-aid maps.

## Chapter 8 — Seeds (half-formed, worth keeping)

- Classroom / library resource point.
- Campground / RV-park check-in & rules.
- Trade-show booth lead-catcher.
- Church / community-center bulletin.
- *(add as they come)*

---

*Every one of these runs on a machine Microsoft called obsolete — idling.*
**Too slow for Eleven. Perfect for us.**
