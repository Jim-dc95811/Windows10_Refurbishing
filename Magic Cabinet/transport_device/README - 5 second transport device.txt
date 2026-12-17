5-SECOND TRANSPORT DEVICE  (record -> ship -> replay)  -- first rung, video only

WHAT IT IS
  Proves the record-and-forward idea at the smallest scale: record 5-second
  chunks on the VM, serve them over the LAN, and replay them back-to-back in a
  plain browser on the Win10 box, from a buffered native <video> player.
  No streaming stack, no RDP for the video -- just ffmpeg + a tiny server + the
  browser's own player. Latency does not matter; smoothness does.

WHAT IS ALREADY PROVEN (in the lab, with a known test clip)
  - ffmpeg chunks a source into independently-playable 5s MP4s (video+audio
    muxed into one stream, so A/V sync is built in -- nothing to maintain).
  - the server lists the chunks and serves them (range-capable).
  - the player plays them IN ORDER, looping, zero errors, with the next chunk
    pre-loaded while the current one plays so the seam is hidden.
  The ONE piece only you can run is the live Windows screen capture below.

ON THE VM  (the internet-facing disposable machine)
  Needs, one time: ffmpeg.exe (ffmpeg.org, a static build) on PATH or in this
  folder, and Python 3.
  1) Play the video you want in the VM's browser, with HARDWARE ACCELERATION
     OFF (Edge/Chrome: Settings > System > "Use graphics acceleration" OFF,
     then restart it). gdigrab can't see a hardware-accelerated video.
  2) Double-click  "Record 5s chunks on the VM.bat"   -> records 20s = four
     5s chunks into the chunks\ folder.
  3) Double-click  "Start the transport server.bat"    -> serves on port 8822.
     Note the VM's IP (run ipconfig).

ON THE WIN10 BOX
  4) Open a browser to  http://<VM-IP>:8822/  and click  > Start.
     You should see the 20 seconds play through smoothly, in order, and loop.

IF IT'S GOLDEN
  Next rung is a one-line change: add the VM's system audio to the recorder
  ( -f dshow -i audio="<device>" , drop the -an ), and continuous recording
  ( remove -t 20 , add -segment_wrap ). Then it's the real thing.
