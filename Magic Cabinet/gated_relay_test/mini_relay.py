#!/usr/bin/env python3
"""
mini_relay.py — the 4-way gated, clock-locked, deeply-buffered relay, in miniature.

ONE shared clock. Four gates: recorder A, recorder B, sender A, sender B.
The "source" is a stream of numbered samples (sample at index i has value i — the fingerprint,
like the stepped tone). A segment = SEG samples. Recorders tag-team segments on the clock; each
grabs a little OVERLAP past its window and the GATE trims it back to its exact [start,end) on the
shared clock, so a seam is never uncaptured AND never duplicated. Senders start only after PRIME
segments are banked, then pull one per tick — so after the fill transient, record and send run
phase-locked, a fixed PRIME offset apart (true synchronicity). At the end we check the broadcast
output equals the source exactly: no gap, no dupe, no drift.

Run slow to watch it:   python3 mini_relay.py            (0.5s per clock tick)
Run instant to verify:  python3 mini_relay.py --tick 0
Show the OLD gap way:    python3 mini_relay.py --gap      (hands off on a gap, loses seam samples)
"""
import sys, time

SEG   = 4      # samples per segment
NSEG  = 10     # number of segments  -> source = 0..(SEG*NSEG-1)
PRIME = 4      # bank this many segments before the senders start (fill the pump)
OVER  = 1      # recorder grabs this many samples past each edge (the overlap)
TICK  = 0.5    # wall-seconds per clock tick (super slow so you can watch)
GAP   = False  # if True, model the BROKEN handoff: recorder starts LATE by OVER, nobody covers the seam

for a in sys.argv[1:]:
    if a == "--gap": GAP = True
    elif a.startswith("--tick"): TICK = float(sys.argv[sys.argv.index(a)+1]) if a=="--tick" else float(a.split("=")[1])

N = SEG * NSEG
source = list(range(N))
buffer = {}        # segment index -> list of its samples (the primed buffer)
out = []           # the broadcast output, appended as senders pull
last_t = NSEG - 1 + PRIME   # recording ends at NSEG-1; sending ends PRIME later

def seg_window(k):
    return k*SEG, (k+1)*SEG            # exact [start, end) on the shared clock

print(f"source = 0..{N-1}   SEG={SEG}  NSEG={NSEG}  PRIME={PRIME}  "
      f"handoff={'GAP (broken)' if GAP else 'overlap+gated (fixed)'}\n")

recorded = sent = 0
for t in range(0, last_t + 1):
    line = f"clock {t:02d} |"
    # ---- RECORD gate: recorder A on even segments, B on odd ----
    if t < NSEG:
        start, end = seg_window(t)
        who = "A" if t % 2 == 0 else "B"
        if GAP:
            # broken: recorder tags in LATE -> samples [start, start+OVER) are captured by NOBODY
            gated = source[start+OVER:end]   # the seam samples are simply lost
            note = ""
        else:
            # fixed: grab OVER past each edge (overlap), then GATE trims to the exact window
            g0, g1 = max(0, start-OVER), min(N, end+OVER)
            raw = source[g0:g1]
            gated = source[start:end]        # the gate = cut to [start,end) on the shared clock
            note = f" (grabbed {raw[0]}..{raw[-1]}, gated→{gated[0]}..{gated[-1]})"
        buffer[t] = gated; recorded += 1
        line += f" REC {who} seg{t} [{start}:{end}){note}"
    else:
        line += " (recording done)       "
    # ---- SEND gate: starts after PRIME banked; sender A/B alternate, pull one segment per tick ----
    sseg = t - PRIME
    depth = recorded - sent
    if 0 <= sseg < NSEG and sseg in buffer:
        swho = "A" if sseg % 2 == 0 else "B"
        out += buffer[sseg]; sent += 1
        line += f" | buffer={depth} | SEND {swho} seg{sseg} → out[{sseg*SEG}:{sseg*SEG+SEG})"
    else:
        line += f" | buffer={depth} | " + ("(priming…)" if t < PRIME else "(draining)")
    print(line)
    if TICK: time.sleep(TICK)

# ---- verify broadcast == source, exactly ----
print()
if out == source:
    print(f"VERIFY: broadcast = 0..{out[-1]}  ==  source 0..{N-1}   → 0 gaps, 0 dupes, 0 drift.  PASS")
else:
    missing = [s for s in source if s not in out]
    dupes   = [s for s in set(out) if out.count(s) > 1]
    print(f"VERIFY: broadcast length {len(out)} vs source {N}")
    print(f"        MISSING (lost at seams): {missing}")
    print(f"        duplicated: {dupes}")
    print("        → FAIL (this is what a gap handoff does)")
