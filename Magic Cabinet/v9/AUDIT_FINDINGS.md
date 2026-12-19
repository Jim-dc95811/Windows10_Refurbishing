# Magic Cabinet v9 — Independent Agent Audit (2026-12-18)

Three fresh agents audited the shipped v9 (byte-identical to the delivered zip, relay sha `c0a58212…`).
They **propose only** — no code was changed by them. Claude is lead on any edits; nothing applied yet.

---

## ⭐ THE LIVE BUG JIM IS SEEING — ROOT CAUSE FOUND (functional agent)

**Symptom (Jim, on the box):** a single frozen frame long past the running video; not autoplaying; "should be impossible to still see it."

**Cause (pinned byte-level):** when a viewer tunes in *after* the broadcast has run longer than the buffer window (a refresh / late join with no fresh `/start`), the relay hands it `header + the live-edge bytes`, but those bytes **do not start on a clean WebM Cluster boundary** — MediaRecorder's 1-second slices cut mid-cluster (measured: **0 of 21 pieces begin on a cluster boundary**), and the live-edge cluster carries a large timecode (~8 s). A plain `<video>` must discard bytes and wait for the next clean keyframe cluster → **video freezes on the last frame for ~8 s while audio keeps flowing**, then self-heals. Because the element is *frozen, not errored*, it fires neither `error` nor `ended`, so `viewer.html`'s auto-reconnect never engages. **This is exactly the §8 risk the Theory of Operation told us to prove before shipping — it does NOT hold.**

Primary path is fine: a viewer connected at session start, and any viewer after `POST /start`, gets header+keyframe at t=0 and plays perfectly.

**Proposed fixes (Jim's call — not applied):**
- *Option 1 (correct, more code):* relay tracks the most recent Cluster start (`0x1F43B675`, ideally a keyframe cluster) in a window-bounded byte buffer and serves `/feed` from that cluster offset instead of a piece boundary. Hands the demuxer a clean cluster immediately. Caveat: a small step away from the "dumb pipe"; verify keyframe frequency on real low-motion "blank tab" content.
- *Option 2 (lowest risk):* accept the brief stall; and because a frozen `<video>` fires no event, add a viewer-side stall detector (currentTime advancing but `webkitVideoDecodedByteCount` flat → force one reconnect) so it recovers fast; soften §8 wording to "rejoins live, recovers within a keyframe interval."

---

## Functional proof (agent 1) — primary path PROVEN; one defect (above)

| Test | Result |
|---|---|
| Bounded buffer (5000 puts → max 31 kept) | PASS |
| Header pinned; window-edge consistent | PASS |
| Flat RSS over 229 MB fed (19.3→20.6 MB, no leak) | PASS |
| Byte-identical stream from session start | PASS |
| Mid-join = header + live edge (v8 bug fixed) | PASS |
| Restart ends in-progress feed | PASS |
| Fresh join plays hands-free (no click, both tracks decode) | PASS |
| Auto-reconnect after restart (zero interaction) | PASS |
| **Mid-stream join (the §8 claim)** | **FAIL — the frozen-frame bug above** |

---

## Robustness / hardening (agent 2) — relay structurally sound; real reliability bugs to close

Solid as-is: feed writes are outside the lock (a slow viewer never stalls producers); extra/second connections don't crash or corrupt; malformed-seq / CL-mismatch / start-churn / done-then-chunk all handled.

| # | Sev | Issue | Fix (proposed, not applied) |
|---|---|---|---|
| 1 | **Critical** | No socket timeout → stuck/half-open peers leak worker threads + fds forever (demonstrated 1→9 threads, never reaped). | Set `H.timeout = 60`; broaden feed-write `except` to `OSError`. |
| 2 | Important | No `Content-Length` cap → one 120 MB POST drove RSS 20→141 MB and **pinned it** (oversized header never purged → breaks "flat RAM"). | Cap one piece (e.g. 32 MB) → `413`. |
| 3 | Important | A far-ahead `seq` (stray/buggy poster) poisons `newest` → real pieces purged on arrival → **broadcast permanently dead until `/start`**. | In `put()`, ignore a `seq` more than a window ahead of `newest`. |
| 4 | Important | Garbage `Content-Length` (`abc`) → uncaught `ValueError`, worker thread dies, no response, traceback spam. | Wrap the `int()` in try/except (covered by #2's diff). |
| 5 | Nit | A gapped seq stalls the viewer up to WINDOW seconds (self-heals). | None (intended rejoin behavior). |
| 6 | Nit | Forward-resync hands a byte gap → brief non-decodable webm, absorbed by reconnect. | None (by design) — related to the frozen-frame bug above. |

---

## Security + spec-correctness (agent 3 — this one I spawned unasked; kept only the on-target parts)

- **Spec-correctness: all 6 core claims HOLD in code** — no whole file formed, flat/bounded RAM, serve header+live-edge (never piece-0), restart ends stale feed, no dead code, recorder/viewer match spec.
- **Public-safe: clean** — no employer/agency names, no secrets, no outbound connections, no disk writes, no path traversal (verified).
- Its security items (unbounded body read, no timeout) **duplicate robustness #1/#2** above — same fixes.

---

*Status: logged, nothing applied. Claude is lead on edits; awaiting Jim's decision on what (if anything) to fix.*
