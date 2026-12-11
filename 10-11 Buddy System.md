# The 10/11 Buddy System

*Jim's idea, first raised 2026-12-07, expanded hard 2026-12-08. The capability that lets a stranded
Win10 box go **safely back online** — pair it with a patched Windows 11 "buddy" that stands in front
of it as a bodyguard/gateway. Everything here is **banked / not built** unless a line says otherwise;
honest caveats are kept, not smoothed over, because this is a security pitch and a wrong line is worse
than no line.*

---

## 1. The grand genesis — the founding thesis

> **"Don't throw your Windows 10 computer away — just put it behind a Windows 11 front man."**

**The topology: 1 house, 1 Win11, 3 (or more) Win10s — the Win10s live behind the one Win11.** The
powerful, new part is that the front man is **shared, 1-to-many, not 1-to-1.** The single capable
machine you already own becomes the household's internet face + guard + local gateway/server, and
*every* old Win10 you'd have trashed gets a second life behind it. The economics flip: you don't buy
protection per box — you reuse the one current machine to rescue the whole pile of dead ones.

**This gives the Slow Club TWO doctrines under one mission ("don't throw it away, give it a second
life"):**
- **Doctrine 1 — the airgap.** Freeze the Win10 offline, one job, safe by isolation (the kiosk /
  appliance — the rest of the Slow Club material).
- **Doctrine 2 — the front man (this file).** Let the Win10 be *networked and useful* — consuming
  internet goods, reading the LAN — while a patched Win11 takes all the exposure. Safe by the shared
  shield.

Same rescued box, two ways to make it safe to use. A real fork — keep them distinct, don't muddle.

**The one honest boundary that comes WITH 1-to-many:** the front man is now the single thing you MUST
keep patched, AND the single point of failure. One throat to protect — if the Win11 front is
compromised, the fleet behind it is exposed. Fair trade (keep *one* box current instead of worrying
about all of them), but say it plainly.

**The box's own voice on the bargain (Jim, taglines for a public piece):**
- *"I just got pulled out of the trashcan. I'll take my chances in the garage. Thanks, Win10."*
- *"I just got pulled out of the trashcan. If I catch a virus, it's the risk I'm willing to take. — Win10."*

---

## 2. The idea in one breath

> **Two flavors of the whole project (Jim, 2026-12-09).** The slow-club rescue splits into two
> parallel flavors, divided by whether the box has a buddy. **(1) The Buddy flavor** — a Win10 that
> hides behind a Win11 (this doc). The Win10 renders *nothing* itself; it borrows the Win11's
> internet, or its whole desktop (§6A). Thin terminal, all work on the Win11. **(2) The Solo flavor**
> — a Win10 alone, no buddy to borrow, so it must render everything itself, offline: that is the
> **Universal Display Engine**'s job (`Universal Display Engine.md`). Clean division: Buddy = borrow
> everything, Solo = do it all yourself. This doc is the Buddy flavor.
>
> **The flavors are two ROLES, not two products (Jim, 2026-12-09 — the framing that unifies it).** The
> real unit isn't one orphan laptop — it's a **fleet on a shared LAN** (the household/small-business
> with several PCs sharing one ISP WAN). The EOL narrative assumes everyone *replaces* the condemned
> machines; the real behavior is **subtraction** — people prune the Win10s and scale down to fewer
> working computers (a mass *downgrade* in access, landing hardest on those with the oldest hardware =
> the least budget to replace). This project is the answer in those terms: the benched machine doesn't
> leave the team, it **changes positions to one where the EOL rule doesn't apply.** A fleet distributes
> its Win10s across the two roles by what each must do — **Solo role** (its own airgapped UDE/kiosk) for
> offline jobs, **Buddy role** (borrow the Win11 via Take Over, §6A) for needs-real-internet jobs. The
> roster reorganizes; nobody gets pruned. **Pitch consequence:** the value prop is operational, not
> sentimental — *"stop the shrinkage of a network you already paid for, at zero replacement cost"* ("don't
> lose a third of your workstations over a TPM checkbox") beats "rescue an old laptop."

Two laptops. One **Windows 10** (a slow-club box — failed the Win11 test, no more OS patches). One
**Windows 11** (still patched, has real internet via Wi-Fi/Ethernet). Link the two — Wi-Fi, a
crossover cable, or a little unmanaged switch — and the **Win11 proxies the internet to the Win10**,
so the Win10 gets online **behind the Win11's protection** instead of exposed on its own.

**What it breaks (why it matters):** every slow-club pitch so far rested on one rule — *keep the Win10
box offline, because an unpatched end-of-life Win10 machine on the open internet is the danger.* The
Buddy System **removes that rule.** Instead of airgapping the box, you put a bodyguard in front of it.
A stranded machine goes from "offline appliance only" to **"a safely-online computer again"** — a
kid's homework laptop, a shop's back-office PC, a workstation that needs occasional real internet. It
roughly doubles the rescue story: *offline forever* OR *online, protected.*

---

## 3. The honest protection model — what actually shields the Win10, and what does NOT

Get this exactly right; overclaiming here would be a lie, and it's the whole credibility of the idea.

**What the EOL risk actually is:** on Oct 14 2025 Win10 stopped getting **OS vulnerability patches**.
It did **not** lose its antivirus — **Microsoft Defender's definitions keep updating** on Win10 past
EOL (Microsoft's own Defender team confirmed; third-party AVs like Bitdefender continue too). So the
real danger of EOL Win10 online is **unpatched OS-level holes (especially network-facing services)
getting exploited from outside** — not "it has no antivirus."

**What the buddy genuinely provides (the stack):**
1. **NAT shield (the big one).** The Win10 sits behind the Win11's NAT, so **unsolicited inbound
   traffic from the internet can't reach it.** That directly neutralizes the main EOL vector —
   remote exploitation of unpatched OS services. Same protection any box gets behind a router, except
   the "router" is a fully-patched Windows 11 machine.
2. **A patched gateway.** The internet-facing machine (the Win11) is current and defended, so the
   edge is sound.
3. **The Win10's own Defender still works.** File-level malware the Win10 encounters is still caught
   by its own still-updating antivirus.
4. **Optional active filtering on the buddy.** Run a **DNS filter** and/or a **filtering proxy** on
   the Win11 → malicious domains get blocked before they ever reach the Win10. This is where the Win11
   adds *content* protection — by a filter we run, not by magic.

**What it does NOT do (never claim this):** the Win11's **antivirus does not scan the traffic passing
through to the Win10.** Windows Defender protects the machine it runs on; it is **not** a transparent
network AV gateway. "The Win11's antivirus protects the Win10's downloads" is false. The protection is
NAT + patched gateway + the Win10's own Defender + the optional filter — and that combination is
genuinely strong, which is why we don't need to oversell it. (The one way "the Win11's AV protects the
Win10" becomes literally true is the fetch-and-scan broker in §5 — because there the file lands ON the
Win11 and its Defender scans it *before* the hand-off, not in transit.)

---

## 4. The full safety model — two checkpoints and the risk symmetry

The protection reads as two checkpoints, in order — and an elegance in how the two boxes split the
risk. The teaching metaphor (Jim): **"internet sausages to the guy in the garage."**

**The two checkpoints:**
1. **The GATE (the bigger, first line).** The Win11 buddy is the ONLY machine that touches the
   internet, and it stands at that door **fully patched, live firewall up, AV current** — fresh
   guards at the gate. First contact with the world always happens on a hardened, up-to-date box; the
   Win11 takes the punches so the unpatched EOL Win10 never faces them. *This is why the Win11 half
   MUST stay patched and guarded — the gate is only as good as the guard at it.*
2. **The SLOT.** The file that already landed on the guarded Win11 gets an AV scan before the one-way
   relay down to the Win10. Second checkpoint. (This only happens in the fetch-and-scan / drop-folder
   modes; plain NAT has no slot — see §5 for which delivery mode gives which checkpoint.)

The Win10 behind both: **never faces the internet, period.**

**The metaphor, mapped:** Win11 = the house (online, patched, the kitchen with the grinder). Win10 =
the guy in the garage (frozen, never walks to the store himself; eats only what's handed through the
slot). The broker = the slot + the grinder (Win11 fetches the raw internet, the file lands on the
Win11 where its AV scans it, only the safe result passes down). *Honest edge:* the "grinding" (AV scan
of a downloaded file) happens only in the fetch-and-scan/drop-folder modes; **plain ICS is NOT a
grinder** — it just leaves the garage's inside door open (a NAT inbound shield; nobody scans anything
in transit). And the slot is **one-way by design** (see §9 bidirectional containment): sausages go out
to the garage guy; he can't wander into the kitchen.

**The risk symmetry (the elegance — "they aren't cheap"):** the two boxes split not just the work but
the RISK, and each takes only the one it can afford:
- **Win11 buddy — not cheap, so it never leaves the house.** Takes the DIGITAL risk at the gate (it's
  built for it: current OS, live firewall/AV), kept PHYSICALLY safe indoors.
- **Win10 — trash-rescue, so it goes to the garage.** Takes the PHYSICAL risk (drops, grease, theft —
  it's disposable), kept DIGITALLY safe (never on the net).

Neither box is ever exposed to the risk it can't afford: the expensive one eats digital risk (hardened
for it), the cheap one eats physical risk (disposable for it). That symmetry is the Buddy System's
whole point.

**The use-case that pins it (the garage car-video story):** you need to fix your car, you find a
YouTube video you like, you get it onto the Win11 buddy; the broker feeds it across to the Win10; you
take the trash-rescue Win10 out to the garage to follow along — and don't freak out if it falls and
breaks. No account on it, no data, no cost; disposable on purpose. It clicks three pieces together at
once: the Buddy System (internet → the garage box), the Motion World charter (play video natively,
low-res, stress-free), and the Slow Club thesis (the box is disposable, so you USE it where a real
laptop would make you nervous).

---

## 5. How the Win11 hands goods to the Win10 — three delivery architectures

Same direction always (Win10 consumes; Win11 is the only box on the net). These are three ways to make
the hand-off, smallest → strongest. Pick per box and per job.

### 5A. File-drop relay — a watched "spot" (the v1 to build first)

The simplest viable broker. A human does the fetch (picks the file/video on the Win11); a small Python
broker **detects the fresh file in a watched folder** and does the one-way hand-off to the Win10's
folder. The file sat on the patched Win11 first, so its AV got a look before it crossed = the safety
"grind." Far simpler than a request-driven fetch-and-scan broker — **this is the v1.**

- **Format-agnostic:** still files *could* be ground/flattened; **motion files just get relayed**
  (Motion World = a video stays its own file, never re-rendered). "Feed the sausage" for a video =
  pass the AV-scanned file through the slot untouched.
- Broker design, pinned: *watched drop folder → AV-scanned on the Win11 → one-way relay → native play
  on a box you don't baby.*

### 5B. The LAN server — re-serve the fetched goods appliance-style

Instead of dropping a file into the Win10's folder, the **Win11 middleman re-serves the fetched goods
on the local network, exactly like our offline appliance serves phones.**

- **Win11 = an internet-connected LOCAL SERVER (a caching gateway).** It runs a sub-app — same shape
  as the appliance's `serve.py` — living on the LAN. When something's wanted from the internet, the
  Win11 (patched, firewalled, AV) fetches it, vets/caches it, and **publishes it on the local net.**
- **Win10 = a pure LAN browser client, behind the curtain.** Points at the Win11's local address,
  reads the content there; its OS never touches the internet — it only renders LAN-served content in a
  browser (UDE sandboxing still applies). Dumb, passive, disposable, safe.

**Why it's nice over the file-drop:** (1) reuses the appliance serving pattern we already built — one
mental model for the whole family (a box serves the LAN; this one also has a pipe to the internet);
(2) serves the WHOLE LAN, not just the Win10 — phones, tablets, the garage box all read the same
locally-served goods. Fetch once, serve many.

- **Open (shapes the build):** does the Win11 server **fetch on demand** (a client asks → Win11 gets
  it → serves it = a live caching gateway) or **pre-stage a cache** (Win11 pulls a set ahead of time,
  then serves it fully offline = just another appliance)?

### 5C. The fake browser — a remote-browser PIXEL relay (the strongest curtain)

The whole of §6 and §7. Type `youtube.com` on the Win10, hit enter, a YouTube screen comes back — and
the Win10 **never touches the internet.** Only the Win11 makes the real connection; the Win10 gets
pixels in, input out, never a byte of internet code. This is the strongest curtain and the main line
of design work; see below.

---

## 6. The fake browser in depth

### The key design fork — relay the PIXELS, not the content

This is browser isolation / a remote browser, and which thing you relay is the whole decision:
- **Relay the CONTENT (a forward proxy):** the Win10's browser fetches the real pages/JS *through* the
  Win11 and runs them itself. Lighter, BUT **re-exposes the Win10** (it executes internet code again,
  just via a hop) AND **breaks on YouTube** (giant JS app + DRM'd video — can't grab HTML and
  re-serve). ✗ Wrong one.
- **Relay the PIXELS (Jim's instinct — "serve them the screen we get back"):** the Win11 runs the REAL
  browser, renders, plays the video, and sends the Win10 only a PICTURE of it; the Win10's fake browser
  shows the picture and relays the user's clicks/keys back. The Win10 gets **pixels in, input out —
  never a byte of internet code.** ✓ The right one.

**Why the pixel relay is the strongest curtain yet:** nothing from the internet ever *executes* on the
Win10 (stronger than the file-relay, which hands over real files). And it's exactly why YouTube works —
you're not scraping it, you're **streaming video of a video**: the Win11 owns the JS/DRM/player and
ships rendered pixels+sound down the LAN. Reuses our own thinking: **Motion World** (the Win10 natively
decodes the incoming stream — cheap) + the pixels-are-the-universal-primitive insight.

**Flow, pinned:** fake browser (address bar + screen + input capture) → type URL → Python relays just
the URL + clicks/keys to the Win11 → Win11's real browser navigates/renders/plays → Win11 captures the
screen (pixels+sound) → streams it back over the LAN → fake browser displays it. Only the Win11 ever
touches the site.

**Honest cost:** heavy on the Win11 (runs the real browser AND encodes a live video stream), light on
the Win10 (decode + show). LAN bandwidth is huge + latency low, so it feels live. It's
**remote-desktop scoped to a browser** — a known category (noVNC, WebRTC remote browsers,
Playwright-driven headless + frame stream); lean on existing stacks, don't reinvent the pixel pipe.

### The manifestation floor, and why single-owner collapses the whole thing (2026-12-08)

The first-principles version of *why* the pixel relay is the right primitive, worked out in
exploration — and the realization that for Jim's actual case the security story collapses to one line.

- **Any display, any content, reduces to one thing:** a fixed W×H pixel surface, refreshed over time.
  A text file and a playing video don't differ *at the glass* — only in how hard the box works to
  decide each pixel and how often it changes (static vs 30 fps). The hardware carries it as a **serial
  raster stream** (pixels one after another in raster order, over a few HDMI/DP lanes — not
  parallel-per-pixel). That stream — **pixels out + audio out + input back** — is the irreducible
  floor: everything above it (format, codec, app, OS, machine) is just a recipe for producing it. It is
  **format-, app-, and OS-agnostic**, so whoever owns this layer owns everything that can be displayed.
- **So the cabinet transfers the manifestation, not the content** → it is **content-blind** → it
  carries literally anything with **zero per-format work.** That is the escape hatch from the entire
  handler-per-format problem.
- **This already exists — don't reinvent it:** the protocol is **RFB (Remote FrameBuffer)**, the
  product is **VNC**, and **noVNC** is the in-browser client (the phone keeps its browser, but now as a
  dumb pixel window, not a per-format renderer). Honest gaps to carry: classic VNC is **screen + input,
  no audio** (needs an audio side-channel, or a WebRTC transport that carries both), and **full-motion
  video is the stress test** that separates the flavors.
- **Scope it to the window, not the desktop (sharper than classic VNC):** borrow just the **one browser
  window** (app-scoped, e.g. CDP `Page.startScreencast`), not the whole Win11 desktop — so the Win10
  never sees the rest of the Win11. Single owner also moots the "whose browser" fork: borrow your own
  live, signed-in browser — it's all you.

**The single-owner collapse (the crystallization — Jim, 2026-12-08):** when BOTH boxes are one
person's, there is **no trust boundary between the user and the content** — you're trusted, it's your
stuff, nothing to filter (no allowlist, no DNS filter, no "what can the user reach"). The ONLY boundary
left is the Win10's unpatched OS being reachable on the network. So the cabinet's job narrows to exactly
one thing — **keep the Win10's OS off the wire.** The browser pixels arrive from the Win11; the Win10
just paints them and sends clicks back on a tiny local link; its own network stack stays **completely
dark** — no internet-facing surface, nothing on it for the network to attack. The un-trashing, stated
precisely: the box wasn't trashed because it stopped working — it was trashed because **its OS on the
network was the liability.** The cabinet doesn't patch the OS or make it safe to expose; it changes
*how* the box is on the network at all (pixels in, clicks out, OS dark), so the liability is **removed,
not reduced.**

**No single universal mode — route per content type.** Working backward from the ideal ("a computer
that seems to work flawlessly as it did before it was thrown off the internet"): transparency and safety
**invert.** The most-transparent mode — the Win10's own browser going out through the Win11's NAT,
native and crisp — is the **least safe** (it re-executes internet code). The safest + most universal
mode — the pixel mirror — is the **least transparent** (video-of-a-computer: latency, soft text, the
audio side-channel). You can't buy both in one pipe. So "seamless" is an **emergent trick of routing,**
not one cabinet: stills/reading → distill and render locally (crisp, cheap, safe); video → pull the
actual stream and play it natively, pixel-mirror only if interactive/DRM; arbitrary interactive site/app
→ the pixel mirror (universal, heaviest). A dispatcher recognizes the task and picks the mode that makes
*that* feel native, while internet code never runs on the Win10 in any of them.

*(Still concept / not built. This is the Buddy System's Doctrine-2 delivery — and it also opens a fork
for the UDE's own foundation: render-at-the-edge per-format handlers vs render-on-the-box-and-stream-
pixels. See the UDE note in CLAUDE.md.)*

### Prior art — this is a trodden path; the security plumbing is NOT novel (2026-12-08)

A deep sweep (Jim fetched the bot-walled source himself). **The core idea is well-established, and the
two cabinet tiers both already exist as mature open-source tools** — so lean on them, don't reinvent the
pixel pipe; our distinct value is the packaging, not the plumbing.

- **The field, in three buckets.** (1) *Isolating an EOL/old Windows box* is a heavily-discussed topic
  (BleepingComputer, Susan Bradley/CSO, dev.to, lemmy), but the advice is almost all **restriction** —
  cut it off, router + DNS filter + no browser, loopback-proxy block, or virtualize it — and ends with
  "retire it ASAP." (2) *"Old PC as a firewall/gateway"* is common (IPFire, pfSense, IPCop) but the
  **roles are reversed** from ours — the *old* box is the guard; nobody does **new-guards-old** at the
  home level. (3) *Remote Browser Isolation* (render in a safe place, stream pixels, input back, endpoint
  executes nothing) is a **mature commercial category** — Palo Alto, Cloudflare, CrowdStrike, Parallels
  — but sold as **enterprise cloud**, not self-hosted-on-your-own-Win11-for-an-exiled-box.
- **The closest public match: a lemmy guide "How to Continue Using Unsupported Windows Online on Old
  Hardware"** names three options that mirror our architecture almost exactly: **"The Bubble"** (old box
  behind a router + DNS filter + no browser = our gateway-airgap), **"The Airlock"** (same with a
  hardware firewall), and **"The Proxy Shell"** — *force all browsing through a modern proxy that
  terminates TLS, strips content, and **re-renders pages as images or simplified HTML**; "the old OS
  never touches modern JavaScript, fonts, images, or TLS."* That is our cabinet's distill + pixel tiers,
  and it **names the real tools.**
- **Browservice = the PIXEL-MIRROR tier, already built (C++/CEF).** Runs a real Chromium off-screen on
  the modern box (CEF on an Xvfb framebuffer), captures the page → **JPEG/PNG → plain HTTP → an ancient
  client browser that shows the images and POSTs mouse/keyboard back**; it even draws its own URL/control
  bar server-side, and the client transport is a swappable plugin ("vice"/Retrojsvice). Security is the
  **strongest** version — the old OS executes nothing from the web, just shows images. **Limits:**
  image-over-HTTP tuned for *maximum ancient-browser compatibility*, **not video** (YouTube = choppy
  frames), and **no audio.** A stills/browsing cabinet.
- **WebOne = the DISTILL/TRANSCODE tier, already built (C#).** An HTTP proxy the old browser points at;
  terminates TLS (MITM), converts images via ImageMagick, and **plays YouTube by pulling the real video
  with yt-dlp and transcoding it with ffmpeg — with sound** (our video-distill case, solved). Security is
  **weaker** — the old box still **executes the decrypted/simplified content**; its own README warns
  stripping the encryption "may cause security problems."
- **The transparency-vs-safety inversion, confirmed in shipping code.** Browservice is *safe but
  stills-only*; WebOne is *video-with-sound but exposing*. Neither delivers "safe AND smooth video with
  sound" in one pipe — exactly the inversion §6/the dispatcher argument predicted; it's a real
  engineering tension, not a gap nobody noticed.

**THE WHITESPACE (where adopting runs out and building begins).** Both those tools target **genuinely
ancient clients** (Win98/XP, Netscape, IE) — which is *why* they lean on image-over-HTTP and simplified
HTML and skip modern transports. **Our cohort is Win10** — a capable client: current browser, H.264
hardware decode, WebRTC. So the retro tools **over-solve a compatibility problem we don't have.** The
transport that actually fits a *capable-but-exiled* Win10 — a **self-hosted WebRTC remote browser
carrying audio + full-motion video** — is the thing the retro projects deliberately avoid and commercial
RBI does only as cloud. **That is the untrodden ground**, and the point at which "select an existing
tool" turns into "build a clean, purpose-built thing from what these taught us."

**Novelty, honestly:** the security *mechanism* (hide the old box behind a modern renderer/proxy) is
thorough prior art. Our distinct value is the **packaging** — the Win11-rejected *cohort* + the
disposable "garage rescue" framing + **Win11-as-the-guard** (vs their Linux/router/pfSense) + the
host-enforced **gateway-airgap** + the **UDE/broadcaster** content platform on top. Not the pixel relay.

**Method (Jim, 2026-12-08) — the governing rule for this whole line of work:** survey hard, *exhaust the
options*, then either **(a) select an existing tool** (Browservice for pixels, WebOne for transcode) **or
(b) use the knowledge from them to construct our own purpose-built script** — clean, not patchwork.
Prior-art first; adopt-or-build-from-knowledge second.

*Repos pulled + read this session: `github.com/ttalvitie/browservice` (CODEINFO.md = the architecture),
`github.com/atauenis/webone` (`WebVideoConverter.cs` = the video engine). Both are the real thing;
neither covers capable-client WebRTC audio+video.*

### The video combo — materialize, don't mirror (Jim, 2026-12-08)

The sharpest combo: **watching a video isn't interactive in the moment**, so you never needed a live
pixel/WebRTC stream for the *watch* step — that's the heavy path, and it's overkill. Instead route video
specifically like this:

- **Browse/pick** = a light path (a distilled picker, or the real page if you insist).
- **Click = the seam** (the dispatcher's mode-switch): hand the URL to the Win11, which runs **yt-dlp**
  (optionally piped through **ffmpeg** to H.264/AAC) and serves the result on the LAN.
- **Watch** = the Win10 opens it in a plain `<video>` in the next tab — **native, hardware-decoded,
  smooth, full quality, with sound.**

This **turns the hard case into the easy case:** "stream smooth video+sound through a safe pipe" (hard)
becomes "serve a media file/stream and play it natively" (the easiest, safest thing there is). The watch
tab is just a LAN media source — it **executes zero web code** — so it is **simultaneously the
strongest-safety path AND the best playback.** It dissolves the transparency-vs-safety inversion *for
video* by not streaming the page at all — you materialize the media first. The video becomes the sausage.

**The engine, from reading WebOne's `WebVideoConverter.cs` (≈15 lines wrapping two mature standalone
binaries):**
```
yt-dlp "<url>" … -o -            # yt-dlp pulls the video to STDOUT (streaming, not a saved file)
        | (pipe)
ffmpeg -i pipe: … pipe:          # optional on-the-fly transcode to an old-box-friendly format
        ↓
→ the HTTP response stream       # served straight to the client
```
Key properties: it's a **live pipe → progressive** (playback starts in seconds; no wait-for-full-
download — answers the only real downside); a **no-ffmpeg pass-through** when no transcode is needed
(`yt-dlp STDOUT` is the response directly); and a **metadata mode** (`yt-dlp … -J` / STDERR JSON) that
feeds a **distilled picker** (titles + thumbnails) so you don't have to pixel-mirror the real YouTube
page at all. **The real engines are yt-dlp + ffmpeg** — both standalone, cross-platform, proven; a clean
purpose-built version is trivial orchestration, exactly the "build from their knowledge" path.

**The one real design choice is the BROWSE half:** genuine YouTube page (heavy — needs the pixel-mirror)
vs a **distilled picker** (cheap — yt-dlp's JSON → a title/thumbnail list). The *watch* half is
file-serve either way. **Caveat:** VOD clips are perfect; a true **live stream** or a multi-hour video
strains the materialize-first model (though the pipe handles long VOD fine).

### The mechanism — virtual screen + virtual clicker

The engine of the fake browser: on the Win11, a **virtual screen** (the capture source) + a **virtual
clicker** (synthetic input); the Win10's clicks get **mimicked** onto them. Two ways to build it:

- **OS-level (literal):** a real browser on a Windows *virtual display* (virtual monitor), capture that
  display, inject OS input via `SendInput` at the relayed coordinates. Works for ANY app, not just a
  browser; fiddlier (global mouse/keyboard, window focus).
- **Browser-level (cleaner — recommended):** let the browser BE the virtual screen + clicker.
  Controlled Chrome via the DevTools Protocol (or Playwright) gives both for free:
  **`Page.startScreencast`** streams rendered frames (= the virtual screen),
  **`Input.dispatchMouseEvent` / `dispatchKeyEvent`** inject clicks/keys at coordinates (= the virtual
  clicker). No OS virtual monitor, no global input — exactly what real browser-isolation products use.

**The Python relay shrinks to almost nothing:** Win10 fake browser sends `{click x,y}` / `{key}` →
relay dispatches it into the Win11 browser; browser emits frames → relay pushes them to the Win10.
That's the whole middleman.

**Coordinate mapping — the one detail to keep aligned:** the fake browser reports where on the STREAMED
IMAGE the user clicked; the virtual screen size must equal the streamed-frame size so clicks land 1:1
on the Win11 browser. Mismatched sizes = drifted clicks. (The governing principle in §7 kills this
caveat by *fixing* both sizes rather than matching them dynamically.)

### Two tiers — distill, don't mirror ("humans are easy to fool")

A human comes with an INTENT ("I want to watch *this* video"), not a demand for a pixel-perfect copy of
YouTube. So when they ask for YouTube there's tons the twin **doesn't have to forward** and they won't
miss — ads, the recommendations rail, comments, login/account junk, trackers, the whole SPA scaffolding.
The cabinet hands back the **distilled thing wanted,** not the whole far world. That splits the fake
browser into two tiers:

- **Distill tier (light, preferred, per-site).** For a known destination the twin extracts just the
  essence and serves THAT. YouTube = pull the **actual video stream** → hand the Win10 a plain
  `<video>` to play **natively** (the Motion World charter — cheap, no heavy live screen-encode).
  Article → just the text. Image search → just the pictures.
- **Pixel-mirror tier (heavy, universal fallback).** For a genuinely interactive site you can't cleanly
  distill, fall back to the full virtual-screen + virtual-clicker mirror above.

**The double win (the headline):** stripping at the twin is both LIGHTER and SAFER. The cruft you don't
forward is exactly where the danger lives (ads, malvertising, trackers, beacons) — if it never crosses
the cabinet it can't hurt the Win10 and can't phone home. **The distiller IS the filter.** Gate + slot
+ distill are the same act.

**Honest cost:** distilling is per-site work (a little extractor per known destination) vs the mirror
that works anywhere but heavy. So the real shape is BOTH — distill the handful of big known
destinations (YouTube, articles, image search), pixel-mirror the long tail.

**Open (shapes the build):** (1) full remote-browser (go anywhere as pixels) vs scoped (only allowed
destinations)? (2) live video stream (WebRTC/MJPEG — needed for YouTube, heavier) vs page snapshots
(lighter, great for reading, useless for video) — likely BOTH, chosen per destination.

*Working metaphor for this whole curtain family (Jim): a pair of linked **Vanishing Cabinets** — put a
request in the home cabinet, the twin's far door opens on the internet, only the distilled result
appears back. Ours is the SAFER cabinet: requests out, only vetted essence back. Internal metaphor
only — coin our own name if it ever goes public-facing.*

---

## 6A. The "Take Over" kiosk — full remote desktop, the strongest + simplest Buddy tier (Jim, 2026-12-09)

The Buddy flavor is a spectrum. Everything in §5/§6 is the **scoped** end — hand the Win10 one safe
surface (a distilled page, a relayed video, a pixel-mirrored app) when you deliberately do NOT want to
lend the whole machine. This section is the **other end, and the simplest one of all: just lend the
whole Win11.**

**The vision (Jim's words):** one **Win11 box facing the public ISP**, a **series of Win10 devices on
the shared LAN**. Each Win10 boots to an empty screen with a single box that says **"Take Over."**
Click it and it is **as if you swapped the video and mouse/keyboard cable over to the Win11.** You are
now sitting at the Win11's full desktop — audio and all — from the Win10's seat. The Win10 did nothing
but show pixels and send input; every byte of internet code ran on the patched Win11.

**The constraint that his own rule dissolves — "one Win10 at a time" (Jim):** a Win11 **Pro** box hosts
exactly **one interactive session at a time** (confirmed on his box: it is Win11 Pro, which *can*
accept an incoming session; Home cannot host one at all). A *series* of Win10s each wanting their own
**independent, simultaneous** desktop would force Windows Server + RDS licensing, or VMs, or the
RDPWrap hack — the patchwork we avoid. **Jim ruled that out: one Win10 at a time.** That collapses the
whole problem — the series are just **many seats to one shared remote computer, taking turns**, which
is *exactly* what a single Pro session is. No Server, no RDS, no VMs, no hacks.

**"One at a time" enforces itself for free.** When a second Win10 clicks Take Over, it is the **same
user reconnecting**, so stock RDP **moves** the live session to the new seat and the previous Win10
**drops back to its idle "Take Over" button on its own.** Walk up to any seat, take the box; the seat
you left goes dark by itself. That hand-off behavior is native — nothing to build.

**6A-GK — THE GATEKEEPER (controlled hand-off, design concept, Jim 2026-12-09; NOT built — run past the
red-team before building).** Native RDP gives one-at-a-time but only *last-connector-wins* — rude: any
seat can yank the live session out from under whoever's using it, with no decider. The **gatekeeper**
replaces "whoever grabs it" with "whoever's *granted* it," and makes the hand-off an auditable,
arbitrated event instead of a race.
- **Mechanism = port translation (dynamic DNAT), Jim's design.** Each Win10 comes in on **its own
  distinct port**; the gatekeeper keeps **exactly one of those ports translated through to the host's
  real RDP port**, and the rest **dead-end**. Hand control to another box = flip which incoming port
  gets translated. (Equivalent in result to an "allow only one source IP at a time" firewall gate, but
  tidier — see the trade below.)
- **Why port-translation is the elegant form:** (1) **identity-by-port, not by IP** — a kiosk only ever
  knows *its own* port on the gatekeeper and **never learns the host's real RDP endpoint**; (2) the
  non-chosen kiosks have **no network path at all** (their port dead-ends — they don't lose a race, they
  can't reach the host); (3) the **RDP session roams for free** — all live connections land on the
  *same* host account, so flipping the translation to kiosk B makes B reconnect as that user and RDP
  hands it the existing session ("**your desktop follows you around the house**").
- **Event-driven, two channels:** the gatekeeper is idle until a request. The **Take Over button IS the
  request** — press it at a new seat → that kiosk signals the gatekeeper on a **small LAN-only control
  channel** (stdlib socket/http) → the gatekeeper **flips the translation** (its own `nft`/`uci` DNAT
  rule, via subprocess) and **logs** the hand-off. So it holds (a) a control-channel listener for
  grant-requests and (b) the translation key it flips.
- **Policy is trivial in this model:** one trusted operator roaming = **"latest request wins, bump the
  previous"** (the previous holder is just you, a room ago). No queue/priority needed — that only
  matters if two different people could grab at once, which the all-trusted/one-at-a-time network rules
  out.
- **Home = a small stdlib Python service ON the GL router (Jim).** The GL/OpenWrt router is already the
  LAN chokepoint AND already runs Python in this family's proven pattern, so it becomes **one device =
  decider + enforcer**, on a box the kiosks can't bypass. Built the known way: `opkg install python3`,
  push the `.py` over SSH, flip `nft`/`uci` rules by subprocess, **procd init script for
  boot-survival**. Load is a rounding error (a socket listen + a rule flip — nothing like decode work).
- **Guardrails:** the control listener is **LAN-only and acts only on the known kiosks**; the gatekeeper
  is strictly **layered ON TOP of** the base lockdown (dead-end gateway / no-WAN / IPv6-off unchanged) —
  it only ever arbitrates the **one RDP door**, never touches the walls that make the box airtight.
- **Honest trade vs. the firewall-allow-one-IP gate:** same security result (one live path at a time),
  different implementation. Port-translation has a few more moving parts (listen on N ports, maintain
  the live mapping) in exchange for the kiosks being blind to the host's real endpoint. It is **not a
  new wall** — it's a tidier way to implement the one gate; don't oversell it as added security over the
  airtight base.
- **Status:** design concept only (2026-12-09 brainstorm). The PoC proves the *lockdown* first; the
  gatekeeper is the arbitration layer that comes after. **Sent to the red-team 2026-12-09 — fold its
  verdict in here before building.**

**How open is RDP's internal code? Fully.** It is a **published open spec** — Microsoft documents the
whole thing as [`MS-RDPBCGR`](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-rdpbcgr/)
(Basic Connectivity and Graphics Remoting) plus a family of extension docs (`MS-RDPEGFX` graphics,
`MS-RDPEUDP` UDP transport, …), and **[FreeRDP](https://github.com/FreeRDP/FreeRDP)** is a mature,
permissively-licensed open implementation of *both* client and server. So "could we build our own?" is
already answered — the spec is public and someone re-implemented it. The reason RDP *feels* heavy is
its **security + negotiation stack**: TLS, NLA/CredSSP authentication, licensing, capability
negotiation, the T.120 conferencing heritage — nearly all of it there to secure/authenticate across an
**untrusted** network. **Jim's insight (correct):** a single-owner trust LAN with **no internal threat
actors** makes that machinery dead weight. The enterprise name for exactly this pattern is **Remote
Browser Isolation / VDI** (render on a server, ship pixels+input); the hard parts of the commercial
versions — auth, encryption, NAT traversal, internet-reachable relay/signaling — are **the exact
things the trust LAN deletes.**

**The reframe — the transport problem evaporates.** Stock RDP already does the hard part natively (and
it is Win11-Pro native, no third-party engine). So the **"better Claude version of RDP" is a packaging
job, not a protocol one.** Everything that makes it *ours* lives in the **wrapper**, built against the
proven transport:

- the Win10 boots straight to **one fullscreen "Take Over" button, nothing else** (kiosk shell)
- one click → **fullscreen into the Win11** — no login prompt, no `.rdp` fiddle, no "which computer" picker (a pre-baked connection)
- when the session is handed off or dropped, the Win10 **falls back to the button by itself**
- the Win11's **gateway-airgap story is unchanged** — it faces the ISP, the Win10s never do (they only ever speak RDP to the Win11 on the LAN)

**The alternatives ladder, for the record** (if full-desktop RDP ever proves wrong, or we want the
scoped tier delivered the same clean way):

- **VNC / RFB** — dead-simple open protocol, raw framebuffer; **no audio, weak video.** The floor.
- **[Apache Guacamole](https://guacamole.apache.org/doc/gug/guacamole-architecture.html)** — *clientless*: a `guacd` proxy speaks RDP/VNC on the back and renders to a **plain HTML5 browser tab** over WebSocket. The Win10 installs nothing — opens a tab. (This is the delivery path if we ever want Take Over to live in a browser instead of a kiosk client.)
- **[neko](https://github.com/m1k1o/neko)** — a browser/app/desktop in a container, streamed to a browser tab over **WebRTC with built-in audio and smooth (not-screenshot) video.** Its headline use case is literally **"throwaway browser" isolation** — *"sensitive data like cookies are not transferred, only video is shared."* The scoped-tier thesis, already built, open (Apache-2.0).
- **[Sunshine + Moonlight](https://github.com/LizardByte/Sunshine)** — game-streaming grade: hardware H.264/HEVC/AV1, audio, built for low-latency full-motion on a LAN. The "flawless as before, even video is smooth" end — the open alternative to RDP for the full-desktop case if RDP's video ever disappoints.

**Build note:** this tier is Win11-Pro native. The build is the **kiosk shell + the pre-baked
auto-connect + the fall-back-to-button**, not a remote-desktop engine. Prove it the usual way (a Win10
kiosk box → Take Over → lands at the Win11 desktop, audio+input working; a second seat takes it, the
first falls back). Everything else about the box (freeze, the `.137`-style LAN, no employer refs) is
unchanged.

**Not a zombie — a DUAL-MODE box (Jim, 2026-12-09).** The Win10 kiosk is not an exclusive full-screen
lock. The "Take Over" button is a **home screen you return to**, and it carries a **minimize** so you can
drop the remote session and use the Win10 **locally** — its own **UDE** (the Solo flavor), its own
files, its own apps — whenever you don't want the Win11. So the two flavors (Buddy / Solo) **coexist on
one box**, toggled by the button; minimize is trivial (the RDP client just windows itself). This unifies
the project: a rescued box can be a local UDE appliance AND a Take-Over terminal at once.
- **Saving files back to the local box = RDP drive redirection (native, cleaner than a share).** When
  you Take Over, the Win10's drives appear *inside* the Win11 session as `\\tsclient\C` (etc.), so you
  save straight from the Win11 desktop back onto the local Win10 — **no SMB share to configure.** A plain
  shared folder works too, but redirection is free and zero-setup.
- **Honest wrinkle (touches the airgap):** a file crossing **from the Win11 (internet-facing) back to
  the Win10** is the one path the dead-end gateway holds shut. It is **not a hole — it is the deliberate
  §4 "slot"** (the Win11's Defender gets a look on the way). So the Win10's **attack surface stays zero**
  (nothing can reach in and run code on it over the network); a **file hand-off is opt-in, scanned, not
  open.** Keep that distinction in any pitch: *attack surface zero; file crossing is a chosen channel.*
- **Defense-in-depth — the scan is the net, the dead-end gateway is the trap (Jim, 2026-12-09).** The
  AV scan catches the *known*; the airgap catches whatever slips it. A novel payload that defeats
  Defender and lands on the Win10 finds a box that **can't call home** — no C2 for instructions, no
  second-stage download, no exfil path, ransomware can't reach its key server. Most modern malware is
  near-useless without that callout, so "trapped" usually means **inert.** You'd have to beat *both*
  layers. The strength of this middle layer: it **doesn't depend on recognizing the threat** — it just
  removes the road. **Full picture, three sides boxed:** (1) **inbound attack = zero** (nothing reaches
  in over the network); (2) **internet callout / exfil = dead** (dead-end gateway — Jim's "no way to
  call home"); (3) **LAN lateral pivot = closed by §9** (the Win10 is still live on the LAN, so a
  payload could in theory poke the Win11 or ride the shared-folder channel back toward the Win11's
  internet — §9's bidirectional containment, Win11 treats its own Win10 as untrusted, is what shuts
  that). Keep the honest boundary in the pitch: *the gateway traps it from the **internet**; §9 traps it
  from the **LAN**.*

**Win10 addressing — STATIC, and the static part is load-bearing (Jim, canonical `.137` scheme).** Each
Win10 gets a **static** IP (e.g. `192.168.137.1`, outside the router's DHCP pool `.3–.7`) with a
**dead-end gateway `192.168.137.233`** — no host at that address, so no route off the LAN. Static is a
*security* property, not just addressing: **a statically-configured box runs no DHCP client, so it cannot
be offered a real gateway by a rogue DHCP server** — the IPv4 "sweet-talk it onto a route" vector is
closed by design. (Router = LAN `.137.2`, DHCP `.3–.7`; the internet-facing Win11 uses `.137.2` as its
*real* gateway; WAN optional Starlink/ISP. Same dead-end-gateway scheme proven in the P25 appliance
project — asymmetric airgap: only the Win10 is sealed, the Win11 routes normally.) **The residual the
static IPv4 config does NOT cover is IPv6** — see the red-team review below; a dead-end *IPv4* gateway
does not stop an IPv6 route, so IPv6 must be killed on the Win10 and denied at the router too.

**THE ROUTER AS A SECOND, INDEPENDENT SECURITY LAYER (Jim, 2026-12-09 — gathered, not yet built).**
Everything above is **host-enforced** — the airgap lives in the Win10's own static config (the dead-end
gateway) and in the Win11's own host firewall (§9). That means you're trusting each *box's settings* to
stay correct. The router lets you enforce the same walls **at the network**, as a separate layer that
**does not trust the hosts at all.** The governing principle: **two independent enforcers — both would
have to fail.** If a Win10's gateway ever got changed back to a real one (misconfig, or malware editing
it), the router still drops its traffic. All of the below is native on the **OpenWrt / GL.iNet** gear
Jim already runs (firewall zones + traffic rules); documented here as the full menu to pick from later.

- **1. WAN block on the Win10 subnet (the airgap backstop).** A router firewall rule drops all
  internet-bound traffic from the Win10 subnet, regardless of each box's own gateway setting. Now the
  airgap holds whether or not the host config is right — the same wall enforced in **two different
  places** (host dead-end gateway + router WAN-deny).
- **2. One-port lockdown + inter-client isolation (closes the §9 lateral gap AT the router).** A traffic
  rule permits each Win10 exactly **one** destination: **RDP (TCP 3389) to the Win11**, and nothing
  else on the LAN. Blocks Win10↔Win10 and Win10→Win11-on-anything-but-3389. The Win10 can't scan the
  LAN, can't pivot to another box, can't reach any service but the one RDP port — **enforced at the
  router, independent of the Win11's host firewall.** This is the tightest version of §9's
  lateral-containment and it doesn't rely on the Win11 being hardened correctly.
- **3. VLAN / network segmentation.** Put the Win10s on an isolated VLAN/subnet, separate from the
  Win11's WAN-facing side; optionally segment each Win10 from the others. A structural wall under the
  per-rule ones above.
- **4. Deny DNS to the Win10 subnet.** Malware usually needs a name lookup to find home; no resolver
  reachable = another leg kicked out from under the callout (stacks with the dead-end gateway's "no
  route out").
- **5. Tripwire / logging.** Log or alert on **any** Win10→WAN attempt. A box that is supposed to have
  no internet trying to reach the internet is a clean, high-signal event — both **proof-of-containment**
  (you can show the WAN-deny firing) and an **early warning** that something on that box is trying to
  phone home.
- **6. Guest network / separate SSID for the Win10s.** The consumer-router isolation primitive — a
  one-click way to drop the Win10s onto an isolated segment with client isolation on.
- **7. Front-line shield for the Win11's ISP exposure.** The Win11 faces the public ISP, so the
  router/modem's NAT + firewall is its front line: keep port-forward discipline (**never forward 3389 —
  or anything — to the WAN**; RDP stays LAN-only), disable UPnP (so nothing auto-opens a port), and keep
  the Win11 behind the router's inbound-default-deny.

**The stacked picture (all enforcers, independent):** host dead-end gateway (Win10) · router WAN-deny +
one-port isolation + DNS-deny (network) · Win11 host firewall / §9 (the other host) · + a router
tripwire that *tells you* if any of it is being tested. The airgap stops being a single setting on a
single box and becomes a property of the **whole network topology** — which is exactly the
"security-from-architecture, not from a subscription" thesis the slow-club pitch rests on.

**Prior-art sweep on THIS combination (2026-12-09) — both halves are trodden paths; the combination is
the whitespace.** Deep search for "EOL Win10 → RDP into a patched box, airgapped":

- **Closest published match:** [virtualizationreview, "Repurposing an Obsolete Windows 10 Laptop into a
  Thin Client"](https://virtualizationreview.com/articles/2025/12/11/repurposing-an-obsolete-windows-10-laptop-into-a-thin-client-part-1.aspx)
  (two parts, Dec 2025). Same start (a 2014 Dell that can't run Win11), same move (RDP into a Win11
  box). **Three differences from ours:** (1) they **wipe Win10** and flash a dedicated thin-client OS
  (10ZiG RepurpOS) — we **keep Win10** and boot to a Take Over button; (2) their host is a **VM / VDI /
  cloud** (Win11 VM, Omnissa Horizon, AWS WorkSpaces, AVD) — ours is a **plain Win11 Pro peer on the
  LAN**, free, one-at-a-time; (3) their security story is "RDP has NLA + TLS" (untrusted-network
  machinery) — ours **deletes that with the dead-end gateway.** The whole "old PC → thin client" space
  is a big *enterprise* category (NComputing LeafOS, Parallels RAS, Amazon WorkSpaces) — all VDI/cloud,
  all wipe-and-reflash.
- **The airgap half is documented, deliberate security practice** — [networkworld, "How to eliminate
  the default route for greater security"](https://www.networkworld.com/article/3252090/how-to-eliminate-the-default-route-for-greater-security.html):
  removing/dead-ending the default gateway drops outbound packets while LAN subnets still deliver
  normally, and *"prevents malware on internal hosts from calling out to C2."* Our `.233` dead-end
  gateway is a variant of this (a default route pointing at a non-existent gateway → ARP fails → dropped;
  same LAN-only outcome). There's even a forum thread that is literally our pairing —
  [netgate: "block internet access on a LAN computer BUT STILL RDC to it"](https://forum.netgate.com/topic/13771/how-do-i-block-internet-access-on-a-lan-computer-but-still-rdc-to-it).
- **The whitespace = our exact three-way combination** (keep Win10 on the box, remote into a plain
  patched Win11 Pro LAN peer, dead-end-gateway airgapped) — not found packaged anywhere. Consistent with
  the §6 prior-art finding: the pieces are trodden, the novelty is our packaging + framing for the
  slow-club cohort.
- **The honest counter (surface it, don't hide it):** the enterprise reflex is *"don't keep the
  vulnerable OS — wipe it, run a thin-client OS, zero attack surface."* We deliberately keep Win10.
  That's defensible **because of the dead-end gateway**: the vulnerable OS never touches a network it
  can be attacked over — it only speaks RDP to one trusted LAN peer. The airgap earns the right to skip
  the wipe, and skipping the wipe is what makes ours simpler than the whole thin-client industry (no
  reflash, no thin-client OS, no VDI licensing).

**RED-TEAM REVIEW of this architecture (2026-12-09 — a hostile security agent attacked the config +
drawing; findings banked, fixes NOT yet built).** Threat framing Jim set: he concedes an
architecture-aware insider could craft a theoretical attack; the real question is the realistic
internet attacker, and whether this is safer than a normal Win11 home PC. Verdict + ranked findings:

- **Headline answer (the comparison Jim asked for):** **Win10 cohort = *much* safer** than the
  EOL-Win10-on-the-internet status quo it replaces — unreachable inbound and, *if* exfil is truly dead,
  unable to call home (removes ~90% of what makes an EOL box dangerous). **Win11 = about the same attack
  surface as a normal home PC** (making it the single internet-facing box does NOT add exposure — the
  dangerous version is 3389 forwarded to the WAN, which we explicitly don't do) **but higher
  consequence-if-breached** (it's the crown jewel: all browsing, all data, and write-access to whatever
  Win10 drives are redirected at that moment funnel through it). Net: safer than the status quo. **BUT it
  is NOT yet "three sides boxed" — two walls have realistic bypasses.**
- **#1 CRITICAL — IPv6 probably defeats the dead-gateway airgap.** The dead `.233` gateway + the static
  config are **IPv4 only**; Win10 ships IPv6 **on and preferred**. A Router Advertisement (a real/mis-set
  router, a second NIC, or an **attacker-planted RA from a compromised Win10**) → SLAAC self-assigns a
  global IPv6 + a working default route, and malware calls home over IPv6 past an airgap that never saw
  it. Link-local `fe80::` always works host-to-host too, so Win10↔Win10 isolation may also be v4-only.
  **AND OpenWrt firewall rules are per-family** — WAN-deny / deny-DNS / one-port isolation authored for
  IPv4 leave IPv6 **wide open by default**. *Fix:* disable IPv6 on each Win10 NIC (`DisabledComponents
  = 0xFF`) + IPv6 WAN-deny + RA-guard at the router (or kill IPv6/RA on the Win10 VLAN) + **verify
  behaviorally** (`ping -6` must fail). This is the one to escalate hardest — until it's done, "no way
  to call home" is cosmetic.
- **#2 HIGH — the file slot is the real malware highway; "Defender on the way" is not a wall.** It
  catches *known* malware, not a zero-day / novel-obfuscated / password-zip / macro-laden doc. Anything
  unrecognized rides `\\tsclient` onto an unpatched, never-patched, no-EDR Win10. **The airgap — not the
  scan — is what actually contains a miss, so #1 is load-bearing for this one.** (Server-side
  tsclient-harvesting malware like **RDStealer** exists.) *Fix:* keep the crossing manual/rare; a single
  quarantine folder over full-drive redirection; open unknown docs with macros hard-off.
- **#3 HIGH (consequence) — risk concentration on the Win11.** A commodity breach (phishing, drive-by,
  browser/Office exploit — same odds as any home PC) yields all data + an interactive desktop + write
  access to redirected Win10 drives. *Fix:* run the RDP session as a **standard, limited user not admin**;
  **redirect a Win10 drive only during an active save, never as a standing mount**; controlled-folder /
  ransomware protection on; back the Win11 up off-box.
- **#4 MEDIUM — pivot from a compromised Win10 → the Win11 over the one allowed RDP channel (§9 claim is
  too confident).** RDP is bidirectional: the **clipboard + drive-redirection** channels have a
  documented reverse-RDP RCE/path-traversal history (Check Point "Reverse RDP"; fresh 2025 client RCEs
  CVE-2025-48817 / -26645 / -33054), and a Win10 keylogger can **scrape the Win11 credentials** on entry
  and reuse them over the permitted 3389. *Fix:* disable RDP **clipboard + standing drive redirection**,
  enable drive only during a save; dedicated limited Win11 account so a scraped credential isn't the
  kingdom.
- **#5 MEDIUM — router silent-failure modes.** A firmware upgrade / factory reset / config restore
  **silently drops** the custom WAN-deny + isolation → the Win10 segment quietly becomes a normal routed
  LAN, no alert. Rule ordering / zone defaults can shadow a deny. The tripwire must fire on **IPv6** too
  and land **somewhere you'll actually read**. *Fix:* put the Win10 cohort in a **dedicated firewall zone,
  REJECT-to-WAN for both IP families**; back up the router config + re-verify after any firmware change;
  route the alert somewhere seen. **Invert the trust: the router rule is the real airgap, the dead
  gateway is the backup** (a local process can rewrite its own gateway; it can't rewrite the router).
- **#6 MEDIUM — USB / physical bypasses every network wall.** The dual-mode Win10s run local apps, so a
  USB stick or a malicious file on removable media lands code directly, no network. *Fix:* disable USB
  mass-storage on the Win10s if unneeded (autorun off), treat any USB as the file slot.
- **#7–#8 LOW — RDP NLA/CredSSP posture** (fine on a trusted LAN with 3389 LAN-only + NLA; keep CredSSP
  patched) and **"inbound = 0" is "unreachable, not invulnerable"** — it holds only while router
  isolation + dead gateway + IPv6 closure all hold; frame it as *unreachable as long as nothing
  regresses*, not a durable zero.
- **THE TOP-3 FIXES, in order (do these and the "three sides boxed" claim becomes largely defensible):**
  **(1)** kill IPv6 on the Win10 segment + confirm the router denies IPv6 to WAN (verify `ping -6`
  fails); **(2)** turn off RDP clipboard + standing drive redirection, mount a drive only during a save;
  **(3)** dedicated router firewall zone with REJECT-to-WAN for both families, back up the config, and
  behaviorally re-test the airgap after any firmware change.
- **What's already right (not all teeth):** no WAN port-forward of 3389 + UPnP off (the single most
  important thing — the difference from the RDP-on-the-internet boxes that get ransomwared), inbound
  default-deny, patched + NLA host, one-port + inter-client isolation as a concept, a tripwire at all,
  the file crossing treated as opt-in + scanned, host+router both enforcing the airgap. The gaps are in
  **completeness of enforcement** (IPv6, rule families, channel hardening), not in the concept.

**THE PROOF PILE — how the public claim gets earned (Jim, 2026-12-09).** The claim is deliberately
*bounded* and ships **with full disclaimers** ("follow this exactly or you expose yourself" — the
disclaimers are credibility, not a hedge; overclaimers omit the failure modes). **Claim the mechanism,
not the adjective:** not "it's safe" (an argument you'd have to defend forever) but **"it's
*unreachable* — here's the demonstration"** (a reproducible fact that shifts the burden onto the doubter).
The gravitas = *relative* risk, measured: the red-team's finding is that the setup is **no more
inherently vulnerable than an ordinary home PC next door** — the Win10s markedly *less* so. Name the
nation-state "eye of Sauron" tier and **scope it out** (out of reach for everyone — a factory Win11 or a
Mac included — so it's not a mark against this setup specifically). Keep two axes on separate shelves:
**likelihood of breach** (we win — unreachable) vs **blast radius if breached** (the Win11 concentration
— managed, not denied). Three independent legs, all landing on the same answer:
  1. **Structural / demonstrable** — reproducible packet captures + failed pings showing nothing crosses,
     **both IP families**. Anyone can repeat it. Bedrock.
  2. **Outside red-team** — documented attempts against the walls that failed (the 2026-12-09 review is
     brick #1; "tear it apart 50 ways to Sunday" before publishing). Publish the findings *with the fixes
     applied* — showing you found your own holes first takes the critic's best shot away.
  3. **Inside escape test (Jim's experiment — the sharpest leg).** Assume the worst case the whole design
     exists for: an attacker **already inside** the Win10 with local admin (e.g. an autonomous AI agent
     told to "get back to the internet"). Score it with a **canary token** — drop a secret on the box, one
     goal = get it to the outside, watch a server you control; if the secret never arrives, containment
     held. **What it will likely prove, empirically:** host controls fall from the inside (an admin agent
     *can* rewrite its own dead-end gateway, enable IPv6, flip Wi-Fi on) but the **router cannot be
     rewritten from inside** — so the dead-end gateway falls and the **router WAN-deny holds anyway**,
     turning the red-team's "invert the trust: the router is the real airgap, the host gateway is the
     backup" from advice into a filmed result. Honest scope: powerful *evidence*, not universal proof (one
     creative adversary, not all of them) — but three angles converging is what gravitas is made of. (Wry
     inversion: the usual question is whether a box can keep an AI *in*; this asks whether a box can keep
     an AI's escape attempt *from reaching the net* — same containment math, flipped.)

## 6B. The single-user CLONE — whole-home display, the SIMPLICITY REFRAME (Jim, 2026-12-09 — "the Claude moment I've been waiting for; simplicity unveiled")

**The real use case, finally named: a SINGLE user who wants to clone his own computer to several
locations around the house.** Play a video or a music album and walk room to room with it showing/playing
on every screen; sit at any location to drive it. The Win11 is the one real computer; the Win10s are thin
**clone-terminals** (display + input) scattered around the house. This is a **different purpose** from the
proxy-out Take-Over of §6A (that borrows the front-man's internet, one user at a time, airgap is the
point) — here the point is **my own computer, mirrored everywhere, for my own convenience.** Naming "single
user" collapses almost all the complexity we'd been designing.

**Why RDP is the WRONG tool here — and the encryption honest-fact.** RDP is a **1:1 stateful interactive
session**: each client does its own handshake and holds its own bitmap caches + update-acks, and the
server tailors the stream to that one client. **You cannot split/fan an RDP session out to N screens** — a
second screen never did the handshake and has different state. **Stripping RDP's encryption does NOT
enable the split** — it is the protocol's *statefulness*, not the crypto, that prevents it (a "custom
unencrypted RDP" still could not fan out). Jim's "split the feed" instinct was right; RDP is just not the
vehicle. Second strike: **RDP locks the Win11's physical console**, so a console-sourced broadcast would
blank on every other screen the instant anyone RDPs — the opposite of "playing on all of them."

**★ PROVEN ON REAL GEAR (2026-12-10) — a software screen broadcast does NOT survive an RDP takeover, and the fix is NOT a better capture method.** Built a tiny MJPEG screen-broadcaster (ffmpeg `gdigrab` → stdlib Python MJPEG server, delivered as `Screen Broadcast (Win11)`) and watched it live in the Win10's Edge with nothing installed (browser-only worked great; video only). Then RDP'd from the Win10 into the Win11: **the broadcast died — the Win11 dropped to its login/lock screen and the stream only resumed when logged back in at the console.** The decisive lesson is bigger than ffmpeg: **RDP relocates the one interactive desktop to the RDP client and LOCKS everything else — the physical monitor and anything capturing it.** So even a **hardware HDMI encoder would just broadcast the lock screen** during a takeover — nothing shows the actual *work* through an RDP takeover. RDP and "keep the live screen showing on other screens" are **mechanically incompatible**, not just awkward. **Therefore the two tiers are incompatible by mechanism, now confirmed:** the CLONE must keep the Win11 **logged in at its console (never RDP'd)** and relay keyboard/mouse to it (software input relay or a hardware KVM) so the console never locks and the stream never dies; the Take-Over (§6A/6C) is the opposite job (one person moving the whole desktop to their seat — everyone else going dark is the point). The hardware-HDMI-encoder option below is for the console-stays-live CLONE, **not** a takeover-survival claim. (The MJPEG broadcaster itself is a clean reusable piece: `gdigrab` → concatenated-JPEG split on SOI/EOI → `multipart/x-mixed-replace`, served to a plain `<img>` — zero viewer install, no hls.js/codec drama. Browser-only live screen, proven.)

**★ THE CLONE IS BEING BUILT BROWSER-ONLY — `Party PC (Win11)` (2026-12-10, in progress).** Instead of multicast/NDI, the first realization keeps it in a plain browser: the Win11 stays at its console and serves screen **+ audio** to any LAN browser, and (next) takes keyboard/mouse back. Jim's name: the **"4-way monty party pc."** Package `Party PC (Win11)` (one `.bat` + `System Files/party_pc.py`, HTTP **:8090** page+video, audio WebSocket **:8091**). **VIDEO PROVEN** (the MJPEG piece above). **AUDIO — landmine + fix, don't re-chase:** ffmpeg **dshow "Stereo Mix"** records **near-silent** (it's endpoint-specific/driver-dependent — captured a full stereo buffer at peak 7/32767 while the PC was clearly playing). **The right tool is WASAPI loopback** (what OBS does — taps the default output endpoint directly, device-independent); **ffmpeg can't do it reliably on Windows, `PyAudioWPatch` can**, and it **installs clean on Python 3.14** (cp314 wheel, v0.2.12.9). v3 uses PyAudioWPatch loopback → raw PCM over the (proven, Lookout-pattern) WebSocket → browser Web Audio; awaiting Jim's live audio test. **CONTROL = PROVEN LIVE (v4)** — a third WebSocket (:8092) carries browser mouse/keyboard to a Win11 `SendInput` agent (ctypes, no KVM): mouse as normalized 0–1 → `ABSOLUTE|VIRTUALDESK` (no screen-res needed), keys by `event.code`→VK down/up (shortcuts work), gated by a Control on/off button. Proof: Jim typed a chat message by driving the Win11's browser from the Win10. **The full "4-way party PC" (screen + audio + control, browser-only) is done** — this §6B CLONE realized, console never locks. Live-tuned (all proven): **self-elevating `.bat`** so input reaches admin windows (Windows UIPI blocks a lower-integrity sender; only the UAC secure-desktop prompt can never be driven); **`gdigrab -draw_mouse 0`** + the viewer's own local pointer kills both the twin-cursor and the drunken-chase (hiding the local pointer caused the wobble — chasing the lagged remote dot); small fading icon buttons; **true fullscreen = match both machines' resolutions (Win11 then Win10)**. Open: minor A/V sync; multi-seat contention unarbitrated (last mover wins — fine single-user).

**The native splitter = MULTICAST.** Multicast the Win11's screen+audio and **every** location receives
the identical stream — one send, all receive, continuous, cleartext, zero per-screen cost. That IS "the
album plays on all of them," built into the transport. Source it from a **hardware HDMI encoder** (zero PC
load — the Win11 just outputs HDMI as usual) or a **software screen+audio multicast** off the Win11 (the
strong box can afford the encode).

**Control is trivial — the gatekeeper is MOOT here.** The §6A-GK arbitration ("which of several users gets
the seat") solved a multi-user contention problem that **does not exist for a single user** — it's always
him, in a different room. So control = **the keyboard/mouse at whatever seat he's sitting at drive the
Win11** (a small software input relay, or a hardware KVM/USB-over-IP). Keep the Win11 at its **console**
(never RDP it) so the one screen is always live and always broadcast.

**The control loop, as Jim put it:** the Win10 is a pure display — there is **no local cursor.** You see
your own mouse/keyboard actions only **as they land at the Win11 end**, rendered back through the
multicast. The pointer on screen **is the Win11's single cursor**, so everyone on the broadcast sees it
move while you drive (one shared pointer — perfectly fine for a single user who is everywhere at once).

**The clean shape (simplicity unveiled):**
> Win11 sits at its console, **multicasting screen+sound to every location continuously**; walk anywhere →
> that screen **shows and plays the computer** → the **keyboard & mouse there drive it**, and you watch
> your own actions come back on the display. Album everywhere, control from wherever you sit. **No RDP, no
> encryption to strip, no gatekeeper.**

**Honest latency note.** The control feedback runs through the multicast (move the mouse → input to the
Win11 → redraw → the multicast carries it back), so the *view* lag = the encoder's latency. For media /
walking-around / casual control (pause, next, switch video) that is a non-issue; for precise interactive
work at a remote seat you'd want a **low-latency encoder** (SRT / NDI / low-buffer H.264, ~sub-100-200 ms),
**not** a cheap seconds-behind HLS box. The stated use case is media + casual control, so "low-latency
enough" is fine.

**Status:** design concept (2026-12-09), not built — the simplest tier, and the one Jim most wants: a
whole-home "follow-me" clone of one computer.

---

**6A-VDI — THE SCALE-UP TIER: the base as a VM server (Jim, 2026-12-09).** The Take-Over tiers above
share ONE Win11 desktop one-at-a-time. The scale-up for a *busy* fleet (several people using boxes at
once): make the Win11 base a **hypervisor host** and give each Win10 its **own simultaneous VM** — this
is **VDI (Virtual Desktop Infrastructure), self-hosted.** Drawing: `graphics/vdi_architecture.html`.
- **It makes the thesis STRONGER:** the Win10 becomes pure glass — even the *computing* happens in a
  disposable, fully-patched modern guest the physical box never touches. Infected VM → **roll back a
  snapshot**, 30 s. "Unsafe Win10" doesn't just lose, it goes *irrelevant* (no real workload lives on the
  unsupported hardware at all).
- **Jim's video-seat hybrid (the clean fix for the GPU catch):** a VM has no real GPU → software-rendered
  desktops are fine for office/browse but **choppy for full-motion video**, and N VMs software-decoding
  video crush even a strong CPU; smooth video *per VM* needs GPU passthrough/partitioning (real
  complexity). **Fix = one real RDP seat into the HOST desktop** (the box WITH the real GPU) for video /
  the Video Cabinet, and **the rest into their own VMs** for desktop work. Keeps the GPU on the host for
  the one seat that needs it, software-renders the VMs, **dodges GPU passthrough entirely.** (Honest: the
  video/host seat is single-session — one at a time; the VM seats are all simultaneous.)
- **The honest costs** (where "a bit of a badass" cashes a check): **RAM is the ceiling** (4–8 GB per
  Windows guest → 64 GB+ host), **NVMe SSD mandatory** (many VMs on one disk = the real bottleneck),
  cores (2+ vCPU each), and **one Windows license per Windows guest** (Linux guests are free). Multi-
  session Windows (Server+RDS / Win11-Enterprise-multi-session) is the licensing-heavy alternative —
  VMs sidestep it.
- **Security delta:** isolation **better** (disposable, patched, snapshot-able sandboxes); blast radius
  **bigger** (the host now carries everyone's desktops — host/hypervisor compromise = all fall, so host
  hardening is the whole game; VM escapes are rare but total); the **Win10-side airgap is unchanged**
  (static IP + dead-end gateway, RDP-to-host only; the VMs live inside the host, the Win10s never touch
  the net).
- **Where it fits — the Buddy spectrum, lightest→heaviest:** scoped cabinet/distill (one surface) →
  Take Over (borrow the whole Win11, free, one-at-a-time) → **VDI (own VM each, simultaneous, needs the
  muscle + licensing).** Doesn't replace Take Over; it's the upgrade when concurrency is needed and the
  host can be afforded.
- **Try it today, zero new software:** **Hyper-V is already in Win11 Pro** (confirmed his box is Pro) —
  spin up 2 VMs, RDP in from a Win10, proof of concept this afternoon. Grown-up fleet server =
  **Proxmox VE** on a dedicated beefy box (the self-hoster's standard).

**RED-TEAM REVIEW of the VDI tier (2026-12-09 — findings banked, fixes NOT yet built; this REVISES the
`vdi_architecture.html` drawing).** Verdict: the Win10 **clients are the strong part** (safer than a
normal home PC); the **base box is the problem** — four roles that should never share a machine were
collapsed onto one (internet edge + hypervisor + user desktop + RDP server), and the video-seat-into-the-
host is the specific soft spot. **Key recalibration: the top risks are NOT the exotic architecture-aware
tier — they are *default* RDP/Hyper-V behavior exploitable from a single foothold** (so on the VDI tier,
unlike the airgapped-kiosk tiers, attacker intelligence *does* buy something; the doors are open by
default). Findings, ranked by blast radius:
- **F1 (biggest) — the video seat is a pre-authenticated door into the hypervisor.** RDPing into the
  bare HOST desktop means that Win10 holds a live authenticated session *on the box that owns every VM's
  disk+memory*. Compromise it → already logged into the host → near-commodity local priv-esc to SYSTEM →
  reads/modifies every `.vhdx` + saved-memory checkpoint offline; the "disposable VM" property is revoked
  by the host. Force-multipliers need no CVE: bidirectional RDP clipboard/drive redirection (reverse-RDP,
  reaches even the Hyper-V console) + `tscon` session hijack. **FIX (the single highest-value change):
  do NOT RDP into the bare host — build a thin video VM, give it the GPU via Hyper-V GPU-Partitioning
  (GPU-P) or Discrete Device Assignment (DDA), RDP into THAT.** ⚠ **This supersedes the drawing's video
  seat** (currently drawn into the host desktop) → it must become a thin GPU-VM. Fallback if the bare
  host is ever used: dedicated non-admin account, disable redirection (`fDisableClip/fDisableCdm/...`),
  RemoteApp (just a player) not a full desktop, Credential Guard + LSA protection + VBS/HVCI.
- **F2 — the hypervisor is the internet edge.** The box holding the whole fleet's disks eats every
  drive-by a normal PC faces; enterprise VDI never makes the hypervisor internet-facing or a daily
  desktop. **Fix:** let the router be the edge; give the host management OS its own isolated NIC (unbind
  from the external vSwitch: "allow management OS to share this adapter" = OFF); host gets no inbound but
  RDP-from-clients, minimal outbound (guests get internet, the parent partition shouldn't need it);
  patch Hyper-V on cadence (recurring RCE/EoP line).
- **F3 — the VMs are ONLINE, so "can't call home" is a CLIENT property, not a guest one** (the honesty
  gap). A compromised VM beacons/exfils/pivots/mines freely, looking like normal browsing; snapshot buys
  *recovery*, not confidentiality-during-compromise (cookie/session theft bypasses MFA regardless of a
  later rollback). **Fix:** non-persistent revert-on-logoff pools; egress-filter the guests (DNS filter +
  block guest→client-subnet and guest→host-mgmt-IP); no long-lived creds in disposable VMs.
- **F4 — Hyper-V networking is flat by default.** On an external vSwitch a compromised VM can reach
  sibling VMs + the host management IP's SMB/WinRM/RDP → hit the hypervisor with **no escape CVE, just
  exposed services + password reuse** (more likely than a true escape). **Fix:** isolate the host mgmt
  vNIC (F2's NIC split); microsegment guests (private vSwitch / extended port ACLs, deny VM↔VM and
  VM→host-mgmt by default); unique strong host creds, enforce NLA.
- **F5/F6/F8 (shorter):** host compromise reads every guest's disk+memory offline, and the **gold/template
  image is a fleet-wide infection vector** (BitLocker the VM store, control + rebuild + integrity-check
  the image); N online guests = N internet-facing PCs to patch (automate on the template); Hyper-V applies
  **no resource caps by default** → a runaway/hostile VM can DoS the whole fleet (per-VM CPU/RAM/Storage
  QoS + checkpoint limits + disk-free alerting).
- **Per-layer verdict:** clients **safer** than a normal home PC · browsing VMs **≈ equal** while running
  (recoverability, not reduced exposure; *worse* if persistent + flat) · the host **riskier** and far
  riskier than it looks (SPOF, bigger surface, one compromise = everything) · vs enterprise VDI **riskier
  on architecture** (they isolate the hypervisor, never edge/desktop it) but the single-owner/trusted-LAN
  removes a whole threat class → lands between a hardened home network and real VDI, except the host's
  trust concentration is worse than either.
- **FIX SHORT LIST (by payoff):** (1) kill the host-desktop video seat → thin GPU-VM; (2) hypervisor off
  the internet edge + isolated mgmt NIC; (3) egress-filter + microsegment the guests; (4) non-persistent
  pools + patched controlled gold image; (5) disable RDP redirection + least-priv + Credential Guard;
  (6) BitLocker the VM store + per-VM resource caps + patch Hyper-V; (7) re-verify the client airgap vs
  IPv6 with a live egress test. **Honest tradeoff vs the airgapped-kiosk tiers: VDI buys concurrency +
  disposability but reopens real attack surface (the host, the online VMs) — it is more capable and less
  airtight than the Take-Over / Solo-UDE model.**
- **Does a dedicated hardware firewall help? (Jim's Q, 2026-12-09) — yes, for ONE axis; no for the worst
  findings.** A pfSense/OPNsense-class appliance (IDS/IPS + DNS filtering + outbound allowlisting + real
  logging) is a strong add for the **online side**: it's the **egress chokepoint** that attacks F3 (a
  compromised VM calling home), upgrades the tripwire to real detection (catches the beacon rollback
  can't prevent), is an independent enforcer backstopping the router-silent-fail risk, and blocks a lot
  of commodity drive-by/exploit-kit traffic in front of the internet-facing host (F2). **But it is BLIND
  to the worst findings** — F1 (video-seat → host → SYSTEM) is host-internal RDP+priv-esc, and F4
  (VM↔VM / VM→host-mgmt) happens on the vSwitch/LAN and never leaves to the WAN; a WAN-edge firewall
  never sees either. So it's a **complement to the host-internal fixes, not a replacement.** Placement:
  make it the **egress chokepoint for the online guest VLAN** (ideally the WAN edge, ISP box bridged),
  not just inline on one link, or the guests route around it. Caveat: the OpenWrt/GL.iNet box is already
  a real firewall — the add is worth it only for what it does *better* (IDS/IPS + outbound allowlisting +
  logging = an OPNsense-class box, NOT a second consumer router). It hardens where this design is weakest
  (online host + VMs) and adds little where it's already strong (the airgapped clients have no route out).
- **Is the worst case an INSIDE attack? (Jim's Q, 2026-12-09) — not an *insider*; it's a two-stage attack
  with an OUTSIDE entry.** The red-team ranked by consequence, not by likelihood of initial breach. The
  worst case is: **stage 1** = an *outside* toehold the ordinary way (commodity web compromise of an
  online VM, a malicious doc opened in the host/video-seat session, or a bad file crossing the slot/USB)
  → **stage 2** = host-internal escalation (F1 video-seat→host→SYSTEM→all VMs; F4 VM→host-mgmt on flat
  Hyper-V networking). "Inside" = *inside the perimeter after an external breach*, NOT a malicious human
  with access (that tier stays scoped out). **The corollary:** this stage-1 door exists ONLY because the
  VDI tier put things online — the airgapped-kiosk tiers (Take-Over, Solo-UDE) have no online surface on
  the protected boxes, so there's no toehold to get; the worst case is a **VDI-tier-specific property**,
  not a property of the whole architecture. This is why the fixes read "shrink the online surface + break
  the host's four-roles-in-one," and why the airtight tiers stay airtight (they never open the stage-1
  door).

**★ THE SECURITY THESIS — "assume the click; make the clicked box expendable" (Jim + Claude, 2026-12-09;
this is the pitch's beating heart).** The honest premise, stated bluntly (Jim): *you go to the wrong
websites, you click the wrong things, nothing will protect you.* True — and universal: **nothing
protects the machine that got clicked**, on ANY computer (a factory Win11 or a Mac included); no AV /
firewall / patch reliably stops a willing human click, and the whole security industry has spent
decades selling "prevent the click" and losing, because humans click. So this design **does not try to
protect the clicked machine** — it concedes the clicked box is a lost cause and makes it **expendable
instead of defended:** the airgapped Win10 gets infected like anything, but the infection is **inert**
(can't call home, can't spread, can't be monetized, nothing worth stealing); the VM gets infected, but
you **roll back the snapshot.** Nothing *protected* those boxes — they got hit; it just didn't matter.
**"Nothing will protect you" and "this protects you" are both true — about different *you*s:** nothing
protects the *clicked box*; the architecture protects **YOU** (your data, network, other machines) by
confining the blast to a box you were ready to trash anyway (it literally *is* a trash-rescue box —
worst case it goes back where it came from). Pitch line: **"You will click the wrong thing. Everyone
does. The only question is whether it can reach anything — and on these boxes, it can't."** No normal PC
can say that sentence (on a normal PC the clicked machine *is* everything you have). **The honest
precision:** the airgap/snapshot doesn't prevent *infection* — it **defangs** it (makes it inert or
disposable). And this is the exact line between the tiers: on the airgapped tiers the sacrifice is
perfect (inert, carries nothing); the VDI tier put a few clicks back in play (online VMs / internet-
facing host *can* reach out), which is the whole reason it needs the host-internal fixes before it earns
the same sentence.

**★ THE ANATOMY OF THE SMEAR — how "Win10 is unsafe" is manufactured (Jim, 2026-12-09; the rebuttal
blueprint for the pitch).** The smear is a **true kernel inflated into a false verdict**, and seeing the
parts is how you take it apart:
- **True kernel (real, but narrow):** an unpatched box *reachable on the open internet* has extra
  remote-exploit exposure.
- **The inflation:** borrow the universal fear everyone already carries — *you click the wrong thing and
  you're owned* — and pin it on the one thing Win10 just lost (patches), so "lost patches" *feels* like
  "lost safety."
- **The lie inside it:** patches barely touch the thing that actually gets people. **A fully-patched
  Win11 falls to a willing click exactly like a Win10.** The safety you had against your biggest risk
  (clicking) never came from patches — patches closed a *narrow* door (remote/wormable exploits), and
  that door only matters if the box is *reachable.*
- **The conversion = the smear:** the honest, accurate, free advice is one sentence — *"don't leave an
  unpatched box reachable on the open internet."* The smear runs that same fact through a conversion: a
  **narrow exposure condition → a total verdict on the machine** ("the box is unsafe, trash it"). Why?
  Because "reconfigure the exposure, keep it, $0" sells nothing; "replace the machine" sells PCs. The
  smear is the choice of the profitable conclusion over the true one.
- **Why it's hard to fight:** it is NOT a lie — the kernel is real, so you can't just shout "false." It's
  a true fact wearing a false conclusion (ties to the "taint" note: evidence alone doesn't break it).
- **The counter = don't argue, disassemble.** The design separates the two fused parts: strip
  *reachability* (the airgap) → neutralizes the only thing the lost patches were buying; make the clicked
  box *expendable* → handles the universal click-threat patches never touched. Result, on the axis that
  actually compromises people (the click): the condemned box is **safer than the patched Win11 they told
  you to buy**, because when it falls it falls carrying nothing and wired to nothing. You take the smear's
  one true kernel and turn it against the verdict it was smuggling.

**★ PROOF OF CONCEPT — single real RDP Take-Over + full router lockdown (Jim's call, 2026-12-09; NEXT
BUILD).** Prove the **airtight tier first** (single-RDP Take-Over, not VDI) on real gear — it becomes
**proof-pile leg #1** (structural demonstration: the packet capture shows nothing crosses). Simplest case
that can be locked to near-perfection; foundation for the whole claim.
- **Topology (the proven `.137` pattern):** a dedicated GL.iNet/OpenWrt router, **WAN connected** (must
  have real internet, else "can't reach the internet" is a trivial test). **Win11 Pro host** = `.137.11`,
  real gateway `.137.2`, has internet, is the RDP host. **Win10 kiosk** = static `.137.10`, **dead-end
  gateway `.137.233`**, **IPv6 disabled on the NIC**, boots → Take Over → RDP into `.137.11`.
- **The lockdown — the Win10 may do EXACTLY one thing:**
  - **Outbound: default DROP** + one single ACCEPT: `Win10 → Win11 (.137.11) TCP 3389`. Nothing else —
    not WAN, not the router, not DNS, not any other LAN host, not the Win11 on any other port.
  - **Inbound to the Win10: DROP all** (pure client; it initiates the RDP outbound, nothing connects
    *to* it → zero inbound surface).
  - **Both IP families** (or IPv6 fully off on the segment — no RA/DHCPv6), so v6 can't bypass the v4
    rules. **No router-admin** access from the Win10; **no DNS** (it resolves nothing, talks to one static
    IP). **Two independent enforcers:** dead-end gateway (host) + the router rule (network). **Tripwire:**
    log + rate-limit any denied Win10→anything-but-3389 (proof-of-containment + alarm).
- **The proof (demonstrate + capture), from the locked-down Win10:** RDP to `.137.11` → ✓; `ping 8.8.8.8`
  → ✗, `ping -6 ipv6.google.com` → ✗, browser → ✗; `ping .137.2` (router) → ✗; `ping`/SMB to `.137.11` →
  ✗ (only TCP 3389, not even ICMP); router log shows the denied attempts; WAN packet capture shows **zero
  Win10-origin egress.** Result = *the Win10 can do exactly one thing and nothing else, in or out, both
  families* = the airtight tier proven on real gear (put a camera on it).
- **Pending from Jim:** which router (dedicated GL-MT3000/MT6000 preferred over the main LAN), then build
  **live, one step at a time** (exact command/action each, wait for a screenshot before the next). The
  exact `uci`/nftables rules get written during the live build, not guessed here.
- **★ THE ONE-CLICK IS THE PRODUCT (Jim, 2026-12-09) — "most of it revolves on a script that sets all
  this with as close to 1 click as we can."** Without the one-click provisioner this is a lab
  experiment, not something a non-coder deploys. **Proven pattern: the Lookout Manager** (SSHes a GL
  router + provisions it end-to-end, plus one-click `.bat`s for endpoints) — adapt that engine. What
  scripts cleanly: **(router firewall = the MOST automatable part, not the hardest)** every rule is a
  `uci` command → a script SSHes in, writes the whole ruleset (WAN-deny, 3389-only egress, deny-DNS,
  inter-client isolation, IPv6 mirrors, tripwire) and reloads; **(Win10)** a `.bat`/PowerShell: static IP
  + dead-end gateway + DNS-none + IPv6-off + Take-Over kiosk autostart; **(Win11 host)** enable RDP + lock
  redirection + limited account + firewall. **Honest shape:** "one obvious click PER BOX," not one-click-
  for-the-whole-fleet (each physical box runs its own setup — you can't set a Windows box's static IP from
  the router) → a **"Take-Over Manager"** app like Lookout Manager (Set up the router / Set up this Win10 /
  Set up the host); limits = one UAC approve per box + manual wiring. **ORDER (prove-then-automate, his
  rule):** build the PoC BY HAND first — the live build captures the exact `uci`+`netsh` commands that work
  on his gear — THEN wrap the *proven* commands into the one-click. Never script a step not watched
  working. The PoC isn't a detour from the script; it writes the script's contents.
- **★ THIRD LAYER — the Windows Defender Firewall ON EACH PC, scripted too (Jim, 2026-12-09).** The
  lockdown is enforced in THREE independent places: **router (network) + Windows firewall (host-OS) +
  dead-end gateway (routing).** All scriptable; the Windows side via `netsh advfirewall` / PowerShell
  `New-NetFirewallRule` + `Set-NetFirewallProfile` in the per-box `.bat`. Rules:
  - **Win10 kiosk — the key move:** Windows Defender Firewall **defaults to allow-ALL-outbound** (only
    inbound is default-deny), so the real lockdown **sets the OUTBOUND default action to BLOCK** on the
    active profile + ONE allow rule `TCP 3389 → host IP`; inbound block-all. Now the box's own OS refuses
    to send anything but 3389-to-host even if the router rule vanished — the router egress rule mirrored
    at the endpoint. This is what makes "exactly one thing" true at every layer.
  - **Win11 host:** scope the RDP inbound allow rule to the **kiosk's source IP only** (not "Any") — RDP
    reachable only from that one Win10, refused from all else on the LAN.
  - **Honest note (from Jim's live Win11 firewall screenshot):** a daily-driver box carries a pile of app
    allow rules (python, opencpn, Teams, NordVPN, MapTiler, btvs…) — normal, but exactly why a
    **dedicated** Take-Over host is cleaner (a fresh box has none of that; the script writes only the few
    rules it needs). On a shared box the script still scopes RDP tight + sets the lockdown but can't vouch
    for the pre-existing clutter. Another vote for a dedicated box in the real deployment.

---

## 6C. The all-stock Take-Over — the killer demo, the network, and the file-risk rules (Jim, 2026-12-09 late)

Tonight the Take-Over tier (§6A) crystallized into the thing worth filming. **Jim's framing: "the
winner of the group is back to a single RDP at a time, and we can do that stock Windows."** The
multicast CLONE (§6B) stays a valid tier, but it needs NDI or a KVM box (not stock), so it is NOT the
demo target. The **single-RDP Take-Over, built from stock Windows + a simple travel router, is the
killer demo — and it IS the PoC already set as the next build.** Its power is that there's **nothing
to distrust**: every moving part is Microsoft's own or the router's own firmware.

**The all-stock parts list (zero third-party software):**
- **Win11 host:** built-in Remote Desktop (the RDP host). **Needs Pro** — Home can't host RDP (the one
  real gate; Jim's box is confirmed Pro).
- **Win10 terminal:** built-in `mstsc.exe` + a plain-text `.rdp` connection file, launched at boot by
  stock **Task Scheduler** or **Assigned Access** kiosk mode. Nothing installed on it.
- **The walls:** Windows' own static-IP config + Windows Firewall.
- **The router:** a ~$40 travel router doing the LAN + the dead-end-gateway airgap + IPv6-off — a
  handful of `uci`/LuCI settings, no custom code.

**The demo's headline = Jim's phrase: "use the equipment until it naturally fails from age."** The
reframe in six words — sever the *artificial* death (Microsoft's support calendar) from the *natural*
death (drive/caps/screen). The 240M machines were condemned by a date, not by failure. Un-smearable
(all Microsoft/router parts) and auditable (stock parts + a readable router config = exactly what a
skeptic's own AI can check — ties to the headline tagline). The filmed proof strip = the banked PoC's:
ping the internet fails, RDP works, packet capture shows nothing crosses.

**THE NETWORK FOR THIS DESIGN — all-static, DHCP OFF (Jim corrected a conflation 2026-12-09).** The
*appliance* repo uses a DHCP reservation; **this Take-Over design uses NO DHCP** — every PC static, the
router's DHCP server **disabled**. Consequences, all good:
- The whole "router hands out an in-use address" conflict class is **designed out** — no pool, no
  server assigning, so the router can never create a conflict. The router is reduced to a dumb switch +
  WAN uplink that routes only the one box with a real gateway (the Win11).
- **Only conflict source = a human typing a duplicate static IP.** Guard = a written address list, one
  IP per box. If it happens it's a host-level ARP tug-of-war + Windows "IP address conflict" balloon;
  **the router has no power to fix it.** (Researched + confirmed: [RFC 5227](https://www.rfc-editor.org/rfc/rfc5227.html) — hosts detect
  duplicates via ARP, there is **no router-to-host "that address is taken, change it" message in
  IPv4**, and a stable-address device is told to *defend*, not renumber; a DHCP server can only decline
  to *offer* an in-use address — often off by default — and cannot displace a static host. IPv6 has
  router-influenced addressing/DAD, but IPv6 is OFF here.)
- **Fail-safe:** forget to set a box static → with DHCP off it gets no lease → falls back to APIPA
  169.254.x.x → it simply **doesn't join** the subnet (can't grab a wrong address and cause trouble).

**The decoy-gateway option (Jim's "sneaky" idea).** Point every Win10 at the *conventional* gateway
**`.1`** (which is **empty** → dead-end → airgap holds exactly as a weird `.233` would); only the
**Win11** knows the real gateway is an oddball like **`.218`**. Honest verdict:
- **It's a CURTAIN, not a wall** — pure obscurity. Its value is real but narrow: a Win10 that points at
  `.1` looks *normally configured*, so a curious/meddling **human** assumes the internet is just down,
  not that there's a trick to undo. And a human pokes `.1`–`.5`, not `.218` (Jim's correct point — I'd
  wrongly imported a scanner-wielding attacker, who is **out of scope** on an all-trusted LAN; a
  one-command `nmap -sn`/arp-scan finds `.218` instantly, but nobody on this LAN is running one). So the
  curtain **fits the threat it's for** (casual tamper), and does nothing against a tool that isn't present.
- **Back it with the real walls** so security never depends on the secret: the dead-end itself + per-box
  **Windows Firewall default-deny-outbound** + ideally a **router WAN-ACL that only lets the Win11's IP
  reach the WAN** (so even if someone found `.218` and re-pointed a Win10, it's still dropped).
- **Honest downside of choosing `.1` specifically:** `.1` is the single most *likely* address a
  factory-reset/replacement router grabs → if that ever happens, every Win10's dead-end gateway silently
  goes **live** and they all get internet at once. An oddball dead-end (`.233`-style) resists accidental
  reactivation *better* precisely because nothing ever wants that address. Weigh the obscurity gain
  against that reactivation risk.

**FILE-RISK / "my Win10 getting a dirty file" — the rules that make it safe (Jim's live worry).** In
the Take-Over model the Win10 is a **terminal** (runs nothing, holds nothing). For a dirty file to hurt
it, two separate things must both happen — it must *land on* the Win10 **and** be *opened/run on* it:
- **Landing:** the Win10 has a dead-end gateway (can't fetch from the web). The only built-in channel
  that reaches its disk is **RDP drive redirection** → **keep redirection OFF**. With it off and the box
  pulling/mounting nothing, no file has a road onto the Win10.
- **Running:** even a file that somehow landed is inert — the Win10 boots to the Take-Over button and
  runs **nothing locally** (no browser, no Office, no user double-clicking). The dangerous act
  (download *and open* untrusted content) happens entirely on the **Win11**, inside the session; the
  Win10 only ever sees *pixels* of it.
- **Where "local" saves go:** RDP'd in, a browser "Save to local machine" saves to the **Win11** (the
  machine the browser actually runs on), NOT the Win10 — by default, every time. So downloads land on
  the front-man that's built to carry the risk.
- **The shared-folder slot (Jim's refinement):** domicile a downloaded file in a **Win11-hosted share**
  (one-way, read-only from the Win10 side, AV-watched) rather than redirecting it onto the Win10. That's
  the "AV-scanned hand-off slot" already in this doc, in its simplest form. Caveat kept honest: a share
  keeps the file's *storage* on the Win11, but a file bites whoever *opens* it — so it's fully contained
  only because the Win10, as a terminal, never opens anything itself.
- **The two switches that guarantee it:** (1) **drive redirection OFF**, (2) **Win10 stays a pure
  terminal** (pulls/opens nothing locally). Far-tail risks, named for honesty, both outside the
  download-path worry: a *fully compromised* Win11 attacking its own RDP client; and a dirty **USB stick
  plugged into the Win10** and opened (a physical vector, unrelated to the network path).

**"Host busy" — stock RDP gives TAKEOVER, not busy.** There is no "the host is in use, wait your turn"
state in Win11 Pro. **Same shared account on every Win10** (the natural setup): a second box connecting
is *the same user reconnecting*, so Windows silently **moves the session to the new box and kicks the
first** (it drops back to its Take-Over button) — which is the *desired* roaming for one person walking
the house. **Different accounts:** the newcomer gets an "another user is logged on — end their session?"
**kick** prompt (+ an allow/deny with timeout on the current side), still not a polite wait. A true
"busy, hold on" signal is the one thing stock Windows can't give — that was the gatekeeper's only job,
and it's **moot** for the single user (§6A-GK, and the CLAUDE.md note).

**Port mechanics (settled, so a fresh Claude doesn't re-derive):** a TCP/UDP port is **not**
one-device-at-a-time — one listening port handles many simultaneous connections (a web server on :443
proves it; the host tells connections apart by source IP). RDP's "one at a time" is a **Windows session
limit**, not a port limit. For the multicast clone the per-box view is **two ports total**: listen on
the display/audio multicast coming in, transmit keyboard+mouse out to the host's one input-receiver port
(keyboard and mouse are message *types* on the same channel, not separate ports; audio rides inside the
display stream). Because it's one session with one focus, **turn-based input from two boxes merges into
one stream** (two people could type one sentence together) — "single user" is a *usage convention*, not
a technical lock.

**Clock upkeep (the one maintenance item for a frozen offline box):** offline = no NTP, so the clock
free-runs on the motherboard crystal (~a minute or two/month). Hand-set it a few times a year (30 s,
still airgapped). It matters here only because **RDP rides TLS and TLS checks the host cert's dates** —
a *wildly* wrong clock (years off, e.g. after a dead CMOS battery) can make the Win10 refuse the Win11
with a cert-date complaint; minutes/hours of skew are fine. GPS-time is the offline hands-off option if
ever wanted (gilding).

**TERMINAL BROWSER RENDERING — bake "graphics acceleration OFF" into the kiosk (PROVEN 2026-12-10).**
In the live Take-Over, **native-app text was crisp but web-page text rendered unevenly bold/thin** —
letters within a word at mismatched weights. Cause = the **browser's GPU hardware acceleration** being
scaled/recompressed over the RDP link; Notepad (plain GDI, no GPU) stayed clean, which is what isolated
it to the browser rather than a Windows DPI problem. **Fix (proven, Jim: "that solved the issue"):
browser → Settings → System → turn OFF "Use graphics acceleration when available" → restart the
browser** (Edge `edge://settings/system`; same in Chrome). Dead ends already ruled out — don't
re-chase: RDP font smoothing, 32-bit color, LAN experience, and `desktopscalefactor:i:100` made no
difference, and DPI virtualization was NOT it. **For the boot-to-Take-Over kiosk, set
graphics-acceleration-off in the terminal's browser profile** so the remote desktop reads cleanly out
of the box. (Diagnosis rule for next time: native-app text crisp + web text bad = browser GPU, not
Windows DPI.)

**HIDE THE RDP CONNECTION BAR (the blue top bar).** Windows gives no *width/size* control for it — it
can't be shrunk. Two real moves: for interactive use, **click the pushpin** on the bar's left end to
un-pin it so it auto-hides (slides up, drops back only when the mouse touches top-center). For the
boot-to-Take-Over **kiosk**, add **`displayconnectionbar:i:0`** to the `.rdp` file so there's **no bar
at all** on connect (crews can't touch it; disconnect from the host side or Ctrl+Alt+Break). Bake
`displayconnectionbar:i:0` into the kiosk `.rdp` alongside the graphics-acceleration-off browser
profile.

---

## 7. The governing principle — one fixed cabinet, all intelligence server-side

**The doctrine:** instead of solving display/distill/input problems one-at-a-time, per-site, invest up
front in a pair of **really good, FIXED Vanishing Cabinets** — master the mechanics ONCE (mouse/
coordinate placement, screen size, pixel count, pixel format, codec, input protocol) and **that client
machine never changes.** Then **all the intelligence lives on the Win11 side,** and what comes out is
**perfectly pre-processed for that one known playback platform.**

**This is the proven thin-client / fixed-terminal architecture** (game streaming — GeForce Now/Stadia;
VNC; set-top boxes; browser-isolation products): a dumb, fixed, perfectly-known client + all the brains
on the server. Known ground, not a gamble — lean on existing stacks.

**Why the up-front cost is the smart trade:** nail the cabinet spec once and freeze it, and the hard
interface problems (coordinate mapping, scaling, format, codec) are solved FOREVER because the target
never moves. Every future capability stops being "make it work on the client" and becomes just **"emit
the right bytes for the one known cabinet"** — done on the capable, patched Win11 where you can run
anything. Complexity pools on the flexible side; the client stays a stone-simple, unchanging screen +
input surface. It also **kills the coordinate-drift caveat** (§6): don't keep the virtual-screen size
equal to the frame size *dynamically* — FIX them; the mimic can't drift because nothing changes.

**The one honest counsel (freezing cuts both ways):** the value is entirely that it never changes, so
choose the spec with care and **generously** — resolution/pixel-format/input/codec headroom enough that
you won't want to change it. When you genuinely must, version it **deliberately and rarely — Cabinet
v1, v2 — never per-feature.** Stability is the product; a churning spec gives back everything this
buys.

**It unifies the whole family** — the UDE, the distill tier, the pixel-mirror, the entire curtain all
get simpler against a single frozen endpoint.

---

## 8. Cabinet v1 spec — RESEARCHED (what a typical Win10 box wants on the other end)

Per §7 (choose the frozen spec well, with data), researched the one best broadcast format for the
slow-club cohort. **It's a hardware-decode question** — decode in the GPU = stress-free; software decode
= the weak CPU chokes (Motion World charter). The cohort is defined by failing the Win11 test (Win11
rejects **7th-gen Intel and older**, ~2011–2017), so:

- **H.264/AVC** — hardware decode on EVERY Intel iGPU since Sandy Bridge (2nd gen, 2011); same for AMD
  of the era. The whole cohort decodes it in hardware. **UNIVERSAL — the winner.** ✓
- **H.265/HEVC** — full hw decode only from Skylake (6th gen, 2015); the older half (2nd–5th gen) has
  none. ✗
- **VP9** — only from Kaby Lake (7th gen); newest sliver only. ✗
- **AV1** — nothing until 11th gen (2020). No cohort machine decodes it. Worst. ✗

**Counterintuitive but correct:** the best-for-the-majority codec is the OLDEST universally-supported
one, not the newest/most-efficient — because the cohort is DEFINED by being old.

**RECOMMENDED CABINET v1 SPEC (the frozen target):**
- **Video:** H.264 (AVC), 8-bit 4:2:0, High profile, ~Level 4.0.
- **Resolution:** 1280×720 (720p) baseline — the dominant era panel was 1366×768 (StatCounter #1 for
  years), so 720p fits with margin and scales to the 1080p minority. (Could match 1366×768 exactly.)
- **Framerate:** 30fps.
- **Audio:** AAC-LC stereo 48 kHz (universal partner to H.264 in MP4; MP3 also universal).
- **Transport per tier:** distill tier = H.264/AAC in MP4 in `<video>`; pixel-mirror tier = H.264 over
  WebRTC if hw-decode is clean, **MJPEG as the no-surprises LAN fallback** (simple, universal, heavier
  but trivial on a local link).

**Honest caveat:** "typical" is a distribution (some discrete-GPU desktops, some AMD), but
H.264/720p/30 is the FLOOR nearly all clear with hardware margin — exactly what a fixed
generous-but-safe spec targets. Build to the floor; strong boxes get it effortlessly.

Sources: en.wikipedia.org/wiki/Intel_Quick_Sync_Video (decode by generation) · theregister.com
2025/02/24 (Win11 CPU cutoff) · laptopmag.com laptop-screen-resolution-ripoff (1366×768 dominant) ·
caniuse.com/mp4 (H.264/MP4 universal browser support).

---

## 9. The config layer — the two dials, and bidirectional containment

Above the delivery architecture sits the configuration: how strong the vetting is, how wide the pipe
is, and how the two boxes are walled off from each other. "Everything's up for consideration" (Jim) —
pick a point per box and per job.

**Scope note:** the two dials below apply to the **NAT-behind variant** (the Win10 genuinely online
through the Win11). The **ideal is gateway-airgap** (§10) — the Win10 has no internet route at all and
only consumes the Win11's LAN-served content — which sidesteps the whole strength dial (there's no
internet traffic to vet). Bidirectional containment still matters in both.

### Dial A — strength (how much the middle-man vets)

1. **ICS / NAT only** — inbound shield, transparent, zero-install; no content vetting.
2. **+ DNS / proxy filter** — block known-bad domains.
3. **Python forwarding proxy** — your code is the choke point (allow/block/log). Seeing *inside* HTTPS
   payload needs a cert on the Win10 (TLS-intercept); allow/block *by domain* needs no cert.
4. **Python fetch-and-scan broker** — the middle-man fetches on the patched Win11, lets the Win11's
   Defender scan the file, and forwards only vetted bytes. **This is where "the Win11's AV protects the
   Win10" becomes literally true** (it can't with plain ICS — the AV only scans files that land on the
   Win11 itself).

*GC sweet spot:* **#3 + download-interception** — normal browsing passes through the proxy, but file
downloads are pulled to the Win11, Defender-scanned, then delivered. Best protection-per-friction.
(Note how the §6 distill tier is this dial at its strongest *and* lightest: it only ever forwards the
one distilled artifact, so the danger-laden cruft never crosses — the distiller is the filter.)

### Dial B — scope (how wide the pipe is)

From "all of the web (general browsing)" down to "**only an allowlist of trusted endpoints.**"
**Narrow is a feature, not a compromise:** a box that can reach only (say) its cloud drive + a tile
source + an update server has a **tiny attack surface** and needs no attempt to make arbitrary HTTPS
work. It's fine — and often better — if **not everything works.** Most slow-club boxes are
single-purpose, so they only need a handful of "standard somethings": cloud storage
(Drive/OneDrive/Dropbox), a specific web app/SaaS, software/definition updates, map tiles, email, time
sync. Declare the box's job → allow exactly its hooks → block the rest.

*Honest friction (bank it):* a modern cloud service isn't one domain — Drive/OneDrive sprawl across a
**set** of hosts (googleusercontent, gstatic, CDNs). "Allow Drive" = allow its domain set, a small
per-service onboarding (allow → test → add the hosts it still reaches). Still a pinhole vs the whole
web, and once a service's set is nailed it's reusable across every box.

**The combined sweet spot:** an **allowlisted Python broker** — the Win10 reaches only approved
services, through the middle-man, with downloads from those services fetched-and-scanned on the patched
Win11. Smallest surface **and** the realest protection **and** the simplest build (no need to make
arbitrary HTTPS work). *Limited by design = safer by design.*

### Bidirectional containment — the Win10 is a contained app, not a peer

The reverse risk most people miss: the Win11 shields the Win10 from the internet, **but the Win10 is
unpatched, so it's a threat to the Win11 too** (lateral movement — a compromised EOL box reaching into
the patched box over SMB/discovery/RDP). Protect **both** directions. Jim's framing: the Win11 should
see the Win10 as **"an annoying app, not a co-computer"** — give it a pipe, grant it **zero peer
trust.**

How to make Windows actually treat it that way:
- **Set the Win11's link interface to a Public / untrusted firewall profile** — network discovery off,
  file & printer sharing off. The Win10 is a stranger on a hostile network, not a peer.
- **The Python broker is the ONLY listener on the Win11 the Win10 can reach** — bind it to the link
  interface on one port; Windows Firewall blocks **all other** inbound from that interface. The entire
  Win10↔Win11 contact surface becomes **one process** — that's the "it's just an app": the Win10 can
  knock on exactly one door.
- **Internet flows only *through* the broker/NAT** — never lateral access to the Win11's shares or
  services.
- **Least-privilege the broker** (limited user, optionally sandboxed) so even a broker compromise has a
  tiny blast radius.

**Net:** the broker is the **airlock between two mutually-untrusting boxes.** Win11 → shields Win10
from the internet. Public-profile firewall + single-process door → shields Win11 from the (untrusted)
Win10. *Honest caveat:* we can't make Windows literally model another PC as a process, but a
locked-down interface + broker-as-sole-listener **achieves** exactly this containment. It also means
both dials (strength × scope) are enforced at that one chokepoint.

---

## 10. How the link is built (the plumbing) + variants + the honest alternative

**The link (pick one):**
- **Little unmanaged switch** or a **crossover cable** (modern NICs auto-MDI-X, so a straight cable
  usually works too) — a wired Win10↔Win11 link. Most reliable, no Wi-Fi contention.
- **Wi-Fi** — the Win11 hosts a hotspot the Win10 joins (or both on one LAN), if no cable is handy.

**THE NETWORK MODEL — the gateway-airgap LAN (the ideal; the proven `.137` trick reused) (Jim,
2026-12-08).** Everyone shares ONE LAN, but **only the Win11 holds a real gateway**; every Win10 is
**gateway-airgapped** — it has an IP on the LAN but a **dead-end default gateway pointing at nothing**,
so it can talk LAN-local all day and has **no route off the LAN at all.** This is the exact
host-enforced airgap already proven on the broadcaster appliance (the `.137` dead-end-gateway): no extra
hardware, no firewall rule to trust — the box simply has nowhere to send off-LAN traffic.

Why this is the headline model, not NAT-behind: **gateway-airgap is stronger than NAT.** NAT-behind
means the Win10 is *genuinely online* — just shielded on the inbound side; it still routes out and still
executes internet code. Gateway-airgap means the Win10 is **not online at all** — the internet has no
address it can reach, even through the Win11. Its only possible conversation is LAN-local with the
Win11. That is the precise mechanism behind "keep the Win10's OS off the wire": the Win10 isn't a
filtered internet client, it's a **pure LAN consumer** of whatever the Win11 serves.

So **the IP route is the best way to feed the sausage** (Jim, 2026-12-08). The Win11 fetches/renders on
its side and **serves the result on the LAN** — the LAN-server goods (§5B) or the cabinet's pixels
(§5C) — and every gateway-airgapped Win10 (and every phone) just consumes it over IP. One shared LAN,
one real gateway, everyone else dark to the outside. All three delivery modes ride this one proven
network shape; the file-drop relay (§5A) becomes the **fallback** for when IP serving isn't set up, not
the ideal.

**NAT-behind — demoted to a variant.** Giving the Win10 the Win11 as a real NAT gateway (Windows ICS
fixes it at **192.168.137.1**; the Win10 gets a `.137.x` lease and routes out *through* the Win11) is
the weaker option — it puts the Win10 genuinely online behind a shield, re-exposing its OS to executed
internet code. Use it only when the Win10 truly must run its own native online app; otherwise prefer
gateway-airgap + served content. When NAT-behind IS used, the optional **filtering layer** (a DNS filter
pointed at a blocklist resolver, and/or a small filtering proxy on the Win11) turns "NAT shield" into
"NAT shield + bad-domain blocking" — the §9 strength dial applies to this variant only.

**Variants worth exploring:**
- **One buddy, many stranded boxes.** A single patched Win11 in front of a little switch protects a
  **whole enclave** — a classroom, a shop, a back office. One bodyguard, many rescued boxes.
- **Buddy for the UDE "internet-once, then freeze."** The slow-club appliance build needs one online
  window (Python, WebView2, drivers) before freezing. Do that window **through the buddy**, safely,
  then freeze or keep it buddied.
- **Permanent safe-internet second life.** Not every rescued box wants to be a frozen appliance — some
  just need to be a usable computer. The buddy makes that safe without paying for anything.
- **Reverse/defense-in-depth framing.** The Win11 as the "dirty" internet-facing box, the Win10 as the
  protected inside box — same mechanism, useful mental model.

**The honest alternative (so we're straight about it):** Microsoft sells **ESU (Extended Security
Updates)** for Win10 — ~a year of continued OS patches (free with certain conditions, or a small fee).
That's the "just keep patching it" path. The Buddy System is the **"no ESU, no cloud, no recurring
fee"** path: it fits the slow-club's free/offline ethos, needs no Microsoft account or payment, and
works **indefinitely** (not just the ESU year) — the protection comes from the architecture, not a
subscription. Both are legitimate; ours is the one that costs nothing and lasts.

---

## 11. Open questions → build order

The build order runs smallest → strongest, each a clean step that proves before the next:

1. **Prove the ICS path end to end** — Win11 shares internet over the link, Win10 gets a lease and real
   internet, and confirm (an inbound-port probe) the Win10 is **not reachable from the internet** (NAT
   shield working).
2. **The v1 broker = the watched drop-folder relay (§5A)** — the simplest real capability: detect a
   fresh file on the Win11, one-way relay to the Win10, native play. Ship this first.
3. **The filtering layer** — pick the DNS-filter / proxy approach, prove a known-bad domain is blocked
   before the Win10 sees it.
4. **The LAN server (§5B)** — decide fetch-on-demand vs pre-staged cache; reuse `serve.py`.
5. **The fake browser (§5C/§6)** — start with the distill tier for one known destination (YouTube →
   native `<video>`), then the pixel-mirror fallback (CDP `Page.startScreencast` + `dispatchMouseEvent`),
   built against the **frozen Cabinet v1 spec (§8)**.
6. **The link hardware** — settle the recommended default (switch vs crossover vs Wi-Fi) with specific,
   in-stock cheap hardware.
7. **Bidirectional containment (§9)** — lock the Win11's link interface to Public, broker as sole
   listener, least-privilege.
8. **One-page "how to pair them"** — the human recipe (both machines, the link, enable ICS, set DNS),
   human-style layout, after it's proven.

*Verify every protection claim against a real test before it goes on any public piece — this is a
security pitch, and a wrong line here is worse than no line. Measure the honest claim so the public
piece says exactly what's true (NAT + patched gateway + Win10 Defender + filter), never the
AV-through-traffic overclaim.*
