BROWSER RECORDER v3   (record a browser tab to a file, play it back -- rungs 1+2)

WHAT IT DOES
  Records a browser tab -- its picture AND its sound -- into one .webm, saved on
  the box, with a "play it back" link. The browser hands over the real video it
  is already playing; no desktop screen-capture.

HARDENING IN v3 (over v2)
  - a short / interrupted upload is now REJECTED, never saved as a good file
    (the page shows "save FAILED" and refuses to trust it);
  - the upload streams straight to disk (no holding a whole long recording in RAM);
  - the file is written to a .part and only renamed when the full byte count arrives;
  - the page double-checks the saved size matches what it sent;
  - server listens on 127.0.0.1 only; the .bat falls back to  py  automatically.

RUN IT  (on the VM, in Edge or Chrome)
  1. Open the video you want in ANOTHER tab and start it playing, sound on.
  2. Double-click  "Start Browser Recorder.bat"  -- a tab opens at
     http://localhost:8823/ .
  3. Click  "Record a tab".
  4. In the share box: pick the  Chrome/Edge Tab  option, choose your video's
     tab, tick  "Share tab audio", click Share.
  5. Let it run, click  Stop . It shows the real size saved + a  "play it back"  link.

The .webm lands in the  recordings  folder next to this program.
