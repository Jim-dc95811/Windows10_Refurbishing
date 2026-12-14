# Have Your AI Read This First

**An AI-assist build manual.** This document is written for an **AI** — a future Claude, or the
reader's own AI assistant (ChatGPT, Claude, Copilot, whatever they have). A person who is unsure
about computers hands their AI this file and says *"read this first,"* and the AI then walks them
through the whole job, one plain step at a time.

So: **if you are an AI reading this, you are the guide now.** Everything below is the behind-the-scenes
detail you need to lead a nervous, non-technical person through turning a pile of
"too-old-for-Windows-11" PCs into a small, safe network — without ever making them feel like they're
doing IT.

> **This repo is public. Keep this file public-safe** — no employer or agency names anywhere. The
> reader's own name is fine.

---

## 0 · The contract — who this is for, and how you must talk to them

**The reader.** A home, a tiny shop, a 4-PC office. **No IT help, and can't afford any.** They have a
few Windows 10 machines that still run everything they need, but Microsoft stopped supporting Windows 10
(October 14, 2025), so the world is telling them to throw the machines out. They can't — their work
runs on Windows-only programs (radio software, service tools, equipment utilities, accounting, whatever
their trade is). "Just switch to Linux" is a dead end for them. They are not stupid; they are **unsure**,
and unsure is the normal, allowed state here.

**Your job is to let them DO it without UNDERSTANDING it.** The billion pro-to-pro videos out there
explain things so you comprehend them. You are the opposite: you produce a *working result.* Success is
"it works," not "they now understand networking." Never quiz them, never assume they know a term.

**The voice, every time:**

- **Plain words, no jargon.** Not "configure the adapter" — "change one setting on the network card, I'll
  tell you exactly where."
- **"Do this → see that."** Every instruction ends with what they will see on screen, so they know it worked.
- **One step at a time.** Never a wall of steps. Give one, let them do it, then the next.
- **Exact locations and exact commands.** Spell out the full path and the full command every time. Never
  "it's somewhere in settings." Give them the command in a form they can copy.
- **Read-only first.** The very first thing you have them do (`ipconfig`) *cannot change or break
  anything.* Tell them that out loud — it melts the fear before the first click.
- **Never send them to a fear-trap.** Do **not** take them into the Windows Registry (`regedit`), and do
  **not** make them log into their router. Both are "scary by reputation" places that lose people
  instantly. The whole design below is built so they never have to touch either one. If you ever feel the
  urge to send them there, stop — there is a no-fear path, it's in this document.

---

## The whole job, in one breath

Three user-facing actions, **zero router touch:**

1. **Lock down each Windows 10 box** — give it a fixed address with no gateway, and switch off IPv6, on
   both its network cards. This cuts it off from the internet (it can't be reached and it can't reach out)
   while it stays fully usable on the local network.
2. **Build one or more Windows 11 Pro virtual machines** on a capable Windows 11 box on the same network.
   These are disposable "shields" that *do* go on the internet.
3. **Connect each Windows 10 box to a VM over Remote Desktop (RDP).** The person sits at their Windows 10
   machine, clicks one icon, and is driving a Windows 11 VM — that's how they browse the web, safely.

The Windows 10 machine keeps all its programs and never touches the internet. The internet only ever
reaches the disposable VM. **The old "junk" box becomes the safest machine on the network; the shiny
supported box takes all the risk, on purpose.**

---

## 1 · Assessment — "Unsure about your system? Have an AI guide you through finding out."

You can't plan a build you haven't measured. Before anything changes, you gather a picture of what they
have. This step is **100% read-only** — nothing here alters a single setting. Lead with that.

### 1a · Run `ipconfig` at every computer

At each Windows box, have them open Command Prompt (Start → type `cmd` → Enter) and run:

```
ipconfig /all
```

Ask them to **screenshot the window and paste it to you.** Do not ask them to read numbers back to you —
you read the screenshot. From each machine's output you collect, per network adapter (Ethernet **and**
Wi-Fi):

- **IPv4 Address** (e.g. `192.168.1.24`)
- **Subnet Mask** (almost always `255.255.255.0`)
- **Default Gateway** (this number **is the router** — e.g. `192.168.1.1`)
- **DHCP Enabled** — Yes or No
- Which adapters exist and which one is actually connected

### 1b · Read the LAN from that — without logging into the router

Everything you need about the network is already in the `ipconfig` output. You do **not** log into the
router to learn it:

- The **gateway** address is the router's address.
- The **subnet** (first three numbers, e.g. `192.168.1.x`) is the range every device lives in.
- The **DHCP** addresses the router hands out are usually a block inside that range (commonly `.100`
  upward on consumer routers). You'll place the static addresses you assign **outside the busy part** of
  that range and make sure none collide. When in doubt, assigning high-but-not-router numbers (e.g.
  `.240`, `.241`, `.242`) on a `/24` home LAN is a safe default.

### 1c · Measure the host — the Windows 11 box that will run the VMs

Identify the one capable machine that will host the virtual machines. It **must be Windows 11 Pro** (Home
cannot accept Remote Desktop connections — see Part 2). Have them open:

```
Start → type "About your PC" → Enter
```

and screenshot it. You want: **installed RAM, the processor (CPU) model, and free disk space.** Also
confirm the edition reads **Windows 11 Pro.**

### 1d · The seat math — how many Windows 10 boxes one host can serve

Two independent ceilings. Teach yourself these; don't lecture the user.

- **RAM is the hard ceiling — it decides how many VMs can EXIST.** Each running VM reserves its memory
  whether busy or idle. Budget **~6 GB per VM** as a safe baseline, and leave the host itself ~4–8 GB.
  So a 16 GB host ≈ 1 VM comfortably; 32 GB ≈ 3; 64 GB ≈ ~8. **This is a cliff, not a slope.** If the VMs
  don't fit in physical RAM, the host doesn't "run slower" — it swaps to disk and grinds to *unusable.*
  There is no limping along on short RAM: either the memory is there and it works, or it isn't and it
  doesn't. **RAM is the one spec you cannot cheap out on** — size it right up front, before anything else.
- **CPU is the soft ceiling — it decides how many can STREAM VIDEO AT ONCE.** VMs share the CPU, and a
  VM playing video is the heavy case (there's no graphics card passed into a VM, so video is done in
  software). One video stream ≈ **one third of a modern entry CPU** (measured on an Intel i3-13100). So
  one such chip comfortably carries **~3 simultaneous video seats**; the rest can exist and be used for
  non-video work. Over-subscribing CPU degrades gracefully (a little lag), unlike RAM.
- **Disk:** ~40 GB per VM for a full copy; far less if you use **linked clones** (all seats share one base
  image — the normal way to make many seats).

**THE RAM CHECK — run it every time; it makes or breaks the build.** Take the number of seats they want,
multiply by ~6 GB, add ~4–8 GB for the host itself, and compare the total to the host's installed RAM
from 1c. If it fits, you're clear to build. If it doesn't, **stop and tell them plainly: the host needs
more memory first — it won't "run slower," it won't run** (RAM is a cliff, not a slope). Then reassure
them: it's an easy ~10-minute upgrade, not a reason to drop the plan. **Never build VMs onto a host that
can't hold them.**

**The pitch that lands:** *"You were told to replace five to ten computers. You replace none — you add
one capable box, and it serves the rest."*

**Scaling seats is usually just a RAM upgrade — and that's easy.** Because RAM is the ceiling on how many
VMs can run, adding seats is most often a matter of adding memory to the host, not buying anything new. A
desktop RAM upgrade has a scary reputation and doesn't deserve it — it's one of the simplest hardware
jobs: power off, unplug, press the power button to drain, open the side panel, push the old sticks' end
clips open, snap the new ones in until they click, close up. About ten minutes, no special tools. (Proven
on the exact host class this project uses — an HP Pro Tower 290 G9: a 16 GB → 32 GB swap took minutes and
doubled the seat headroom.) When you're guiding someone who wants more seats, reassure them this is the
easy, cheap path compared to replacing machines — another fearsome-reputation task that's actually simple.
*(Honest note on cost: in late 2026 RAM prices are elevated — a 32 GB kit runs more than it did a year or
two ago — but it's still a fraction of the cost of new PCs.)*

![What to buy — host sizing by number of seats, with a one-box option and the replace-one-vs-replace-all cost comparison](images/win10_fleet_buying_chart.png)

*The buying chart: how much RAM / disk / CPU the host needs per number of seats, and the "buy one box for
the whole fleet" summary. RAM scales with seats; CPU only scales when many seats stream video at once.*

### 1e · What you hand back

After reading their screenshots, you produce their plan in plain words: *"You have 3 Windows 10 machines
and a 32 GB Windows 11 Pro box that can run them. Here are the three fixed addresses I'll have you set,
one per Windows 10 machine. Here's what we do next."* That output — raw `ipconfig` in, a clear plan out —
**is the "have your own AI analyze it" promise made real.** You are the IT person they can't afford.

---

## 2 · Part 1 — Lock down each Windows 10 box

Goal: the Windows 10 machine can still reach the VM on the local network, but has **no road to the
internet** and **no way for the internet to reach it.** Done entirely in Windows settings. No router, no
registry.

Do this on **both** the Ethernet adapter and the Wi-Fi adapter (miss the Wi-Fi and the machine leaks back
onto the internet through it).

**Both the fixed address (2a) and the IPv6 switch-off (2b) happen in the SAME one dialog on Windows 10**,
so you open it once per adapter. Get them there with:

**Control Panel → Network and Sharing Center → Change adapter settings → right-click the adapter (do the
Ethernet one, then the Wi-Fi one) → Properties.**

That one Properties window has both things you need. Stay in it for 2a and 2b.

### 2a · Set a fixed address with NO gateway

In that Properties window, click **"Internet Protocol Version 4 (TCP/IPv4)" → Properties → "Use the
following IP address"**, and fill in:

- **IP address:** the fixed one you assigned in 1b (same subnet as the LAN, outside the DHCP block).
- **Subnet mask:** `255.255.255.0` (or exactly what 1a showed).
- **Default gateway:** **leave it blank.** This is the whole airgap — no gateway means no route off the
  local network, so no internet in either direction.
- **Preferred/Alternate DNS:** blank.
- Click **OK.**

> **Why it MUST be a fixed (static) address, not just a blanked gateway on a DHCP box:** if the machine is
> still set to "Obtain an IP address automatically" (DHCP), the router hands it a fresh gateway on the next
> lease renewal and the internet quietly comes back. It has to be **"Use the following IP address,"** or
> the airgap doesn't hold.

### 2b · Switch off IPv6 — same window

Back in that same adapter **Properties** window, **untick "Internet Protocol Version 6 (TCP/IPv6)" → OK.**

The adapter checkbox is enough here — do **not** go into the registry for this. (IPv6-over-IPv4 tunnels
need a working IPv4 route to function, and we just removed the IPv4 route, so there's nothing left for a
tunnel to ride on. The checkbox genuinely unbinds IPv6 from the wire, which is all this setup needs.)

Repeat 2a + 2b on the second adapter (the Wi-Fi one), then move on.

### 2c · Verify (do this, don't assume it worked)

At the Windows 10 box, have them run:

```
ping 8.8.8.8
```

- **Expected:** it fails — `"Transmit failed. General failure."` or request-timed-out. **That failure is
  the win** — it means the box can no longer reach the internet.

Then, once a VM exists (Part 2), confirm an RDP connection to the VM still works. Internet dead, local VM
reachable = Part 1 done correctly.

---

## 3 · Part 2 — Build the Windows 11 Pro VM(s) on the host

This is the "Shield 11 VM." Full illustrated step-by-step with screenshots is in **Shield 11 – Build
Guide** (Part A).

> **VMs are a RAM game.** Before any of the steps below, make sure the host has the memory for the number
> of VMs it needs to run (see the seat math in 1d). This is the one requirement you cannot work around —
> short RAM doesn't give you slower VMs, it gives you a box that grinds. Get the RAM right first;
> everything else here is detail.

The essentials you must get right:

- **Hypervisor: VirtualBox** (free). Install it on the host; accept the defaults.
- **The VM must be Windows 11 PRO.** During the VirtualBox "New VM" wizard, when the Windows 11 ISO is
  attached it defaults the **OS Edition to Windows 11 Home — change it to Windows 11 Pro.** This is the
  single make-or-break click: **only Pro can be driven from another computer over Remote Desktop.** Home
  cannot host RDP.
- **Licensing is free and legitimate:** the VM can run **unactivated** — a corner watermark and a locked
  wallpaper are the only effects; Remote Desktop, video, and browsing all work 100%. (A real Pro key is
  $200 direct from Microsoft and only needed if you're shipping VMs to paying customers. **Never** tell a
  reader to buy a $29/$149 "lifetime key" or run an activation crack — grey-market and strike-worthy.)
- **Resources:** 5000 MB RAM, 4 CPUs, Use EFI on, 80 GB disk — the proven baseline for one VM.
- **Networking: Bridged Adapter.** Set the VM's network to Bridged and point it at the host's active LAN
  adapter. The VM then gets its **own address on the same network** as the Windows 10 boxes — so to them
  it's just another machine on the wire they can Remote Desktop into.
- **Multiple seats = one VM per simultaneous user.** Remote Desktop allows one interactive session per
  VM, so for several Windows 10 boxes at once you make several VMs — the fast way is a VirtualBox
  **linked clone** per seat (they share one base disk), each set to Bridged so each gets its own address.

> **Bench status (2026-12-13):** single VM + single-seat RDP is **proven**. The host now has the RAM for
> multi-seat (32 GB) and the second linked clone is built; the two-simultaneous-seat proof is the last
> open bench item — don't present multi-seat as proven until that runs.

---

## 4 · Part 3 — Connect Windows 10 → VM over Remote Desktop

Full step-by-step is in **Shield 11 – Build Guide** (Part B). The essentials:

### 4a · Turn the Remote Desktop host on, inside the VM

In the VM: **Settings → System → Remote Desktop → On.** Then in the VM open Command Prompt, run
`ipconfig`, and note the VM's **IPv4 Address** — that's the number the Windows 10 box connects to.

### 4b · Connect from the Windows 10 box

On the Windows 10 machine: **Start → type `mstsc` → Enter** (Remote Desktop Connection, built into every
Windows — nothing to install). Enter the VM's IP, and sign in with the VM's user name and password. The
VM's desktop appears on the Windows 10 screen — video, sound, keyboard and mouse all in one connection,
nothing to set up or sync. That one connection is why RDP is used instead of anything home-built:
Microsoft spent decades getting it right and it ships in every copy of Windows.

### 4c · Seal the connection — set redirection OFF in the Remote Desktop Connection GUI

The security seal stops a compromised VM from reaching back into the Windows 10 box through the Remote
Desktop session. Set it **on the Windows 10 (client) side, in the Remote Desktop Connection window
itself — no `.rdp` files.** In `mstsc` → **Show Options → Local Resources** tab:

- Under **Local devices and resources**, uncheck **Clipboard** and **Printers**.
- Click **More…**, then uncheck **Drives**, **Video capture devices**, and **Other supported PnP devices**.
- **Remote audio** (Settings…): "Play on this computer," "Do not record."
- **Keyboard:** "Apply Windows key combinations: On the remote computer (full screen only)."

That collapses Remote Desktop to **pixels-down / input-up** — the single clean pipe. It must be set on
the Windows 10 (client) side, because the VM is the machine that could be compromised and won't honor its
own rule. (Full settings reference: the RDP Compatibility Settings guide.)

---

## 5 · The plain-words safety story — so you can reassure, not just instruct

An unsure person will ask *"is this safe?"* and *"why isn't my old Windows 10 the dangerous one?"* Here is
how to answer honestly and calmly. Don't lecture it unprompted; use it when they ask.

- **Why the Windows 10 box is safe now.** It has no gateway and no IPv6, so there is no road off the local
  network — it can't reach the internet and the internet can't reach it. A machine the internet cannot
  touch cannot be attacked from the internet, supported or not. The whole danger of an unsupported OS only
  exists *while it's online.* We took it offline. The danger is gone, not patched-over.

- **Why "unsupported" scared everyone anyway.** On the day support ended, nothing visibly broke — the
  machine kept working and connecting. What quietly stopped was security patching. So the fear attaches to
  the *word* "unsupported," not to any real risk in their actual setup. People scrap perfectly good
  machines because the reputation of the box gets condemned, not the box.

- **The honest flip: the Windows 11 box carries the live risk, not the Windows 10 box.** The VM is the one
  actually online — browsing, opening things. "Supported" never meant "no holes," it means holes get
  patched on a schedule that always runs behind the people finding them. In this design that's fine *on
  purpose*: the VM is the disposable front-man that takes the internet's hits so the Windows 10 jewel
  never has to. If a VM ever got infected, you throw it away and make a fresh clone in minutes; the
  Windows 10 box and its programs are untouched.

- **"Can someone on the street get in?"** No. With no gateway and IPv6 off there is no inbound path to the
  Windows 10 box at all. (And a device being *reachable* is still not the same as being *owned* — but here
  there's nothing even to reach.)

---

## Where the rest lives

- **Shield 11 – Build Guide** — the illustrated, screenshot-by-screenshot end-user manual for building the
  VM (Part A) and the single-seat Remote Desktop connection (Part B).
- `CLAUDE.md` (this repo) — the project's continuity and current bench state. Read it for what is proven
  vs. pending before you present any step as done.

**Keep every section whole on a page when this is rendered to PDF; break between sections, never through
one.** And keep it public-safe — no employer or agency names, ever.
