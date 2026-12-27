# Repurpose an Old Win10 PC — With Your AI

**Track 1 of the Windows 10 Slow Club — wipe the drive and give the machine a purpose-built life.**
This guide is written for an **AI** — a Claude, or any capable assistant — helping someone wipe an old
Windows 10 box back to a clean, factory-fresh Windows so it's ready to become a single-purpose appliance.
If you're that AI: read it once, then walk your person through it, **one step at a time**, in an
**Administrator** terminal. They run the clicks and read you what the screen says; you decide the next
move. Neither of you needs to be a Windows expert.

If you're a **person** reading this: hand this file to your AI assistant and say *"help me wipe this old
laptop clean."* That's the intended way — AI help from the very first command.

> **Where this fits.** This is the **first step of Track 1 (Repurpose).** Track 1 is the clean-slate path:
> you *are* wiping this machine — everything on it goes — to turn it into a frozen, offline, single-job
> box (a map appliance, an info kiosk, a display, whatever one job you have in mind). This guide gets you
> to a clean, factory-fresh Windows. When you reach that clean desktop, you're done here — go load your
> one purpose's software, set it to autostart, and freeze it offline. (Already on a working Windows you
> just want to dedicate as-is? You don't need this guide at all — you can simply use the time-freezing approach without cleaning the drive. Track 2 is Shield 11, for preserving ongoing work while web browsing takes place in a VM.)

> **This is public-safe.** No employer or agency names anywhere; the reader's own name is fine.

---

## The symptom

You go to wipe the box clean — **Settings → Recovery → Reset this PC** — and it fails with:

- *"There was a problem resetting your PC. No changes were made."*
- and/or, if you pick **Cloud download**: *"Couldn't download. / Unable to download — reset locally instead."*

This is one of the most common Windows failures on aging hardware. It is **usually fixable without new
hardware** — and this guide is the ladder out.

## Why it aborts (understand this first)

**Reset this PC does not install Windows from scratch like a disc.** It **rebuilds your Windows from the
parts already on the disk** — the *component store* (`C:\Windows\WinSxS`), Windows' own parts bin. (Cloud
download is the same, except it fetches a fresh parts bin from Microsoft first.) Before and during the
rebuild it **verifies those parts are intact**; if a part it needs is corrupt, it **refuses to assemble a
broken OS and rolls the whole thing back** — that's the "no changes were made" safe-fail. So a reset
failure almost always means **the source material (or the machinery that applies it) is corrupt — not
that the PC is dead.**

## Reading the clues — tell your person to look

| What you see | What it means |
|---|---|
| **Local reset** fails ("no changes made") | Corrupt component store / system files, **or** a broken recovery environment (WinRE). |
| **Cloud download** *also* fails | The image isn't the problem (cloud supplied a fresh one). It's the **assembly machinery** or the store it stages into — or the disk. |
| Resets fail at **different percentages**, or the PC crashes/freezes on its own | Suspect a **failing drive**. Stop and check the disk before wiping. |
| The box **boots and runs fine**, just won't reset | Drive is probably healthy; it's the **reset machinery**. The good case. |

## The ladder out — run in order, stop when the reset works

Every command goes in an **Administrator** terminal (right-click Start → *Terminal (Admin)* or
*PowerShell (Admin)*). Walk them one at a time and read the result before the next.

**1 · Check the recovery environment (WinRE).** Have them run:

```
reagentc /info
```

- Status **Disabled**, or a blank/odd location → that's likely the whole problem. Turn it on with
  `reagentc /enable`, then retry the reset.
- Status **Enabled** with a real location (e.g. `...\partition5\Recovery\WindowsRE`) → WinRE is fine, not
  the culprit; move on.

**2 · Repair the parts bin (the component store).** This pulls *known-good replacement parts* from
Microsoft (needs internet):

```
DISM /Online /Cleanup-Image /RestoreHealth
```

It crawls — it often **sits a long while around 20% and again near 62–65%**. That's normal, not a hang;
let it finish (5–20 min). Tell your person up front so they don't kill it.

- *"The restore operation completed successfully"* → good, continue to step 3.
- Error `0x800f081f` ("source files could not be found") → the local repair source is also damaged. Don't
  keep fighting it — jump to the **USB clean install** below (it carries its own good source).

**3 · Repair the protected system files.** From the now-healthy store:

```
sfc /scannow
```

Then **retry the reset** — with a healthy parts bin it should now go through.

**4 · If it still won't, check the disk.** Rule out a dying drive:

```
chkdsk C: /f /r
```

(accept the scheduled check at the next restart), and read the health:

```
Get-PhysicalDisk | Select FriendlyName, MediaType, HealthStatus, OperationalStatus
```

> **Stop if the drive is failing.** `HealthStatus` anything but **Healthy**, or an operational status that
> isn't **OK** → the drive is going. Back up, replace the drive, *then* reinstall. A reinstall on a dying
> disk only delays the next failure — don't waste the effort on it.

## The guaranteed bypass — a USB clean install

When both resets fail and the repairs don't take, **stop using the built-in reset.** A bootable Windows 10
USB runs its own install environment, so it sidesteps the broken WinRE and the corrupt on-disk store
entirely — and you get a **bloat-free, factory-clean base**, better than an OEM reset. **Rufus** is the
proven tool; it even fetches the official Microsoft ISO for you.

**1 · Build the stick (on any working PC).** Get **Rufus** (portable, from rufus.ie) and an **8 GB+ USB
stick** (it gets wiped — move anything off it first). Open Rufus → **Device** = your stick. Beside **Boot
selection**, click the ▼ → **DOWNLOAD → Windows 10 → 22H2 → your language → x64 → Download** (pulls the
genuine Microsoft ISO), or **SELECT** an ISO you already have.

**2 · Match the partition scheme to the TARGET box — the one setting that matters.** On the *target*
machine, have your person check `Win+R → msinfo32 → "BIOS Mode"`:

- **UEFI** (almost every box from ~2013 on) → Partition scheme **GPT**, Target **UEFI (non-CSM)**.
- **Legacy** (genuinely old) → Partition scheme **MBR**, Target **BIOS (or UEFI-CSM)**.

Rufus auto-flips to GPT/UEFI the moment a Win10 ISO loads — correct for modern hardware; only change it
for a legacy box. File system auto-sets to **NTFS** (Windows' `install.wim` is >4 GB) — leave it.

**3 · Click START — two dialogs are normal, not errors.**

- **"Revoked UEFI bootloader detected" → OK.** Rufus is flagging that the ISO's boot manager is on
  Microsoft's Secure Boot revocation list (the CVE-2023-24932 / "BlackLotus" fix) — **not malware; the ISO
  is genuine and fine.** In practice it still boots normally on **most** machines, because the revocation
  only blocks a bootloader on a box whose Secure Boot block-list (DBX) has actually been **updated** — a
  step most old refurb machines never had applied. If a particular target *does* reject it (a **"Security
  Violation"** at first boot), it's a 30-second fix: temporarily turn **Secure Boot OFF** in the target's
  BIOS, install, then turn it back on.
- **"Windows User Experience" (Customize installation?).** For an appliance, tick **Create a local
  account** (name it, e.g. `box`) **and Disable data collection (Skip privacy questions) → OK.** This bakes
  in a clean **local admin** and skips the whole Microsoft-account push — exactly the no-MS-account /
  no-PIN box an appliance wants (and it designs out the SMB/sign-in gremlin).

Wait for the Status bar to read **DONE** (green).

**4 · Install from the stick.** Boot the problem box from the USB (boot-menu key — commonly **F9**, or
**Esc** for the startup menu, on HP). **Install now** → when asked for a key, click **"I don't have a
product key"** → pick the **same edition** the box shipped with (Home vs Pro) → **delete the old Windows
partitions** → install.

## Your Windows license is safe — don't fear the wipe

> Since Windows 10, activation is a **digital license tied to the machine's hardware** — it lives in the
> **UEFI firmware** (embedded OEM key) and on Microsoft's activation servers. **It is not on the hard
> drive, so wiping the drive cannot erase it.** A clean reinstall re-activates **automatically** as long as
> you install the **same edition** (Home→Home / Pro→Pro) on the **same hardware**. You never type a key —
> click **"I don't have a product key"**, finish, connect to the internet once, and it flips to *activated*
> on its own.

> **Belt-and-suspenders, before you wipe** (admin PowerShell): record
> `(Get-CimInstance SoftwareLicensingService).OA3xOriginalProductKey` (the firmware OEM key) and `winver`
> (note Home vs Pro). For a frozen offline appliance you'll finish on a **local** account anyway, so a
> Microsoft-account link is optional, not needed for same-hardware reactivation.

## Then: hand off to the purpose-built build

Once you're on a clean Windows 10, you're done with this guide. Now give the machine its **one job** —
whatever single purpose you're repurposing it for (a map appliance, an info kiosk, a signage display, a
data screen, a dedicated tool). The pattern is the same whatever the job:

1. **Do all the online-once work first** — in a single internet session, install everything the box will
   ever need: the runtime it runs on, the app's software, and **any vendor driver** the purpose requires.
   A frozen offline box can't fetch anything later, so everything that needs the internet happens *before*
   the freeze.
2. **Make it autostart** — set the one app to launch on boot, set auto-login, so power-on → running, no
   clicks.
3. **Time-freeze the appliance** — after proving the job works, permanently disconnect its internet access.
   Leave Windows Update and background services unchanged. A standalone appliance needs no network;
   an appliance serving other devices may use an isolated trusted local network. Correct its clock locally
   as needed. This is different from Shield 11, which uses a dead-end gateway at Router 2 to keep RDP
   and local media connected to a Windows 11 VM.

> **A vendor-driver note for the online window.** If the job needs a device with its own driver (a GPS
> puck, a capture card, a USB instrument), install that driver *while you're still online*, before you
> freeze. Plugged in during the online session, Windows Update often fetches it automatically; if not,
> install the vendor's official package then. Some older driver installers need **.NET Framework 3.5**,
> which a fresh Windows 10 doesn't include — Windows offers to fetch it on demand the first time you run
> the installer; let it (you're online anyway). Confirm the device works **before you freeze.**

**That's Track 1.** A machine that was headed for the landfill, wiped to a clean factory base and frozen
into a single-purpose appliance that operates without internet connectivity. Removing the connection reduces direct internet exposure.

---

*Keep each section whole on a page when this renders to PDF; break between sections. Public-safe — no
employer or agency names.*
