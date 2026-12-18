BROWSER RECORDER v7  -  CONTINUOUS FEED (gapless audio + video)
(record a tab as one continuous stream; the viewer stitches it into a single timeline)

WHAT CHANGED FROM v6
  v6 recorded in separate segments and the viewer swapped between them -- which split
  audio from video at every join (audio drop + brief double-speed). v7 records ONE
  continuous stream, sent in ~1-second chunks, and the viewer stitches them into a
  SINGLE video timeline with MSE. Audio and video stay locked to one clock, so there
  is no join to hear. No segment-length dial -- it is automatic.

TWO STEPS, TWO .bat FILES:

  1 - Record a tab.bat
      Opens the recorder at http://localhost:8823/ on THIS machine (the VM).
      Click Record a tab, pick the video's tab + "Share tab audio", Share.
      Leave the window open while recording.

  2 - Serve to another machine.bat
      Serves the continuous feed to OTHER machines on the LAN. It prints the address
      (http://<this-box-IP>:8824/). If Windows Firewall prompts the first time, Allow.

ON THE OTHER MACHINE (e.g. the Win10 box that RDPs into this one):
  Open the printed address, click "Start watching". The feed plays continuously, a few
  seconds behind live (that small lag is the buffer that keeps it smooth).

NOTES
  - The other machine must be able to reach this box's IP (the same way RDP does).
  - A few-second start delay is normal -- it banks a buffer before playing.
  - DRM video (Netflix/Disney+) still captures black by any method; not fixable.
  - If python is not found, the .bat falls back to  py  automatically.
