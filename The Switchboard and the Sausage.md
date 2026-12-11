# The Switchboard & the Sausage

*The teaching course, and the fortress it explains.*

This doc banks a full design session (2026-12-10..11): the **teaching course** that explains
networking to non-technical users (Switchboard Town), and the **security architecture** it is
built to justify — keeping an end-of-life Win10 box (the Buddy flavor) safely in service behind a
throwaway Win11 shield. It extends `10-11 Buddy System.md` (the Buddy flavor's home) with the
security model worked all the way through, and it is the home for the teaching metaphors + cartoons.

Public-safe: no employer/agency names anywhere.

---

## 0. The one line that holds both halves

> **The network checks whether you are REACHABLE. It never checks who you are or why you're calling.**

Every security move below, and every cartoon, is a consequence of that one fact. The teaching
course makes a non-technical person *feel* it; the fortress is what you build once you believe it.

---

## PART A — THE TEACHING COURSE ("Switchboard Town")

The product is expensive-to-explain, so the teaching is worth real effort (Jim: "we are
essentially designing a teaching course to explain our product"). The metaphor is the 1950s
telephone exchange — people still remember the operator patching calls by hand.

### A1. The cast

- **Mabel** = your **gateway / router**. Also the **DNS front desk**: if you don't have a DNS
  server of your own, Mabel can ask directory assistance for you "in a pinch." She is the one
  friend you trust to reach the world.
- **Betty** = the **ISP** (the next hop out of town). Mabel hands Betty anything bound for the
  outside world.
- **The DNS dudes** = **directory assistance** out in the world — "if you want to talk to
  yahoo.com you're going to need Mabel to patch your line and ask her friends the DNS dudes what
  the number is." They turn a name into a number (an address); they never vouch for *who* is
  calling.

### A2. The one law, taught three ways

1. **MAC = your legal name. IP = your street name.** There are **public introductions using your
   street name (IP)** and **private info exchanges using your legal name (MAC)**. The IP is how the
   world is told where to send things; the MAC is the name two devices actually use to hand a
   packet across one wire.
2. **Every frame is delivered by MAC, not IP.** This is the fundamental thing 99% of people don't
   get (Jim's words). The IP stays constant end-to-end; the **MAC is re-plugged at every single
   hop**. At the deepest level, no matter who it is, the answer is always **"I need to see your MAC
   if we're really going to talk."** (→ the diagram's MAC demand-badge motif.)
3. **To find a MAC, you SHOUT.** ARP (and multicast) = two parties screaming at each other with a
   group shout-out — *"who has 192.168.1.1? tell me your legal name."* The room answers; now they
   can talk privately.

### A3. The hop chain (why routing is just handoffs)

A packet to yahoo.com is a relay of local handoffs: you → Mabel (MAC handoff on your wire) → Betty
(new MAC handoff on her wire) → ... → yahoo. The **street name (IP) is written on it the whole
way; the legal name (MAC) changes at every desk** it passes. Routing isn't magic transport — it's a
chain of "patch me to the next desk."

### A4. No gateway = no friends (the airgap, taught as loss)

> In a normal LAN you have **one friend and many acquaintances**. When you lose your gateway you
> lose **the only friend in the world you would trust** to carry a message out of town. (Jim.)

Pull Mabel's cord and the town still works — you can call your neighbors (the LAN) — but there is
**no line out**. That is the airgap, felt rather than defined.

**Proven on real gear (2026-12-10):** blank the Win10's IPv4 gateway → `ping 8.8.8.8` = *"transmit
failed, general failure"* (internet dead) while **RDP to the shield still connects**. The whole
demo in two commands: no internet + full control of the front-man, live. (Honest gap: that killed
IPv4 only — confirm IPv6 is dead too; see B2.)

### A5. The ISP sees everything (to be delivered is to be seen)

- "They see everything — it's the only pipe." "If they didn't see it, how could it get there?"
  **Every packet** rides Betty's one line, so Betty sees every packet.
- **Envelope vs letter:** Betty always reads the **envelope** (where it's going, how big, when); she
  reads the **letter** only if you didn't seal it (encryption). Either way the envelope is hers.
- **The only unseen packet is the one never sent.** (This is the whole argument for the airgap, in
  one sentence.)

### A6. NAT (how "someone on my street" becomes "me, specifically")

The house wears **one public IP** — a shared street address for everyone inside. But the router's
**NAT table** (which inside device opened which conversation) plus the ISP's **subscriber ledger**
(which house holds that public IP) re-specify any packet **back to the exact device, and the
person** — "not just someone on my street." Anonymity-by-sharing is an illusion; the mapping exists
at two desks.

### A7. Can you spoof a router and will the PC fall for it? (comedy, and the answer)

Jim's question. The honest attack vectors against a locked box, and why each fails on a no-gateway,
IPv6-off host:

| Rogue trick | What it tries | Why it fails here |
|---|---|---|
| Rogue DHCP | Hand the box an IP + a gateway | Box is **static, no DHCP client** — never asks, never listens |
| Rogue IPv6 RA | Advertise itself as an IPv6 router | **IPv6 fully off** — the one that actually works on a normal box, closed here |
| ICMP Redirect | Edit an existing route | Can't **create** a default route from nothing; there's none to edit |
| ARP spoof | Impersonate the gateway's MAC | Can't **manufacture a gateway that doesn't exist**; only MITMs traffic already headed somewhere |

So a rogue router can *offer* the world; a no-gateway host simply has no slot to accept it. Which is
the sales-call cartoon (A8.3).

### A8. The cartoons (three beats for the course)

1. **The con.** A worm/virus wearing a **Jim-face mask + voice simulator** calls Mabel claiming an
   **emergency call to China**. Mabel thinks it's weird but patches it through to Betty; Betty says
   the number's legit and the path's good — **the call goes through.** The lesson: nobody ever
   checked *who* was calling or *why* — only that the destination was reachable. The network
   verifies reachability, never identity or intent. (This is §0, dramatized.)
2. **The dead switchboard (the airgap closer).** The last scene: an **empty seat** in front of a
   switch panel **all lit up** with calls trying to go out — but the **patch cable dangles in
   mid-air.** No operator, no gateway, no line. That's the quarantined Win10: lit with intent, zero
   way out.
3. **The sales call ("No thanks, Mabel").** A rogue router keeps offering to be your friend to the
   world; the host just... declines. A router can't **force** the world onto you — the **host**
   decides via its own default route. Mabel can offer; the host says no thanks. (The A7 table as a
   gag.)

### A9. The diagram (built)

The hero mural **"Switchboard Town"** (`graphics/shield11_switchboard_town.html`, rendered to a
3360×2582 PNG, delivered to Downloads as a draft) draws the real network as the exchange: Mabel
(router/gateway + DNS front desk), Betty (ISP/next hop), the DNS directory, yahoo.com + an attacker
server, the Win11 "THE SHIELD" and the Win10 "QUARANTINED" seat, cords and the trunk line, with the
planned **"MAC? — legal name, please"** demand-badge motif on every private handoff. A separate
`graphics/shield11_system_diagram.html` is the box-level skeleton/template for the per-direction
flow panels. Both are uncommitted-on-disk as of this banking (committed with it).

---

## PART B — THE FORTRESS (the architecture the course explains)

### B1. The value inversion — the jewel and the shield (the King's Taster program)

**The name (Jim, 2026-12-11): the King's Taster.** The **Win11 is the taster** — it eats first,
facing the internet and every incoming file. The **Win10s are the royal family** — many of them,
who only ever eat what the taster already proved safe. Poisoned dish → the taster dies and is
replaced (reimage the throwaway Win11); the royals are never exposed. One sharpening in our favor:
a real taster and the king eat the *same* dish, but here the royal never eats the original at all —
the taster eats the file, the royal eats a **remade copy** (the sausage: pixels, not structure), so
the poison is never even plated at the royal table. And the taster tastes two things, which unifies
both halves of the project: it tastes the **world** (browsing the internet on the royals' behalf =
the proxy-out door) *and* the **food** (every incoming file = the customs pipeline).

The instinct is backwards. People fear losing the new Win11; the truth:

- **The Win10 is the JEWEL** — irreplaceable. It holds last-copy / proprietary / can't-rebuy
  software, the reason the box is worth keeping at all. (Jim: "people could be a lot more worried
  about infecting their win10 than losing their throwaway win11.")
- **The Win11 is the SHIELD** — disposable. A bullet-sponge, reimageable in an afternoon, standing
  at the internet door **to be spent.**

So: **spend the shield, protect the jewel. And treat your own shield as hostile** — it faces the
internet, so assume it's already compromised and design the jewel to survive that.

### B2. The ridiculous prison (defense-in-depth; each wall blocks egress on its own)

Framing: **assume-breach / zero-trust — don't defend the router, make it irrelevant.** "Show me the
packet that leaves." Every wall below independently denies a way out, so no single failure opens the
box:

- **Static IP, no default route** (no gateway) — the airgap (A4).
- **IPv6 fully off** (`DisabledComponents = 0xFF`) — closes the rogue-RA path (A7); the one that
  actually works on a normal box. The adapter-properties checkbox is not enough; use the registry
  value.
- **Host firewall default-deny BOTH directions** — outbound = the shield only, inbound = nothing.
- **Static ARP pin** to the shield — so even ARP can't be talked out of the one MAC it trusts.
- **No listeners** — disable SMB server, RDP server, UPnP, WSD/discovery; kill LLMNR, NetBIOS,
  mDNS, WPAD. Nothing answers an unsolicited knock.
- **DNS = the shield or a hosts file, never the router.**
- **Isolated segment** — a **direct cable to the shield only**, off the router's wire. "They own
  the router" stops mattering because the jewel isn't on it.
- **The shield does NOT forward** — IP forwarding / ICS off. It's a destination, not a bridge.

### B3. The war-game, and "ride herd" (the positive security model)

Jim: "those win10's are connected to the LAN, but **just barely**" — "**2 open incoming ports**, one
expecting video, the other audio, and a **suspicious AI-created front end just waiting for
shenanigans**." "Untouchable by anyone except an AI actor."

Because the channel is **narrow** — 2 ports, one known format each, one known consumer `.exe` — you
can **ride herd hard** on it with a **positive (allowlist) security model**: define the
exactly-known-good and reject everything else.

- strict validator as the network face (canonicalize / re-encode before anything downstream sees it)
- firewall bound to the specific consumer exe (only *it* may hold those ports)
- app-allowlisting (WDAC / AppLocker) — only signed, known binaries run at all
- process mitigations on the front end: ACG, block-child-processes, CFG/CET/DEP/ASLR, a
  low-privilege / AppContainer token
- a memory-safe language for the handler
- a tripwire that screams on anything off-pattern

**The one honest kill-chain left** is a 0-day in that custom 2-port front end — which is why it's
the one thing you harden hardest, and why "AI actor" is the realistic adversary, not a kid with a
port scanner.

### B4. The AV paradox (why antivirus can be the hole)

Insight (Tavis Ormandy / Project Zero): **AV is a SYSTEM-privileged, memory-unsafe parser of
hostile input.** Installing it on a locked-down jewel *adds* the single biggest attack surface you
could add. (Jim: "the anti-virus on the win10 may be more dangerous than protective.")

**Resolution:** move every hostile-content parser — the AV engine, CDR, the sandbox — to the
**sacrificial** side. The **jewel does only cheap, SAFE checks**: signature verify, exact-shape
allowlist, no-execute, dump-on-doubt. **The allowlist IS the antivirus.** (You *can* still feed a
current AV on the jewel via an offline-update drop channel — signed vendor packages, verified
vendor-side, scanner sandboxed — but per this paradox the heavy scanning belongs on the shield.)

### B5. Customs on your own soil (the border, and the dump button)

Once the jewel has its own cheap protection, **treat the shared folder as hostile / never-trusting.**
Everything landing there is quarantined and heavily scanned **before** it crosses.

- The quarantine lives on the **Win10 side** — a **customs port.** **Sovereignty of inspection:**
  the authoritative verdict is rendered on the **trusted** side. The shield's "it's clean" is
  worthless to the jewel, because the shield is assumed compromised.
- **Order matters:** signature-verify FIRST (unforgeable), *then* scan, *then* shape-check; sandbox
  the scanner itself.
- **The giant dump button:** fail-closed, default-reject, **free to dump.** Legitimate traffic is
  narrow and re-sendable, so throwing away anything questionable costs nothing — the opposite of a
  normal inbox where you can't afford to drop a maybe.

### B6. The Win11 pre-screener (a convenience, not the border)

A small **Python watcher lives on the Win11**: it watches an intake folder, runs its **own** AV
scan API, pass/fails each file, and — only on pass — transports it to the shared folder (with a
manifest). It also **watchdogs the shared folder for trespassers.**

Position it honestly: this is a **pre-screen** that cuts noise and catches the obvious, **not** the
border. The authoritative customs is still the jewel-side inspection (B5) — sovereignty doesn't move
to the box you've assumed is dirty.

*Spec for the build:* intake → wait-for-write-complete → hash → Defender (or chosen engine) scan →
pass/fail → move-to-share + write manifest; separately, watch the share and alarm on anything that
appears by another path.

### B7. The sausage (own the canvas)

> "A majority of files that make it to the shared folder need to be of our **sausage** type first."

The **sausage** = our canonical **safe format**. The crossing isn't "scan the original and hope" —
it's **render the hostile thing in a sandbox and re-capture the result. The recreation IS the
sanitization.** A hostile PDF becomes a plain image/tile set with **zero active content**; the
original's exploit has nothing left to run in.

Two worlds, split by what's recreatable:

- **Still world — own it completely.** Documents, images, pages: render → recapture → safe. Fully
  tractable on weak hardware. This is where all the magic lives.
- **Motion world — too hard to recreate, so frame it.** Video/audio play **native, low-stress**;
  you don't rebuild them, you **ride herd** on the 2 media ports (B3). (Jim: "too hard to do with
  video/sound, but we should own the still world.")

**Own the whole canvas:** the jewel owns **100% of its output** — the pixels and the overlay data,
with **no untrusted parsing** anywhere in the viewer. That's the move that makes capability and
safety **stop fighting**: *the airgap keeps the enemy off the wire, owning the canvas keeps him off
the glass.*

### B8. The UDE is the sausage factory

The Universal Display Engine (Solo flavor's renderer; see `Universal Display Engine.md`) IS the
grinder:

- its **viewers render anything** (the grinder),
- its **giant-image tiler** turns a rendered still into **tiles** — and **tiles are the perfect
  sausage**: plain images, no scripts, no parser, deep-zoomable.

So the labor splits cleanly: the **full UDE / grinder runs on the sacrificial Win11** (where
hostile parsing is fine); the **jewel runs only a LEAN tile/image viewer** (Leaflet over tiles — no
docx/pdf/font/codec parsers on the jewel at all). The jewel never parses a hostile byte; it only
pans a pyramid of plain images.

### B9. The worked example (the PDF download)

"I'm on a Win10 looking at the internet **through** the Win11. I see a PDF I want, I hit download.
Shortly after it downloads **on the Win11**, it appears in the shared folder **as an image I view in
your custom browser build.**" (Jim.)

- **View-faithful, not edit-faithful** — exactly right for "I download a Garmin manual because I
  want to **look at** it, I don't want to edit it."
- The **"real McCoy"** stays on the Win11 to edit when you do need to; the jewel gets the safe
  recreation.
- **"I'm working live on either box with a click"** — the Shield 11 mirror: the Win11 is one click
  away, the Win10 is native. **The security boundary collapses to a click, so the safe way is also
  the easy way.**

### B10. The jewel's viewer is a GIS workbench (the edge normal graphics don't have)

Editing the **sausage** is safe (you own the canvas, B7) — so the viewer isn't a "helpless viewer,"
it carries real tools. And because it's built on the **GIS stack** (Leaflet, tile pyramids, the
family's TPKX/MBTiles lineage), it inherits tools a normal image/graphics viewer **doesn't know what
to do with** (Jim, 2026-12-11: *"you are going to own that canvas with GIS knowledge that will give
you tools that normal graphics don't know what to do with"*):

- **true coordinate readout** and a grid — every point on the canvas is addressable
- **real-world measurement** — distance and area in actual units, not pixels
- **georeferenced overlays / pins / KML-GeoJSON annotation** that exports
- **multi-resolution deep-zoom** (gigapixel) — smooth from whole-document to fine detail
- **non-destructive layer stacks** — markup, sticky notes, highlights over the untouched base
- **OCR-backed search** across a rendered document (text layer riding the tiles)
- crop / export an annotated copy

Division of labor: **structural edits** to the real file happen on the **Win11** (the real McCoy);
**markup / measure / annotate / search** happen on the **Win10** jewel, safely, on the sausage.
"Claude didn't just give me a helpless viewer, he put some pretty badass edit tools in there too." —
the GIS lineage is what makes those tools unusually powerful for *any* document, not just maps.

---

## PART C — Prior art (so we adopt-or-learn, not reinvent)

The **mechanism** (content-disarm-and-reconstruct + an airgap with a sanitized crossing) is a
trodden path with mature tools. Verified:

- **Commercial:** OPSWAT MetaDefender Kiosk (CDR + multi-engine scan, offline-updating); data diodes
  / unidirectional gateways (Owl Cyber Defense, Waterfall Security, BAE Systems, OPSWAT NetWall);
  offline AV updates (Microsoft Defender offline, ESET mirror, Kaspersky offline utility, ClamAV
  `cvdupdate`). A **true hardware data diode is physics, not software** — the gold standard if ever
  wanted.
- **Open source:** **Dangerzone** (Freedom of the Press Foundation — audited CDR, "render in a
  sandbox, recapture" = exactly our sausage) + Entrusted; **ClamAV + cvdupdate + YARA**; **CAPE
  Sandbox**; Security Onion / Suricata / Zeek; OPNsense / pfSense.

**The novelty is the packaging, not the pixel relay** — the Win11-rejected cohort ("the slow
club"), the disposable-rescue framing, Win11-as-guard, the host-enforced gateway-airgap, and the
UDE/broadcaster platform the whole thing serves. Method (Jim's standing rule): exhaust the options,
then **select an existing tool OR use its knowledge to build our own clean purpose-built script** —
never patchwork.

---

## Deliverables from this arc

- **Shield 11 Technical Reference Manual** — new "Why Shield 11 exists" opener folded in (committed
  `0c3b334`; 20pp PDF delivered to Downloads).
- **Switchboard Town hero mural** — `graphics/shield11_switchboard_town.html` → 3360×2582 PNG,
  delivered to Downloads as a draft.
- **System-diagram skeleton** — `graphics/shield11_system_diagram.html` (box-level template for the
  per-direction flow panels).

## Open / next (not started — exploration, left to sit until Jim picks)

- The three cartoon beats (A8) drawn.
- The system-diagram flow panels + the MAC demand badges (A2/A9) on the skeleton.
- The Win11 pre-screener Python watcher (B6) built.
- The lean GIS sausage-viewer / workbench (B8/B10) built.
- Fold cross-pointers into `10-11 Buddy System.md` (its natural security section).
