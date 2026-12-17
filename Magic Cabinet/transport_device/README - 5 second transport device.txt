5-SECOND TRANSPORT DEVICE   (record, ship, replay)   first rung, video only

WHAT IT IS
  Proves the record-and-forward idea at the smallest scale: record 5-second
  chunks on the VM, serve them over the LAN, and replay them back-to-back in a
  plain browser on the Win10 box. No streaming stack, no RDP for the video.
  Latency does not matter here; smoothness does.

WHAT IS ALREADY PROVEN (in the lab, with a known test clip)
  1. ffmpeg cuts a source into independently-playable 5-second MP4s, with the
     video and audio muxed into one stream, so A/V sync is built in.
  2. the server lists the chunks and serves them.
  3. the player plays them in order, looping, zero errors, pre-loading the next
     chunk while the current one plays so the seam is hidden.
  The one piece only you can run is the live Windows screen capture below.

ON THE VM  (the internet-facing disposable machine)
  Needs, one time: ffmpeg.exe (from ffmpeg.org, a static build) on PATH or in
  this folder, and Python 3.

  1. Play the video you want in the VM's browser, with HARDWARE ACCELERATION
     OFF (Edge or Chrome: Settings, System, turn "Use graphics acceleration"
     OFF, then restart the browser). gdigrab cannot see a hardware-accelerated
     video.
  2. Double-click  "Record 5s chunks on the VM.bat"
     Records 20 seconds of this screen into four 5-second chunks in the chunks
     folder.
  3. Double-click  "Start the transport server.bat"
     Serves on port 8822. Note the VM's IP address (run  ipconfig ).

ON THE WIN10 BOX
  4. Open a browser to  http://THE-VM-IP:8822/  and click  Start.
     The 20 seconds should play through smoothly, in order, and loop.

IF IT IS GOLDEN
  The next rung is a one-line change: add the VM's system audio to the recorder
  and record continuously instead of a fixed 20 seconds. Then it is the real
  thing.
