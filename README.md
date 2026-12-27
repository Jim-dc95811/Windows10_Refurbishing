# Windows 10 Refurbishing

**The Windows 10 Slow Club — too slow for Eleven, overkill for us.**

**Windows 10 Refurbishing is a free, open project that shows you two practical ways to give an older Windows 10 computer a useful second life.** Turn it into a dedicated offline appliance, or keep its existing programs and files while a Windows 11 computer handles internet browsing through a virtual desktop. Practical build instructions, actual screenshots and recorded bench results are included.

[**Visit the project website**](https://jim-dc95811.github.io/Windows10_Refurbishing/) · [**Browse the current manuals and configuration files**](https://drive.google.com/drive/folders/19zilHZUTCSo5df1Hr6edaghP6K80c5Vv?usp=drive_link)

## Pick your route

| | Track 1 — Repurpose | Track 2 — Shield 11 |
|---|---|---|
| Fate of the drive | Back up and verify files, then wipe it and clean-install Windows 10 | Preserve the existing installation, programs and files |
| New job | A dedicated offline appliance: map, kiosk, signage, information server or another tool | Keep the old PC doing its existing work; browse the web inside a disposable Windows 11 avatar |
| Network | Offline, or an isolated local network appropriate to the payload | A routed local network designed to remove the terminals' direct internet route; Windows 11 VMs on the internet-capable side |
| Main tools | Windows 10, Rufus, and the chosen payload | VirtualBox, Windows 11 Pro, Remote Desktop Connection, OBS Studio, MediaMTX and the existing browser |

**Time freezing (Track 1):** prepare and prove the dedicated job, then permanently remove internet connectivity. Leave Windows Update and background services unchanged; routine operation is offline, with occasional local clock correction as needed. A standalone appliance needs no network or gateway.

**Dead-end gateway (Shield 11 / Track 2):** the older PCs retain Router 2 as their local gateway. Router 2 can reach the VMs on its directly connected WAN subnet, but its own WAN has no usable default gateway. The Windows 11 guests use Router 1's real gateway to browse. This keeps local RDP and media working without an intended direct internet path for the older PCs. Validate the routing controls; this is not a physical air gap.

The primary implementers are small computer repair shops and local IT providers. The beneficiaries include budget-conscious small businesses, schools, nonprofits and households with several older PCs. A capable DIY operator can build it with their AI as well.

## Related projects — working examples and the origin of ScreenTransporter

- [**PC P25 Appliance**](https://jim-dc95811.github.io/PC-P25-Receiver-and-GPS-Map-Plotter/) — a dedicated radio receiver, GPS map plotter and offline navigation station, illustrating Track 1.
- [**ScreenTransporter**](https://jim-dc95811.github.io/The_ScreenTransporter/) — grew out of the Shield 11 need to use Remote Desktop for web interaction from an isolated Windows 10 PC while receiving quality video and audio. The idea turned out to have far wider applications than Shield 11: it evolved into a separate free Windows desktop broadcasting station for classrooms, demonstrations, meetings and other shared viewing, sending a selected screen region over a local Wi-Fi network. The current Shield 11 build uses OBS Studio and MediaMTX rather than requiring ScreenTransporter. ScreenTransporter remains in field evaluation.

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

### Optional deployment concept — your own on-demand viewing station

A business owner could show a client a product demonstration or a family could share a live event with relatives across the country. The viewer receives a browser link and watches; no social-media account, cloud video host or file upload is required. The owner opens a temporary viewing window and closes it when the session ends.

A dedicated Windows 11 broadcasting VM can live on the internet-capable side of Shield 11. A reachable public address at Router 1 allows a separately secured viewing service on that side to serve invited remote viewers without giving the Windows 10 terminals a direct internet route. Router 2’s dead-end WAN gateway stays unchanged.

Prefer port translation at the internet-facing edge router. Consult the IANA port registry and local network policy; choose an administrator-approved, unused external port that avoids conflicting assigned or reserved services and translate it to the secured service's internal port. The port numbers need not match. The invited viewer receives only the public-facing link; internal VM addresses and service ports stay in the administrator's configuration. Separate saved rules can serve different authorized audiences or dedicated VMs; control each independently and keep each disabled except during the intended session. Port selection does not authenticate a viewer. See the [IANA port registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml).

**Boundary:** This is an optional deployment concept, not a tested internet feature of the current software. ScreenTransporter’s native LAN viewer (HTTP, TCP 8834) has no login or encryption. Keep it private; an independently secured, authenticated and encrypted viewing gateway would be needed for private off-site viewing. A VM and a port forward alone do not provide that protection. WAN playback and capacity have not been validated.

This is separate from the tested local OBS/MediaMTX path. See the [ScreenTransporter remote-viewing concept](https://jim-dc95811.github.io/The_ScreenTransporter/#on-demand-broadcast).

### Optional third subsystem — preview and selectively retrieve files

The avatar can open and preview material in its own browser (PDFs, images, documents supported by Edge, video). OBS captures the rendered browser window rather than imposing a file-format-specific player on the old PC. Content opened in a separate application can be inspected over RDP or captured by selecting that application in OBS.

Jim also set up two separate Windows SMB shares: `vmshare` stored on the physical Win11 host and reachable from the VM, and `win11` stored inside the VM and reachable from its Win10 terminal. A selected download can be placed in the guest's share, scanned, and retrieved for local use. File retrieval is an explicit third path, separate from Remote Desktop and WebRTC; it is not RDP drive redirection. The precise share permissions and scan workflow should be documented for each deployment.

**Higher-isolation, viewing-only option:** omit the SMB shares entirely and keep Remote Desktop file/drive and clipboard redirection disabled. Download, open and inspect internet files only inside the disposable VM. The Windows 10 terminal receives remote display and encoded audiovisual data rather than intentionally receiving the original downloaded files. Windows file sharing is not a dependency of RDP or the OBS/MediaMTX playback path.

The protected LAN is a routed network, not a literal one-way or physical air gap. The design reduces direct internet exposure; it does not guarantee immunity to compromise, phishing or malicious media. The initial playback test is not yet a long-duration, restored-clone or simultaneous multi-seat proof.

## Current downloadable documentation

The [Google Drive deliverables folder](https://drive.google.com/drive/folders/19zilHZUTCSo5df1Hr6edaghP6K80c5Vv) is the current distribution point. Guides and saved configuration files are provided separately:

- [**Build It With Your AI — both tracks (PDF)**](https://drive.google.com/file/d/1ihv_uO96noQSSw15-0UJbs02Fl0SbC60/view) — start here, select a route, and review prerequisites.
- [**System Technical Reference — December 19, 2026 build record (62 pages + viewing concept addendum)**](https://drive.google.com/file/d/19IMcAHoFJUAXtqsV7TKXDJAN_PnvAVno/view) — service manual with both tracks, the S-G live-media chapter, actual installation screenshots and configuration restoration.
- [**Saved Shield 11 configuration files**](https://drive.google.com/drive/folders/15WtO_IYdeKvoV2E2AHNmbWxP7d2r_Vwn) — separate configuration folder.
- [**Shield 11 Quick Start Guide (17-page illustrated PDF)**](docs/Shield11_Quick_Start_Guide.pdf) — startup companion for an already configured system, covering the VM, MediaMTX, OBS, local playback and Windows 10 RDP.
- [**Shield 11 System Summary (PDF)**](https://drive.google.com/file/d/1yreyC6f8xD5TwsRpfzCvS_eDxlAl-SuB/view) — base topology, device roles and signal flow.

The project guidance is free; Windows guest licensing and other third-party requirements still apply. Check [Microsoft's Windows 10 servicing information](https://learn.microsoft.com/en-us/windows/release-health/release-information/) and [Windows 11 requirements](https://support.microsoft.com/en-us/windows/experience/compatibility/windows-11-system-requirements). Before any clean installation, make and verify backups and confirm your Windows edition and activation.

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

The older technical-reference HTML sources in `graphics/` are retained as earlier source snapshots; the December 19 technical reference in Drive and S-G addendum above are the current live-media documentation.

The project is free, open and non-commercial. Not affiliated with Microsoft, Oracle, OBS Project or MediaMTX.
