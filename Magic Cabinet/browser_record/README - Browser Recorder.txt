BROWSER RECORDER   (rung 1 of 4: record a browser tab to a file)

WHAT IT DOES
  Records a browser tab -- its picture AND its sound -- into one .webm video
  file. This is the browser handing us the real video it is already playing,
  instead of screen-scraping the desktop. No screen capture, no 1-fps problem.

WHY IT RUNS FROM localhost (not by double-clicking the html)
  The browser only turns its record feature on for a "secure" page. A page
  served from localhost counts as secure; a file opened straight off the disk
  may not. The .bat below serves the page from localhost so record always works.

RUN IT  (on the VM, in Edge or Chrome)
  1. Open the video you want in ANOTHER tab and start it playing, sound on.
  2. Double-click  "Start Browser Recorder.bat"  -- a browser tab opens at
     http://localhost:8823/ . (If it says python is not found, open the file in
     Notepad and change  python  to  py , save, run again.)
  3. On that page, click  "Record a tab".
  4. In the share box: pick the  Chrome/Edge Tab  option, choose your video's
     tab, tick  "Share tab audio", and click Share.
  5. Let it run a bit, then click  Stop , and choose where to save the .webm.

THAT IS RUNG 1. Next (rung 2) is just: drag that .webm into an Edge tab and
confirm it plays back. If it plays, record-and-replay on the VM is proven.
