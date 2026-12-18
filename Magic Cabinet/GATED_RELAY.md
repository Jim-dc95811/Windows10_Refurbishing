# The 4-Way Gated, Clock-Locked, Deeply-Buffered Relay

*Design concept — Jim, 2026-12-17. Captured from the tag-team experiment run the same night.*

## The problem this solves

A tag-team of recorders/players hands a continuous signal across piece boundaries ("seams").
Measured tonight, the weak joint is the **record handoff**, and it's weak for one specific reason:
it hands off on a **gap**. Recorder B starts *after* recorder A stops, and the source keeps running
during that wall-clock gap — so a sliver of source is captured by **no** recorder at every seam, and
the loss **accumulates**.

**Measured (sandbox, 20 s master, audio fingerprinted — a clean 1 s tone step 500→2400 Hz, so any
gap/overlap/drift reads as a number):**

| Stage | Result vs master |
|---|---|
| Control — exact (ffmpeg) split into 4×5 s + reassemble | tones 0→19 in order, 0 silence, **0 off** (proves the harness + the concept) |
| Real record tag-team (2 browser `MediaRecorder`s, 4×5 s) | recorders tagged in at **0, 5.02, 10.083, 15.129 s** (each late; wall gaps 81/60/44 ms); reassembled = **4 windows off, ~130 ms cumulative drift** |
| Full loop (record tag-team → senders tag-team, captured) | 0→19 in order, 0 silence, **0 off** (the sender stage used a gain-swap, not stop/start, so it added no drift) |

Across the whole loop: **audio was never lost** — 0 silence, 0 unreadable, tone order perfect. (Note:
this is the seam-**drift** problem. The *total audio failure* seen on the real VM→Win10 box did **not**
reproduce in this loop — that is a separate issue, specific to that environment, not fixed by this.)

## The concept

Replace event-timed, gap-based handoffs with **overlap handoffs gated by one shared clock**.

1. **One master clock, four gates.** All four participants — 2 recorders + 2 senders — pass the baton
   on a tick of the **same** clock, never on their own `stop`/`ended` event. The cut is a fixed
   timestamp everyone agrees on (A owns [0–5), B owns [5–10), …). Because nothing waits on "A
   finished" — it waits on "the clock said 5" — no per-component latency enters, and the ~130 ms drift
   goes to **zero**.

2. **Overlap, then gated trim.** B starts recording *before* A stops, so both cover the seam and there
   is never an uncaptured instant (the **push**). At the join, the gate picks the one precise cut inside
   the overlap and trims the other side (the **pull**) — so there's no duplication either. Gap becomes a
   clean butt-joint. Same baton on the two senders.

3. **Prime the pump.** Before the output plays a single frame, let the chain run ahead and **bank
   several finished segments** in a buffer. The sender then always has the next segment — and the one
   after — already in hand, so a slow recorder or a fat handoff never starves the output. Buffer depth
   is pure slack, spent freely, because latency does not matter here (record-and-forward, not a live
   stream).

**The two halves do two different jobs:** the **shared clock** makes every seam land in exactly the
right place; the **primed buffer** makes sure a seam never arrives empty.

### The cut fires on a FRAME, not a wall-time (Jim, 2026-12-17)

The clock does not *cut* at an idealized time (15.000 s); it **schedules** the handoff to roughly there,
and the shaver **snaps the actual cut to a real frame** near that target — ideally a keyframe. Frames
land on their own grid (30 fps = 33.37 ms apart; real capture is often variable), so a fixed 15.000 s
cut never lands on a frame edge — it slices mid-frame and drifts from the real grid as segments
accumulate. Anchoring the cut to a frame makes every seam frame-exact and butt-joined, and if that
frame is a keyframe the shave needs no re-encode. This is standard segmenter behavior (HLS/DASH,
ffmpeg's segment muxer): segment length is a **target**, the real cut snaps to a keyframe, so actual
durations genuinely come out like 14.956 s — correct, not an error. **So the two roles sit together:
the clock paces/coordinates the four gates (when, roughly); the frame mark is the exact cut (where).**
The over-record margin guarantees a real frame/keyframe is always within reach of the target.

### Over-record and shave — the margin (Jim, 2026-12-17)

Make the overlap a deliberate, generous **margin**: capture past both edges on purpose, then the gate
**shaves** back to the exact clock window. The margin absorbs real-world slop — a recorder that tags in
a few ms late, or clock jitter — because the true seam sample is still inside what was captured, so the
gate always has material to trim to the precise cut. No margin → any wobble is a gap; generous margin →
wobble is harmless. Over-record freely.

**CPU cost — light, with one nuance:** the extra captured material is a few frames / a few ms of samples
per segment (nothing), and this is record-and-forward, not a whole-stream real-time encode — fine on old
Win10 hardware. The shave itself: **audio** trims sample-exact anywhere (cheap); **video** cuts cleanly
only on a **keyframe**, so a frame-exact video shave means either forcing frequent keyframes (one always
near the cut) or re-encoding just the boundary sliver — CPU only at the seam, never the whole stream.
Two knobs: margin size and keyframe spacing.

### Steady state — "true synchronicity" (Jim, 2026-12-17)

The first few segments (~4) are a **fill transient**: nothing plays yet, the chain just banks the
buffer. Once full, the pipeline is in **steady state** — each clock period the recorders finish exactly
one segment and the senders consume exactly one. The buffer level then stays constant, and the record
side and the send side run **phase-locked, separated by a fixed offset = the buffer depth**. That
constant-offset lockstep *is* the true synchronicity: producer rate == consumer rate, both gated by the
one clock, push (bank ahead) balancing pull (draw). Price = the initial fill latency (~4 segments),
free here. Constraint = **prime depth must exceed worst-case handoff jitter**, or the buffer underruns
at a seam and the gap is back; 4 is a sound starting depth, tunable.

## ❌ FAILED ON THE BOX (2026-12-18, 00:09)

Built server-side as the real push/pull slicer (`mc_build2/mc_relay.py`, delivered to
`Downloads\Magic Cabinet Slicer\`): ONE continuous MediaRecorder → the relay cuts the payload on
webm Cluster boundaries into headerless pieces, holds the in-progress cluster as margin, primes 3,
forwards header+clusters as one stream to a plain `<video>`. **Sandbox passed end to end** (tones
0→19, waveform corr 0.9998 vs the original, no dropout). **On Jim's real hardware it LOCKS UP
COMPLETELY after ~10 seconds.** So the sandbox pass below proves nothing for the real case — the
headerless design is NOT validated on hardware. ~10s ≈ when the primed buffer fills and the viewer
stream starts draining the growing buffer. Undiagnosed; candidate causes: the `FEED.cv` lock held
across the whole-buffer rescan + cluster copy in a ThreadingHTTPServer as `buf` grows; unpaced
viewer drain; real MediaRecorder cadence differing from the sandbox. **Diagnose the lockup on the
box before building anything else.**

## What it fixes / doesn't

- **Fixes:** the accumulating seam drift measured above (gap-based, event-timed handoff → clock-gated
  overlap handoff).
- **Candidate fix for the audio break too (corrected 2026-12-17):** the real-box audio failure is a
  **PIECING** problem, not capture — it appears only in multi-piece assembly (v6 element-swap, v7 MSE,
  path A two-player swap), while finished-file playback carries good audio (Jim's ear + the ladder
  progression: we only built v6 to go continuous, so finished-file audio must have been good). This
  headerless reassembly rebuilds ONE continuous finished-file-like stream (no swap, no MSE), and the
  live test measured audio **intact end to end** — so it's the candidate FIX, pending the on-box ear
  test. *(An earlier note here calling it "separate from / not a fix for the audio" was wrong — it
  assumed a capture fault that the ladder disproves.)*


### PROVEN in miniature (2026-12-17) — headerless slice & reassemble

Carved a continuous 20 s recording's payload at webm **Cluster** boundaries into **headerless** pieces
(one shared header kept aside), handed them as 4 pieces, reassembled = header + pieces. Measured vs the
original with the harness: **0→19 in order, 0 silence, 0 off — zero drift, byte-identical to the
original.** A piece **alone** is undecodable (`EBML header parsing failed`) — confirming the pieces
carry no header of their own and only reassemble under the single shared header. Script:
`gated_relay_test/slice_headerless.py`. **Holds at scale (2026-12-17):** 20/60/180/600 s recordings sliced into 5/15/43/117 headerless pieces — every one reassembled **byte-identical** to the original. No drift at any length: these are packets, they come out the same or they don't, and they come out the same. (Duration/size are metadata we author — not a constraint.) (Beats the standalone-file tag team, which lost ~130 ms, because
there is only ever one header and the payload is never interrupted.)

### FULL LIVE TEST PASSED (2026-12-17) — `gated_relay_test/live_test.js`

The live pipeline, not a finished file: ONE continuous `MediaRecorder` on the playing master, never
stopped, 1 s timeslices → **20 live headerless chunks**. A middle chunk **alone** is undecodable
(`EBML header parsing failed`). Reassembled (header-chunk + raw chunks, in order) and served as a
**plain continuous stream** (no MSE), measured vs master: **0→19 in order, 0 silence, 0 off — zero
drift.** This is the end-to-end non-traditional design proven in the live case, and it works precisely
where the MSE version broke: we reassemble into one continuous stream ourselves instead of feeding
chunks to MSE. (Still separate from, and not a fix for, the real-box total-audio-failure.)

## Test harness (reproducible)

`Magic Cabinet/gated_relay_test/` — builds the fingerprinted master, runs the control split, the real
two-recorder tag team, and the sender tag team, and measures each output against the master with
`measure.py` (per-window dominant tone → which original second it maps to → gap/overlap/drift as
numbers). Re-run any stage to reproduce the table above.
