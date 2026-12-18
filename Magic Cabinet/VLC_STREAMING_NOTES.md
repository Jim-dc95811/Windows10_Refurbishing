# VLC streaming — variables & gotchas (researched 2026-12-18)

*Magic Cabinet · Claude-to-Claude. Context: after the browser-record/MediaRecorder/MSE stack kept
breaking on the audio stitch, Jim's move is to reach for **VLC** — mature, hard-won streaming software
that owns the whole muxed-stream + buffer + A/V-sync pipeline, so the weak Win10 box only has to decode
a normal stream. This is the right class of tool. These are the variables, sourced from VideoLAN's own
wiki + dev-confirmed forum threads — not from memory.*

## The shape
- **Sender** = VLC on the VM (streams out). **Receiver** = VLC on the Win10 box (opens the network URL,
  plays from its buffer).
- **Transport to start = HTTP** (TCP: buffered, firewall-friendly, the VM is the *server* and the Win10
  connects to it — fits the Shield 11 route Win10 → bridge NAT → VM exactly; media out only, airgap intact).

## ⚠ The two variables that dominate everything

### 1. Frame rate — the trap that's on the dialog (`1.00 f/s`)
- `screen-fps` **default is effectively 1 fps** in the GUI. Fatal two ways:
  - The GUI spinner **doesn't reliably write your value into the generated `sout` string** — it can stay
    `screen-fps=1` no matter what you pick, giving ~1–2 fps on playback.
  - **A VLC *client* cannot receive a stream below 5 fps** (it can send one, but VLC won't play it back).
- **Do:** set 25–30 fps AND **verify the generated stream string actually contains `:screen-fps=30`**
  before streaming (turn on "Show more options" / check the Customize string).
- Source: VideoLAN wiki *Documentation:Modules/screen* (`screen-fps`), wiki *Streaming HowTo* ("client
  cannot receive < 5 fps"), forum p198596 (spinner doesn't update the string; 1–2 fps playback).

### 2. Audio — `screen://` is VIDEO ONLY (same wall as the browser stack, new side)
- `screen://` **does not capture audio.** (VideoLAN forum, confirmed repeatedly.)
- The old "add **Stereo Mix** as `--input-slave=dshow://`" trick is **documented-broken** — you get
  *video or audio, never both*; a VLC dev states slave-input won't do this with the current structure.
- **The one path that works (VLC 3.0+, which Jim is on) — WASAPI loopback, CLI only:**
  ```
  vlc.exe screen:// --input-slave wasapi:// --wasapi-loopback --sout ...
  ```
  (Rémi Denis-Courmont, VLC core dev: *"Audio loopback is supported on Windows in VLC 3.0 onward. There
  is no UI for it so you'll have to use the CLI."*) Captures "what you hear" natively — no Stereo Mix,
  no VB-CABLE.
- **⚠ GUI-only tension:** video-only desktop streaming is fully GUI-able; **getting the video's SOUND into
  a desktop stream has NO GUI** — it's the one-line WASAPI-loopback command above. Flag for Jim.
- Source: VideoLAN forum p461367 (WASAPI loopback, 3.0+, "no UI"), p500102 / p310705 / p245349
  (input-slave broken, video-or-audio-not-both).

## The rest of the variables
| Variable | What to know | Source |
|---|---|---|
| **Transcode** | `screen://` is a **raw** input → a codec is **mandatory** (H.264 typical). | wiki Streaming HowTo / forum p15881 |
| **Mux/container** | Must be **streamable**: use **MPEG-TS** (HTTP/UDP/RTP) or MJPEG-over-HTTP. **MP4 is NOT live-streamable** (index written at end) — and the GUI's default profile is "H.264 + MP3 **(MP4)**", a common mis-pick. | forum p514361 (wizard), general muxer behavior |
| **Transport** | HTTP (TCP, buffered, VM=server — best first choice) vs RTP/UDP (lower latency, can drop) vs MMSH. | wiki Streaming HowTo |
| **Caching/buffer** | Receiver **`network-caching`** = the play-behind buffer (record-and-forward cushion); sender `screen-caching`. | wiki Modules/screen |
| **Resolution/region** | Whole desktop, or a region (`screen-top/left/width/height`); downscale to cut CPU + bandwidth. | forum p373878 |
| **CPU (sender)** | Windows screen capture + real-time H.264 encode is **heavy**; docs say keep fps low. The VM is capable but it's not free. | forum p13454 |
| **GUI reliability** | VideoLAN's own wiki: using the GUI to stream "many times will choose the wrong thing" — **verify the generated `sout` string.** | wiki Streaming HowTo |
| **Port/firewall** | Open the chosen port on the VM; nothing else about the airgap changes. | — |

## ★ The general-contractor fork (decide this FIRST)
Capturing the **desktop** is the *hard* path — video-only, CLI-only audio, CPU-heavy. **If the thing being
streamed is a video FILE, don't capture the desktop at all** — point VLC's Stream at the **file**
(Media → Stream → File). That carries **audio + video natively** (just demuxing a file), is far lighter,
and is **fully GUI-able with no WASAPI/CLI step.** Desktop capture only earns its pain when the source
*isn't* a file (a live web video, or an app you can't get a file of).

**So the real question is: are we streaming a FILE or a LIVE/web video?** That answer picks the path.

## GUI path for a desktop stream (if we go that way), from the VideoLAN forum
Media → Open Capture Device → Capture mode **Desktop** → down-arrow next to Play → **Stream** → Next →
New destination **HTTP** → Add → set **Port** → Next → **Profile** (⚠ pick a **TS** profile, not the MP4
default; edit it to set H.264 + the fps) → Stream. Then on the Win10 box: Media → Open Network Stream →
`http://<VM-IP>:<port>`. Audio needs the WASAPI-loopback CLI line above — there is no GUI for it.
