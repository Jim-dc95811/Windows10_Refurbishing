# Maximum-Compatibility RDP Settings

*The editable source for **RDP Compatibility Settings v5.pdf** (on the Google Drive deliverables folder). The bench-proven settings bible for the Track-2 Shield 11 build.*

The three stacked layers: **VirtualBox host → Win11 guest (RDP host) → Win10 `mstsc` client.** Every line below is either verified on the bench, a sourced fact, or an honest "leave the VirtualBox default." The tuning theater has been cut.

---

## Layer 1 — VirtualBox (per VM)

**General → Basic → OS type:** Windows 11 64-bit — sets the right Win11 defaults (TPM, EFI, SVGA).

**System → Motherboard**
- **Base Memory: 5000 MB (settled)** — a web-view guest uses ~3 GB; 5 GB is headroom.
- Boot order: Hard Disk first.
- Chipset: PIIX3 — the default; leave it.
- Pointing Device: USB Tablet (default) — absolute mouse, no grab/release.
- TPM 2.0 / EFI / Secure Boot: ON — the three Win11 requirements (confirmed on the box).
- I/O APIC: ON — VirtualBox requires it for a multi-core guest (auto-enabled).
- Hardware Clock in UTC: OFF — Windows expects a local-time RTC; leave it unchecked (it already is).

**System → Processor ← the one that bit us**
- **Processors: 4 vCPU (3 also works). NEVER 2.**
- ⚠ **VirtualBox bug #799:** on a Win11 host running VBox in WHPX/NEM mode (host has Hyper-V / VBS / Core Isolation on — the "green turtle" icon), a Win11 guest **hangs at boot with exactly 2 vCPUs** (and oddly 6; 1/3/4/5/7 boot fine). The 2-vCPU hang dies at EFI while bringing up the 2nd core. **4 is proven on the box.** Density is unaffected: CPU over-subscribes gracefully, and RAM is the seat ceiling, not cores — 4 vCPU per seat costs nothing on seat count.
- PAE/NX: ON (default for a 64-bit guest). Nested VT-x/AMD-V: OFF.

**System → Acceleration**
- Paravirtualization Interface: Default — picks Hyper-V for a Windows guest ("Hyper-V Paravirtualization"); leave it.
- Nested Paging: ON (default). Honest note: the box runs in WHPX/NEM mode, where Windows' own hypervisor manages memory, so this VBox toggle may be inert — leave it at the default either way.

**Display → Screen**
- Video Memory: 128 MB (default) — fine; this is the console display only.
- Graphics Controller: VBoxSVGA — the default/recommended for Windows guests.
- 3D Acceleration: OFF (default) — no GPU to pass through on this host.
- Monitor Count: 1.

**Display → Remote Display (VRDP): OFF / Disabled.**
⚠ This is VirtualBox's own RDP server (needs the paid Extension Pack). **Not what we use** — we Remote Desktop into Windows' RDP host *inside* the guest. The "Remote Desktop Server: Disabled" line in the VM's Details is this — correctly off.

**Display → Recording:** OFF.

**Audio:** Enable Audio ON, Controller Intel HD Audio, Output ON (defaults). This is the console's audio; RDP carries its own sound channel separately.

**Network → Adapter 1**
- Attached to: **Bridged Adapter** → the host's active LAN NIC.
- Adapter Type: Intel PRO/1000 MT Desktop (default) — leave it.
- Gives each clone its own LAN IP + MAC (set the clone's MAC policy to "generate new" at clone time).

**USB:** leave at the default controller (USB 1.1 / OHCI). ⚠ Do **not** select USB 3.0 (xHCI) without the Extension Pack — the VM can refuse to start.

**Shared Folders (optional, per VM — a clone does NOT inherit it):** add `vmshare` → `C:\vmshare`, Full, Auto-mount, for host↔guest files. Reach it in the guest at `\\vboxsvr\vmshare`.

**Guest Additions:** installed in the guest (display resize, shared folders, smoother mouse).

---

## Layer 2 — the Win11 guest (the RDP host)

- **Remote Desktop: ON** (Settings → System → Remote Desktop). NLA is on by default (the checkbox is gone from the modern Settings page; `SystemPropertiesRemote` shows it if you want to see it).
- **The account must have a password** — RDP refuses a blank-password local account by default.
- **Power — the one that actually matters: NEVER sleep, NEVER turn off the display.** Power mode Best performance; Settings → System → Power → Screen & sleep → both "Never." Win11 Modern Standby suppresses RDP input and drops sessions — the documented #1 "my RDP keeps disconnecting" cause. If it still naps: `powercfg /x standby-timeout-ac 0` and `powercfg /x monitor-timeout-ac 0`.
- **Browser graphics acceleration: OFF** (Edge/Chrome → Settings → System → "Use graphics acceleration when available" → OFF, then restart the browser). Proven on the gear — the fix for ugly/uneven web-page text over RDP.
- Display scaling: 100% or 150% to taste.

---

## Layer 3 — the Win10 `mstsc` client

Open `mstsc` → Show Options:

- **Display tab:** Resolution Full Screen (matches the Win10's screen); Color depth Highest Quality.
- **Experience tab:** turn "Reconnect if the connection is dropped" ON. Everything else (connection speed, bitmap caching, font smoothing) — leave at default; on a gigabit LAN it makes no real difference.
- **Local Resources tab — THE SEAL (our decision, set here in the GUI, no `.rdp` files):** uncheck **Clipboard + Printers**; **More…** → uncheck **Drives, Video capture devices, Other supported PnP devices.** Audio: "Play on this computer," "Do not record." Keyboard: "Apply Windows key combinations: On the remote computer (full screen only)." → **pixels-down / input-up only; saves land on the VM, reverse-RDP channel closed.**
- **Windows updates — nothing to do.** RDP's NLA/CredSSP was fixed in 2018 and is permanent in every Win10 since; any Win10 from the last several years already has it. Freeze the box as-is.

---

## Cross-layer gotchas (the ones that actually bite)

- **2 vCPUs = no boot (VBox bug #799).** On a Win11 host in WHPX/NEM mode (VBS/Hyper-V/Core Isolation on → green turtle), a Win11 guest hangs at boot with exactly 2 vCPUs. Use 3 or 4 (4 proven). The hang dies at EFI AP bring-up. **This is the real one.**
- **Modern Standby drops RDP** — set the guest to never sleep (Layer 2).
- **VBox VRDP ≠ Windows RDP** — "Remote Display" is VirtualBox's own server (Extension Pack); use the Windows host inside the guest; leave VRDP off.
- **USB 3.0 without the Extension Pack → VM won't start.** Keep USB at the default controller.
- **Two clones both named "Shield11" on the LAN → NetBIOS duplicate-name clash.** Rename each clone (RDP-by-IP works either way).
- **Blank-password account can't RDP** → give the guest account a password.
- **CredSSP CVE-2018-0886** — in theory a client/host CredSSP mismatch throws an auth error; in practice it was fixed in 2018 and is permanent, so any recent Win10 is fine. No action.

---

## Decisions locked

- **5 GB RAM + 4 vCPU per VM (never 2 vCPU).**
- **No `.rdp` files** — redirection seal set in the `mstsc` GUI (Layer 3).
- **Saves land on the VM, not the Win10** (Win10 = pure terminal; VM disposable).
- **Fleet = clones only, base parked as the golden template; rename each clone.**
