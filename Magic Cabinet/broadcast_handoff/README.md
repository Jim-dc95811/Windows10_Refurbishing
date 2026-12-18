# Broadcast Handoff (path A) — the real VM→Win10 test

Smooth full-motion video + audio to the Win10 box, over the LAN, with the box as a **dumb tuner**:
it only ever plays finished `.webm` files in a plain `<video>`, never reassembles a live signal.
The broadcast side records the playing tab into sequential, independently-playable segments; the
viewer runs **two players** and hands off at each segment boundary without missing a beat.

No MSE anywhere (that's what broke before). Nothing streams during playback — heartier, and the
viewer gives an attacker no live pipe to touch.

## Run it

**On the VM:**
1. Double-click **`1 - Start broadcasting (run on the VM).bat`**.
2. The recorder page opens in your browser. Click **Start broadcasting** and, in the share picker,
   choose the **browser tab** playing your video — tick **Share tab audio**.
3. The black console window prints a few `http://<ip>:8850/view` addresses. Leave it open.

**On the Win10 box:**
4. Open one of those `http://<vm-ip>:8850/view` addresses in its browser (try each IPv4 until one
   loads). Click **▶ Tune in**. The video plays; it hands off automatically at each segment.

## Dials
- **Segment length** — add `?seg=<seconds>` to the recorder URL (default 30). Longer = fewer
  boundaries. Production would use ~180 (3 min). For a first test, 30 lets you reach a boundary fast.
- **Handoff lead** — add `?lead=<ms>` to the viewer URL (default 150). If you ever see a tiny gap at
  a boundary, raise it; it starts the next player that many ms early so the swap is instant.

## Honest note
Each segment is a *complete* recording, so the recorder stops+restarts at each boundary — that drops
a sliver (a few frames) of the SOURCE at the seam. Imperceptible at 30–180 s segments; it's the cost
of independently-playable files (and the thing that makes this robust). The on-screen handoff itself
is seamless.

## What's here
- `1 - Start broadcasting (run on the VM).bat` — the one thing to click.
- `System Files/broadcast_server.py` — the server (ports: 8850).
- `System Files/recorder.html` — VM side (records + POSTs segments).
- `System Files/view.html` — Win10 side (two-player A/B-roll).
*(The repo also holds `rig_live.js` + `seg_*.webm` test fixtures — bench only, not needed to run.)*
