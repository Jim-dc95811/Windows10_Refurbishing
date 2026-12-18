BROWSER RECORDER v6  -  CONTINUOUS FEED
(record a tab as a stream of short segments, then watch it live on another machine)

HOW IT WORKS
  The recorder records the tab in short pieces ("segments"), each a complete .webm.
  The viewer plays them back-to-back as one continuous feed, staying one segment
  behind live. Longer segments = fewer tiny hitches at the joins, at the cost of a
  little more lag. You pick the segment length on the recorder page.

TWO STEPS, TWO .bat FILES:

  1 - Record a tab.bat
      Opens the recorder at http://localhost:8823/ on THIS machine (the VM).
      Set the segment length (default 30s), click Record a tab, pick the video's
      tab + "Share tab audio", Share. Each segment saves into the "recordings"
      folder on its own. Leave the window open while recording.

  2 - Serve to another machine.bat
      Serves the continuous player to OTHER machines on the LAN. It prints the
      address (http://<this-box-IP>:8824/). If Windows Firewall prompts the first
      time, click Allow.

ON THE OTHER MACHINE (e.g. the Win10 box that RDPs into this one):
  Open a browser to the printed address, click "Start watching". It plays the feed
  continuously, pulling each new segment over the LAN as it lands.

NOTES
  - The other machine must be able to reach this box's IP (the same way RDP does).
  - Tune the segment length up until any hitch at the joins is rare enough to ignore.
  - The "recordings" folder keeps every segment. Delete its contents between sessions
    if you want a clean start (old segments would play first, oldest to newest).
  - If python is not found, the .bat falls back to  py  automatically.
