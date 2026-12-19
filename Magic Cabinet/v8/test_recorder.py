import subprocess, time, threading, urllib.request, os, sys, signal, json

SRV="/home/claude/magic_cabinet_v8/System Files/relay_server.py"
PORT=8832
env=dict(os.environ, MC_PORT=str(PORT), MC_PRIME="3", MC_HOLD="1")
proc=subprocess.Popen([sys.executable,SRV],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(1.0)
base=f"http://127.0.0.1:{PORT}"
received=bytearray()
def consume():
    try:
        r=urllib.request.urlopen(base+"/feed",timeout=60)
        while True:
            b=r.read(65536)
            if not b: break
            received.extend(b)
    except Exception as e:
        print("consumer err:",e)

JS = r"""
async (ms) => {
  function pick(){ for(const m of ['video/webm;codecs=vp8,opus','video/webm;codecs=vp9,opus','video/webm']){ if(MediaRecorder.isTypeSupported(m)) return m; } return ''; }
  const cv=document.createElement('canvas'); cv.width=320; cv.height=180; const g=cv.getContext('2d'); let f=0;
  (function d(){ g.fillStyle='#'+((f*7)%360).toString(16).padStart(3,'0'); g.fillRect(0,0,320,180); g.fillStyle='#fff'; g.font='24px monospace'; g.fillText('F '+f,10,100); f++; requestAnimationFrame(d); })();
  const vt=cv.captureStream(30).getVideoTracks()[0];
  const ac=new (window.AudioContext||window.webkitAudioContext)();
  const osc=ac.createOscillator(); osc.frequency.value=440; const dst=ac.createMediaStreamDestination(); osc.connect(dst); osc.start();
  const at=dst.stream.getAudioTracks()[0];
  const stream=new MediaStream([vt,at]);
  const mime=pick();
  await fetch('/start',{method:'POST'});
  let n=0, snd=Promise.resolve();
  const rec=new MediaRecorder(stream, mime?{mimeType:mime}:undefined);
  rec.ondataavailable=e=>{ if(e.data&&e.data.size){ const k=n++; snd=snd.then(()=>fetch('/chunk?seq='+k,{method:'POST',body:e.data})); } };
  const done=new Promise(res=>{ rec.onstop=async()=>{ await snd; await fetch('/done',{method:'POST'}); res(n); }; });
  rec.start(1000);                 // ONE continuous recorder, 1s timeslice
  await new Promise(r=>setTimeout(r,ms));
  rec.stop(); stream.getTracks().forEach(t=>t.stop());
  return await done;
}
"""

from playwright.sync_api import sync_playwright
pieces=None
with sync_playwright() as p:
    br=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    pg=br.new_page()
    pg.goto(base+"/record")
    t=threading.Thread(target=consume,daemon=True); t.start()
    time.sleep(0.3)
    pieces=pg.evaluate(JS, 8000)      # record ~8s of real MediaRecorder av
    t.join(timeout=30)
    br.close()

proc.send_signal(signal.SIGTERM); proc.wait()
open("/home/claude/mc_v8_test/received_rec.webm","wb").write(bytes(received))
print("pieces sliced & sent (real MediaRecorder):", pieces)
print("received bytes:", len(received))
