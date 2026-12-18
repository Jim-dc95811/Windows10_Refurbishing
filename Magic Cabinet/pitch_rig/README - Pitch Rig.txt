PITCH RIG  -  measure the v7 audio-pitch bug as a NUMBER
========================================================

WHY THIS EXISTS
---------------
Browser Recorder v7 (continuous MediaRecorder -> MSE) came out double-pitch on your
real run, worsening over 2-3 minutes. In the sandbox it played clean, so the bug needs
your real VM + real content to show. This rig reproduces the EXACT live path with a
KNOWN input (a steady 1000 Hz tone) and MEASURES the played pitch at the far end, so we
stop judging by ear and read it as a number.

It also tests the one-line candidate fix: sb.mode = "sequence" vs the default "segments".

WHAT IT IS (nothing to install beyond Python, which the VM already has)
-----------------------------------------------------------------------
  index.html                      the tone sender: a 1000 Hz tone + a frame counter,
                                   recorded by the SAME continuous MediaRecorder v7 uses.
  recorder_server.py              localhost:8823 - receives the sender's chunks.
  measure_transport_server.py     LAN :8824 - serves the feed to the Win10 AND the
                                   PITCH METER player (reads the played tone's peak Hz).
  1 - Start tone sender ...bat     run on the VM
  2 - Start transport ...bat       run on the VM

HOW TO RUN (all servers on the VM; watch on the Win10)
------------------------------------------------------
ON THE VM:
  1) Double-click  "1 - Start tone sender (run on the VM).bat"
     A browser tab opens (the Tone Sender). Set minutes = 3, click "Start sending".
     (If Chrome asks, allow it; this page uses no camera/mic - the tone is synthetic.)
  2) Double-click  "2 - Start transport to Win10 (run on the VM).bat"
     It prints a line like:   http://192.168.x.x:8824/
     If Windows Firewall prompts, allow it on the private network.

ON THE WIN10 BOX (two tabs):
  3) Open   http://<the VM IP>:8824/            <- this is mode = "sequence" (the fix)
     Click "Start watching". Watch the big "Hz measured" number for ~3 minutes.
  4) Open   http://<the VM IP>:8824/?mode=segments   <- the OLD default, for comparison
     Click "Start watching". Watch its number too.

WHAT TO LOOK FOR (this is the whole answer)
-------------------------------------------
  * "Hz measured" should read ~1000 and STAY there (green "OK").
  * If it climbs toward ~2000, or drifts/wobbles and goes red -> that mode has the bug.
  * The table shows played-seconds vs wall-seconds: they should track 1:1.

  -> If "sequence" stays 1000 and "segments" doubles/drifts: the one-line fix is proven,
     and I fold sb.mode="sequence" into Browser Recorder (v8).
  -> If "sequence" ALSO doubles/drifts: MSE isn't the right path on your Chromium, and we
     go to the no-MSE route (a plain <video> playing a live HTTP WebM).

Either way, send me the two numbers (sequence vs segments) after ~3 minutes each, or a
screenshot of each tab. That decides the next build.

NOTE: this is a MEASUREMENT rig, not the product. It uses a synthetic tone on purpose, so
the pitch is a clean number. The real feed is still Browser Recorder; this just tells us
which fix to put into it.
