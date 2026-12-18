# Handoff rig results

**2026-12-17 (sandbox, headless Chromium).** Known input: 6 segments × 3 s, tones 300/400/500/600/700/800 Hz. Measured the OUTPUT of the two-player relay (one AnalyserNode on both players).

| lead | tone sequence | longest silent run | overlap | verdict |
|------|---------------|--------------------|---------|---------|
| 0 ms   | 300,400,500,600,700,800 ✓ | ~60 ms | 0 | SEAMLESS |
| 150 ms | 300,400,500,600,700,800 ✓ | ~60 ms | 0 | SEAMLESS |
| 300 ms | 300,400,500,600,700,800 ✓ | ~60 ms | 0 | SEAMLESS |

**Read:** at every timing the output reproduced the input tone-for-tone, in order, with no seam gap and no two-tone overlap. The single ~60 ms silent sample is the startup transient (first analyser tick before audio reaches the first tone), not a seam — it is identical at lead=0, so the gain-swap itself cost nothing measurable. The mechanism (two `<video>`, gain-swap at the seam, **no MSE, no reassembly**) is structurally sound.

**Honest caveat:** this is a SANDBOX pass. v7 (MSE) also passed the sandbox and then broke on Jim's real VM→Win10 — so a sandbox pass is necessary, not sufficient. What this proves is that the two-player relay carries a continuous changing signal across seams with zero reassembly, which is the whole reason it should beat MSE. The real proof is Jim's machine: broadcaster emits sequential ~3-min files, two players A/B-roll them, watch/listen across a boundary.

**Why lead>0 didn't help here:** the sandbox play() resume was fast enough that lead=0 already showed no gap. On slower/real hardware a seam gap may appear at lead=0; that is exactly what the lead knob buys back (start the idle player early so the swap is instant, at the cost of skipping ~lead ms of content). Keep the knob for the real run.
