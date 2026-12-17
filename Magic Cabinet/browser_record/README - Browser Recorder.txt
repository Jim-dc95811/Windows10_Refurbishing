BROWSER RECORDER v4   (record a tab, replay here, then serve it to another machine)

TWO STEPS, TWO .bat FILES (use them in order):

  1 - Record a tab.bat
      Opens the recorder at http://localhost:8823/ on THIS machine. Record a
      browser tab (video + its sound) -> it saves a .webm in the "recordings"
      folder and gives you a "play it back" link (plays here = rungs 1 and 2).

  2 - Serve to another machine.bat
      Serves everything in the "recordings" folder to OTHER machines on the LAN.
      It prints the address to open (http://<this-box-IP>:8824/). If Windows
      Firewall prompts the first time, click Allow.

RUNG 3 (play it on a DIFFERENT machine):
  a. Record something with step 1 (if you haven't already).
  b. Double-click  "2 - Serve to another machine.bat"  and note the address it prints.
  c. On the OTHER machine (e.g. the Win10 box that RDPs into this one), open a
     browser to that address. It lists your recordings and plays the newest,
     pulled over the LAN and buffered.

Notes: the other machine must be able to reach this box's IP (the same way RDP
does). If python is not found, the .bat falls back to  py  automatically.
