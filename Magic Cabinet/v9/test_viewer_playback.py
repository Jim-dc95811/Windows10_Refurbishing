#!/usr/bin/env python3
# Real-browser end-to-end: a genuine MediaRecorder (canvas + tone) feeds the relay, and the
# shipped viewer.html plays it with NO click, launched with the autoplay flag. Proves the full
# encode -> relay -> plain <video> path and the hands-free autoplay flag together.
import os, sys, time, subprocess, pathlib
from playwright.sync_api import sync_playwright

V9 = pathlib.Path(__file__).resolve().parent
PORT = 8832
env = dict(os.environ, MC_PORT=str(PORT))
srv = subprocess.Popen([sys.executable, str(V9 / "System Files" / "relay_server.py")],
                       env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.0)
base = f"http://127.0.0.1:{PORT}"
ok = True
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=[
            "--autoplay-policy=no-user-gesture-required",
            "--use-fake-ui-for-media-stream", "--use-fake-device-for-media-stream"])
        # producer: same-origin page runs a real MediaRecorder off a canvas+tone and POSTs pieces
        prod = b.new_page(); prod.goto(base + "/record")
        prod.evaluate("""(async () => {
            await fetch('/start', {method:'POST'});
            const cv = document.createElement('canvas'); cv.width=320; cv.height=180;
            const g = cv.getContext('2d'); let f=0;
            (function draw(){ g.fillStyle='#'+((f*9)%360).toString(16).padStart(3,'0');
              g.fillRect(0,0,320,180); g.fillStyle='#fff'; g.font='26px monospace';
              g.fillText('F '+f, 16, 100); f++; requestAnimationFrame(draw); })();
            const vs = cv.captureStream(30);
            const ac = new AudioContext(); const osc = ac.createOscillator();
            const dst = ac.createMediaStreamDestination(); osc.connect(dst); osc.start();
            const st = new MediaStream([...vs.getVideoTracks(), ...dst.stream.getAudioTracks()]);
            let m=''; for (const c of ['video/webm;codecs=vp8,opus','video/webm'])
              if (MediaRecorder.isTypeSupported(c)) { m=c; break; }
            let seq=0, snd=Promise.resolve();
            const r = new MediaRecorder(st, m?{mimeType:m}:undefined);
            r.ondataavailable = e => { if (e.data && e.data.size){ const k=seq++;
              snd = snd.then(()=>fetch('/chunk?seq='+k,{method:'POST',body:e.data})); } };
            window.__seq = () => seq;
            r.start(500);
        })()""")
        time.sleep(3.0)                      # let a few pieces build
        sent = prod.evaluate("window.__seq ? window.__seq() : 0")
        # viewer: the SHIPPED viewer.html, auto-connects, no click
        view = b.new_page(); view.goto(base + "/")
        time.sleep(5.0)                      # let it connect + play
        st = view.evaluate("""(() => { const v=document.getElementById('v');
            return {ct:v.currentTime, rs:v.readyState, err:v.error?v.error.code:null,
                    w:v.videoWidth, h:v.videoHeight, paused:v.paused}; })()""")
        print("pieces sent by recorder:", sent)
        print("viewer state:", st)
        def c(name, cond):
            global ok
            print(("PASS " if cond else "FAIL ") + name); ok = ok and cond
        c("recorder produced pieces", sent and sent >= 2)
        c("viewer has no decode error", st["err"] is None)
        c("viewer has video dimensions (decoded)", st["w"] > 0 and st["h"] > 0)
        c("viewer is playing hands-free (currentTime advanced)", st["ct"] > 0 and not st["paused"])
        b.close()
finally:
    srv.terminate()
print("\n" + ("ALL PASS" if ok else "SOME FAILED"))
sys.exit(0 if ok else 1)
