BROWSER RECORDER v2   (rung 1+2: record a browser tab, saved on the box, play it back)

WHAT CHANGED FROM v1
  v1 let the browser "download" the file, which wrote a 0-byte file on the Z:
  share. v2 sends the recording to the little local server, which writes the real
  bytes to disk and reports the actual size back. The file lands in the
  "recordings" folder next to this program, and you get a "play it back" link.
  (Tested end to end here: record -> save -> read back -> it decodes.)

RUN IT  (on the VM, in Edge or Chrome)
  1. Open the video you want in ANOTHER tab and start it playing, sound on.
  2. Double-click  "Start Browser Recorder.bat"  -- a tab opens at
     http://localhost:8823/ . (If it says python is not found, open the .bat in
     Notepad, change  python  to  py , save, run again.)
  3. Click  "Record a tab".
  4. In the share box: pick the  Chrome/Edge Tab  option, choose your video's
     tab, tick  "Share tab audio", click Share.
  5. Let it run, click  Stop . It saves automatically and shows the real size on
     disk plus a  "play it back"  link.

RUNG 1 = the saved size is real (not 0). RUNG 2 = click "play it back" and it
plays. Both on the same VM. The .webm is in the  recordings  folder.
