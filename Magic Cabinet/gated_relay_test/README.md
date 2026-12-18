# Gated-relay test harness

Measures a tag-team record→reassemble→send loop against a fingerprinted master. Sandbox tools: ffmpeg,
python3+numpy, node+playwright (headless Chromium).

1. **Build the master** (20 s; audio steps 500→2400 Hz, 1 tone/second; video has burned-in timecode):
   see the ffmpeg line at the top of `../GATED_RELAY.md` history, or regenerate any stepped-tone webm.
2. **Measure anything:** `python3 measure.py <file.webm>` → per-window dominant tone, which original
   second it maps to, silence, and alignment (mapped second == floor(t)). A clean master reads 0→19,
   0 off.
3. **Real recorders:** `node tag_record.js` (serves the dir, plays master in headless Chromium, two
   `MediaRecorder`s tag-team 4×5 s via `captureStream`, writes r0..r3.webm + reports handoff gaps).
4. **Senders:** `node send_record.js` (two `<video>` A/B gain-swap through r0..r3, captures the
   composite audio to output_final.webm). Then `python3 measure.py output_final.webm`.

`cap.html`/`tag.html`/`send.html` are the pages the node scripts drive. Ports 8861-8863.
