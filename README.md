# Windows 10 Refurbishing

**The Windows 10 Slow Club — too slow for Eleven, overkill for us.**

Working PCs that missed the Windows 11 hardware requirements don't have to become e-waste. This project documents two independent ways to give them a useful second life, with practical build instructions, actual screenshots and recorded bench results.

[**Visit the project website**](https://jim-dc95811.github.io/Windows10_Refurbishing/) · [**Download the current manuals and configuration package**](https://drive.google.com/drive/folders/19zilHZUTCSo5df1Hr6edaghP6K80c5Vv?usp=drive_link)

## Pick your route

| | Track 1 — Repurpose | Track 2 — Shield 11 |
|---|---|---|
| Fate of the drive | Wipe it and clean-install Windows 10 | Preserve the existing installation, programs and files |
| New job | A dedicated offline appliance: map, kiosk, signage, information server or another tool | Keep the old PC doing its existing work; browse the web inside a disposable Windows 11 avatar |
| Network | Offline, or an isolated local network appropriate to the payload | Windows 10 terminals behind a second router with a dead-end WAN gateway; Windows 11 VMs on the internet-capable side |
| Main tools | Windows 10, Rufus, and the chosen payload | VirtualBox, Windows 11 Pro, Remote Desktop Connection, OBS Studio, MediaMTX and the existing browser |

The primary implementers are small computer repair shops and local IT providers. The beneficiaries include budget-conscious small businesses, schools, nonprofits and households with several older PCs. A capable DIY operator can build it with their AI as well.

## Shield 11 — working live picture and sound

**December 19, 2026 bench milestone:** the Windows 11 avatar streamed its Edge window and audio to a Windows 10 browser on the actual two-router LAN. The operator reported that it “plays beautifully.” A subsequent 10.05-second capture confirmed an established Remote Desktop TCP connection and continuous MediaMTX WebRTC UDP traffic on the same VM/bridge link. Jim verified simultaneous operation.

Remote Desktop remains the interaction path. For full-motion audiovisual playback, OBS captures and encodes the rendered browser window inside the VM, publishes to MediaMTX locally using WHIP, and MediaMTX serves a WebRTC player to the Windows 10 browser. The original network separation stays intact.

```text
Internet → Windows 11 VM: Edge → OBS Studio → MediaMTX
                                              │
                                 local switch / bridge router
                                              │
                                    Windows 10: Edge player

Windows 10 ─── Remote Desktop interaction ───→ Windows 11 VM
```

| Component | Tested baseline |
|---|---|
| OBS Studio (inside the VM) | 33.0.3; Window Capture + application audio |
| MediaMTX (inside the VM) | 1.22.1; local WHIP publish; WebRTC player |
| Media | H.264 video + Opus audio |
| Windows 10 viewer | Existing Microsoft Edge; open the reachable VM address at port 8889 and path `/edge` |
| Python / custom relay | **Not required for Shield 11.** Only use Python for a Repurpose payload if it needs it. |

[**Live-media pictogram and theory of operation**](https://jim-dc95811.github.io/Windows10_Refurbishing/shield11-live-media.html)

### Optional third subsystem — preview and selectively retrieve files

The avatar can open and preview material in its own browser (PDFs, images, documents supported by Edge, video). OBS captures the rendered browser window rather than imposing a file-format-specific player on the old PC. Content opened in a separate application can be inspected over RDP or captured by selecting that application in OBS.

Jim also set up two separate Windows SMB shares: `vmshare` stored on the physical Win11 host and reachable from the VM, and `win11` stored inside the VM and reachable from its Win10 terminal. A selected download can be placed in the guest's share, scanned, and retrieved for local use. File retrieval is an explicit third path, separate from Remote Desktop and WebRTC; it is not RDP drive redirection. The precise share permissions and scan workflow should be documented for each deployment.

**Higher-isolation, viewing-only option:** omit the SMB shares entirely and keep Remote Desktop file/drive and clipboard redirection disabled. Download, open and inspect internet files only inside the disposable VM. The Windows 10 terminal receives remote display and encoded audiovisual data rather than intentionally receiving the original downloaded files. Windows file sharing is not a dependency of RDP or the OBS/MediaMTX playback path.

The protected LAN is a routed network, not a literal one-way or physical air gap. The design reduces direct internet exposure; it does not guarantee immunity to compromise, phishing or malicious media. The initial playback test is not yet a long-duration, restored-clone or simultaneous multi-seat proof.

## Current downloadable documentation

The [Google Drive deliverables folder](https://drive.google.com/drive/folders/19zilHZUTCSo5df1Hr6edaghP6K80c5Vv?usp=drive_link) is the current distribution point. Look for:

- [**Shield11 Quick Start Guide (17-page illustrated PDF)**](docs/Shield11_Quick_Start_Guide.pdf) — start the configured VM, MediaMTX and OBS, test local playback, and step through the Windows 10 RDP setup. Also available from the project website and Google Drive.
- `Keeping_Windows_10_Alive_Technical_Reference_2026-12-19.pdf` — the revised 62-page service manual with both tracks, the new S-G live-media chapter, actual installation screenshots, software list and configuration restoration.
- `Keeping_Windows_10_Alive_Manual_and_Configuration_2026-12-19.zip` — the complete manual, pictogram HTML, original saved OBS/MediaMTX configuration archive and restoration notes.
- Shield 11 System Summary — the canonical base topology, device roles and signal flow.
- The original **Build It With Your AI** guide and other source/reference materials.

## Repository map

| Resource | Purpose |
|---|---|
| [Project website source](docs/index.html) | Public two-track introduction and download links |
| [Live-media theory of operation](docs/shield11-live-media.html) | S-G pictogram, configuration and bench result |
| [Repurpose guide](Repurpose%20an%20Old%20Win10%20PC%20-%20With%20Your%20AI.md) | Track 1 clean install and freeze |
| [Application ideas](Win%2010%20App%20Ideas.md) | A living catalog of offline appliance jobs |
| [Universal Display Engine](Universal%20Display%20Engine.md) | Track 1 offline file-display payload |
| [System Summary source](graphics/shield11_system_summary.html) | Canonical Shield 11 base architecture |
| [Build With Your AI source](graphics/build_with_your_ai.html) | Two-track build guidance |
| [Magic Cabinet experiments](Magic%20Cabinet/README.md) | Earlier custom streaming and record-and-forward research; retained for reference |
| [Project state](CLAUDE.md) · [Flight plan](FLIGHT%20PLAN.md) · [History](HISTORY.md) | Engineering continuity and outstanding tests |

The older technical-reference HTML sources in `graphics/` are retained as earlier source snapshots; the December 19 PDF in Drive and S-G addendum above are the current live-media documentation.

The project is free, open and non-commercial. Not affiliated with Microsoft, Oracle, OBS Project or MediaMTX.
