5-SECOND TRANSPORT DEVICE   (record, ship, replay)   now WITH SOUND

WHAT IT IS
  Record 5-second chunks of the VM screen (video AND audio), serve them over the
  LAN, and replay them back-to-back in a plain browser on the Win10 box. No
  streaming stack, no RDP for the video. Latency does not matter; smoothness does.
  Audio and video are recorded into ONE muxed stream, so lip-sync is built in.

ON THE VM  (the internet-facing disposable machine)
  Needs, one time: ffmpeg.exe (you have it) and Python 3.
  The audio device is "virtual-audio-capturer" (the system-sound loopback from the
  screen-capture-recorder you already have installed). It captures whatever is
  playing out of the VM.

  1. Play the video you want in the VM's browser, with SOUND ON and HARDWARE
     ACCELERATION OFF (Edge or Chrome: Settings, System, turn "Use graphics
     acceleration" OFF, then restart the browser). gdigrab cannot see a
     hardware-accelerated video.
  2. Double-click  "Record 5s chunks on the VM.bat"
     Records 20 seconds of this screen, with its sound, into four 5-second chunks.
  3. Double-click  "Start the transport server.bat"
     Serves on port 8822. Note the VM's IP address (run  ipconfig ).

ON THE WIN10 BOX
  4. Open a browser to  http://THE-VM-IP:8822/  and click  Start.
     The 20 seconds should play through with sound, in order, and loop.

CHECK
  - Is the sound there, and does it line up with the picture (lip-sync)?
  - Does it still play smoothly, in order, and loop?

IF IT IS GOLDEN
  The next step is to record CONTINUOUSLY instead of a fixed 20 seconds (so it
  keeps feeding), which is a small change to the recorder.
