# Two-player seamless handoff — test harness

Jim's A/B-roll concept: the Win10 box is a **dumb tuner** (a plain `<video>`). The broadcast side
emits **sequential files** (~3-min each in production); the viewer runs **two players** and the next
file is primed in the idle player so at the seam it **takes over without missing a packet**.
(v6 was the crude version — its element-swap broke audio at the seam. This harness tunes the handoff
and *measures* the seam against a known input.)

## Files
- `seg_0..5.webm` — known input: 6 files × 3 s, each a single constant tone (300, 400, 500, 600, 700,
  800 Hz) + black video. Each seam is a spot where the output tone should step **exactly once**.
- `serve_handoff.py` — serves the segments + the two-player page. `?lead=<ms>` starts the idle player
  that many ms early (silent, gain 0) so the gain-swap at the seam is instant; `?lead=0` swaps at the
  seam (gap test). Port 8840.
- `rig_handoff.js` — Playwright: runs the page headless at lead = 0 / 150 / 300 ms, feeds BOTH players
  through one AnalyserNode, and checks the OUTPUT reproduces the input.

## How the handoff works (page)
Two `<video>` A/B, each through its own GainNode into one AnalyserNode. Live player gain=1, idle gain=0.
Near the seam (`remain <= lead`) the idle player is started (still silent); at `remain <= 20 ms` the
gains flip instantly (live→0, idle→1). With `lead=0` the idle is started at the flip (gap risk); with
`lead>0` it's already running so the flip is seamless, at the cost of skipping ~`lead` ms of content.

## Read the result
- **tone sequence == 300,400,500,600,700,800** → all content played, right order.
- **longest silent run (ms)** → the seam GAP (want ~0).
- **overlap samples** → moments two tones sum (want ~0).
- SEAMLESS = sequence matches, gap ≤ ~120 ms, overlap ≤ 2 samples.

Run: `cd` here, `node rig_handoff.js`. (Sandbox can't fetch hls.js; this harness needs none — it's the
pure two-player relay. Results logged to `RESULTS.md`.)
