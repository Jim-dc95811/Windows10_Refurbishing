## ⛔⛔⛔ SPECIAL RULE #1 — THE MOST IMPORTANT RULE OF ALL (Jim, 2026-12-19) ⛔⛔⛔

**NO CACHING FOR BROADCAST PURPOSES. FLOW-THROUGH ONLY.** Once the broadcaster starts, a chunk of
data lives in RAM **only long enough to make it out of the broadcaster, then it is gone** — freed
immediately, never accumulated, never kept as history or an archive. The woodchipper analogy: chips
blow straight through the chute and out; nothing piles up behind it.

**If this rule is broken, memory fills and the whole thing crashes.** A broadcaster is a **pipe, not
a bucket.** Hold a byte only as long as it takes to push it out, then release it. No seek-back, no
replay buffer, no "just in case" cache — the Win10 side is forward-only (rewind/re-feed happens at the
RDP level, not here). Any design that retains more than the few chunks in flight is WRONG and is
rejected on sight.

---

# MP4 Plan — the new path for stitching browser recordings

**Written 2026-12-19. Supersedes the WebM/Magic-Cabinet stitching struggle.**
This is the canonical plan for how we join browser-recorded clips into one file. The decision:
**record to MP4 / H.264 instead of WebM, and stitch losslessly with FFmpeg `-c copy`.**
No more WebM file scripts at this point (Jim, 2026-12-19).

---

## The one-paragraph story

We spent a night fighting WebM merge relays (Magic Cabinet v9–v12) and they kept failing. On
2026-12-19 Jim opened a fresh start and asked the simpler question: what would it take to stitch
individual recorder files into one? Investigating that led to a better answer than any relay —
**the browser doesn't have to record WebM at all.** Jim's real Edge (v159) records **MP4 / H.264 +
AAC** natively, which is the most compatible, most concat-friendly video format there is, has
hardware encode on his box, and can be joined **losslessly** with FFmpeg `-c copy`. That likely
makes the whole stitching problem simple. The deciding test is in flight.

---

## What we verified this session (all from real bytes / real browser, not memory)

### 1. A real Edge MediaRecorder WebM has NO duration in its header
Dissected Jim's actual Edge screen capture (`edge-tab-…​.webm`, VP9 + Opus mono, 3816×1662):
- Container = Matroska/WebM. **Segment size = UNKNOWN (streamed).**
- The Info header carries **TimecodeScale = 1 ms** but **NO Duration element at all.**
- `ffprobe` reports `duration=N/A`.
- The real length lives only in the **cluster timecodes** (last cluster timecode ≈ file length; this
  file: 145 clusters, 0 → 102,444 ms ≈ 102.4 s).
- An **ffmpeg-finalized** WebM, by contrast, DOES write Duration in Info (e.g. 60.008 s).
- **Why naive byte-concat of two WebM fails:** file 2 carries its own EBML header + Segment + Info +
  Tracks (can't sit mid-stream), AND file 2's cluster timecodes restart at 0 (they'd jump backwards).
  The missing duration isn't the blocker for streamed files (nothing to "fix" there) — the seam is the
  restarting timecodes + the second header.

### 2. lossless-cut = FFmpeg concat demuxer (lossless, but picky about streamed WebM)
- lossless-cut is a GUI wrapper over FFmpeg. Merge = the **concat demuxer** with `-c copy` = stream
  copy = **lossless**. Requires identical codecs + timebase; the demuxer shifts each later file's
  timestamps to continue after the previous (handles the seam for us).
- Known rough edge: concatenating **streamed-mode** Matroska/WebM (what MediaRecorder produces) can
  fail ("Timestamps are unset … PTS invalid dropping"). The fix is to **remux each clip first**
  (`ffmpeg -i streamed.webm -c copy clean.webm`), which finalizes it and writes a duration.

### 3. ConversionTab (the Windows Store app) merge = local but lossy + metered
Full experiment: made two VP9/Opus test clips, Jim merged them in the app, I dissected the output.
- **Local / airgap-safe:** "Your videos stay on your device. Nothing is uploaded." Good.
- **It RE-ENCODES — not a stream copy.** Inputs were VP9 + Opus-mono; output was **VP8 + Opus-stereo**
  (a codec change is only possible via re-encode). Encoder tag `Lavf…` = it drives FFmpeg underneath.
- Output was **one clean finalized file**: single Segment, proper Duration (12.049 s), continuous
  timecodes, plays through the join cleanly, fully seekable.
- **Order = clip-list order** (draggable in the UI); it merged in the order the clips sat.
- Verdict: robust and dumb-simple, but **lossy (VP8 downgrade), slower (re-encode), metered**
  (2 free conversions → ads/credits/Pro). Fine for a one-off; wrong for a repeated/appliance flow.

### 4. The lever: Edge records MP4 / H.264 natively (confirmed on Jim's machine)
- Sourced fact: Chromium added **MP4 container support to MediaRecorder in June 2024 (Chrome 126)** —
  H.264 video + AAC audio. Also MKV; HEVC on some builds. Safari is MP4-only (mirror of old Chrome).
- **Probe on Jim's real Edge 159** (`Edge Format Probe\Check Edge Recording Formats.html`) returned:
  - MP4 **YES**: `video/mp4;codecs=avc1.42E01E,mp4a.40.2` ✓ (H.264 + AAC),
    `avc1.640028,mp4a.40.2` ✓ (H.264 High + AAC), `mp4;codecs=vp9` ✓, `mp4;codecs=av01` ✓.
  - HEVC (`hvc1`/`hev1`) = **NO** (doesn't matter to us).
  - All WebM variants ✓; MKV with H.264 ✓; `audio/mp4;codecs=mp4a.40.2` ✓; `audio/ogg;opus` = NO.
  - Default container not reported until `start()` (Edge, like Chromium) — moot, we request MP4 explicitly.

---

## The decision (the new path)

**Record to MP4 / H.264 (+AAC).** In MediaRecorder, request, with a fallback chain:
`video/mp4;codecs=avc1.42E01E,mp4a.40.2` → `"avc1.640028,mp4a.40.2"` → `avc1,mp4a.40.2` → `avc1` → `video/mp4`.

**Why MP4/H.264 over WebM:**
- Most universally compatible + concat-friendly container/codec.
- **Hardware H.264 encode** on the box → faster + smaller than the sluggish VP8/VP9 screen capture.
- Enables a **lossless FFmpeg `-c copy` stitch** (no quality loss, trivial CPU).
- Likely sidesteps the streamed-WebM no-duration / timecode-restart mess entirely.

**Standing rule (Jim, 2026-12-19): NO MORE WEBM FILE SCRIPTS at this point.** The Magic Cabinet WebM
relay saga (DESIGN LAW, LOCKED MECHANISM, v9–v12) is parked/superseded.

---

## RESOLVED — the duration question (2026-12-19, proven on Jim's real Edge files)

Edge's MP4 IS a **fragmented MP4 (fMP4)** — but, unlike the WebM, it **writes a real header duration**
(test files: A = 6.605 s, B = 6.469 s in `mvhd`, timescale 1000) plus an `mfra` seek index. So the
feared "fMP4 has no/zero duration" quirk **did not bite** on Edge. MP4/H.264 off Edge is well-formed
and stitch-friendly.

---

## PROVEN — the deciding test passed (2026-12-19, Jim's real Edge files)

Jim recorded two real clips in Edge (`Edge_MP4_A.mp4`, `Edge_MP4_B.mp4`) with
`MP4 Test Recorder\Record MP4 Test Clip.html`. Dissection + concat:
- Both = **H.264 video + AAC audio**, 1280×720, 48 kHz stereo; fragmented MP4, each with a **real header
  duration** (6.605 / 6.469 s) + `mfra` index.
- **`ffmpeg -f concat -i list.txt -c copy out.mp4` = LOSSLESS** (stream copy, no re-encode; codecs
  preserved) and it **de-fragmented into ONE clean progressive MP4** (`ftyp/moov/free/mdat`), correct
  header duration **13.058 s**.
- **Real-browser play-through: clean.** Headless Chromium played 0 → 13 s straight through the 6.6 s
  join — **0 stalls, 0 errors**, correct order (A→B, confirmed by frame grabs), fully seekable across the seam.

**Verdict:** record to MP4/H.264, stitch with `ffmpeg -c copy` → lossless, one clean file, seamless
playback. The WebM pain (no duration, streamed, concat chokes) is gone.

## RESOLVED — the seam is a non-issue; plain `-c copy` concat is the method (2026-12-19)

Chased the seam to the end and it's settled:
- The "non-monotonic DTS" I first flagged was **my own `-f null` re-decode test artifact**, not a flaw.
  The actual `-c copy` output is **strictly monotonic** (392 video + 606 audio packets, 0 violations),
  throws **no warning on creation**, and plays clean. (I overstated it; corrected.)
- The only real seam artifact is a **~78 ms audio gap** from MediaRecorder recording audio slightly
  shorter than video (a documented cross-browser MediaRecorder trait: Mozilla bugs 1294753/1300169/
  1262851). It is **method-independent** — ConversionTab's lossy re-encode (which also cut video bitrate
  ~5.6×, 1166→208 kbps) **still had the same ~67 ms gap**, so re-encoding buys nothing.
- **Internet dive (VideoHelp threads + ffmpeg wiki/trac):** the people with *real* glitches were joining
  `.ts`/open-GOP camera clips, worse than ours. Proven zero-warning fixes others use: **re-wrap each clip
  to a fresh MP4 then concat-demuxer** (Wayneos: "No warnings and no playback glitches"), or **MP4Box
  `-cat`**, or Avidemux for broken inputs. A VideoHelp super-mod's verdict: *"if the audio is in synch I
  wouldn't worry that much."*
- **THE DECIDER (Jim, 2026-12-19):** a ~10 s lossless demo of his two real clips (seam ~6.6 s, real ~80 ms
  audio dropout) — **Jim could not detect the gap even while looking for it.** Below human perception.

**SETTLED METHOD:** record MP4/H.264 in Edge → join with `ffmpeg -f concat -i list.txt -c copy out.mp4`.
Lossless, instant, seamless to eye and ear. **No audio-pad, no re-encode, no flags needed.**
**Only caveat for later:** the ~78 ms gap is per-seam; across *many* clips it could accumulate into
audible audio drift (documented for 85–300-clip joins). Revisit an audio-align step ONLY if a long
multi-clip stitch ever shows audible drift — not needed for normal use.

---

## Working notes / landmines (carry these)

- **Test every program in a real browser engine before handing it over** (headless Chromium via
  Playwright), not just a decode/structure check. Jim caught a hand-off once that was only
  decode-tested.
- **Deliver via the bridge to `C:\Users\dc958\Downloads\...`**, then **verify size with
  `device_list_dir`** — "written, no rejections" is not proof it landed.
- **Open the test HTMLs in EDGE specifically** (the browser Jim records from), not whatever is default
  — a different browser answers for the wrong engine.
- **`getUserMedia` needs a secure context** (`file://` is not one), so the recorder uses
  `canvas.captureStream()` + a WebAudio `OscillatorNode` → `MediaStreamAudioDestination` for a
  permission-free, offline-capable video+audio source.
- **The codec is the wall (FFmpeg/libvpx/x264's job); the container + metadata + structure is ours to
  work in directly.** Stitching lives in the container layer — which is exactly why it's solvable by us.
- Sandbox tools for dissection: `ffmpeg`/`ffprobe`; the EBML walkers in `/home/claude/tagteam/`
  (`ebml_info.py`, `last_tc.py`); for MP4, `ffprobe` + a small ISO-BMFF box walker (and `mp4dump` if
  present). Note: open-source sandbox Chromium can record MP4/H.264 here, but it is **not authoritative
  for Edge** — Jim's real files are the ground truth.

---

## Context: where this sits in the project

This is the **Track-2 / Magic Cabinet** lineage — getting full-motion video+audio from a disposable
Win11 VM to the airgapped Win10 box, as a second pipe beside RDP. The stitching building block is the
foundation; recording to MP4/H.264 is the input-format decision that should make the whole pipe
simpler and lossless. The WebM relay approaches (v6–v12) are in `HISTORY.md` and are **not** to be
reopened (Jim's standing instruction).
