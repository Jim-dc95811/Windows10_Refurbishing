import http.server, socketserver, os

# TWO-PLAYER SEAMLESS HANDOFF test rig (Jim's A/B-roll concept).
# Serves 6 known distinct-tone segment files (seg_0..5 = 300..800 Hz, 3s each) + a page that
# plays them with two <video> players, handing off at each seam. ?lead=<ms> starts the idle
# player early (silent) before the seam so the gain-swap is instant; 0 = swap-at-seam (gap test).
# Measure the OUTPUT (one AnalyserNode fed by BOTH players) -> output must reproduce the input.
PORT = 8840
HERE = os.path.dirname(os.path.abspath(__file__))
SEGS = [f"/seg_{i}.webm" for i in range(6)]

PAGE = ("""<!doctype html><meta charset=utf-8><title>Handoff Test</title>
<body style="margin:0;background:#000">
<video id=a playsinline style="width:49%"></video><video id=b playsinline style="width:49%"></video>
<script>
const SEGS=""" + str(SEGS).replace("'", '"') + """;
const qs=new URLSearchParams(location.search); const LEAD=parseInt(qs.get('lead')||'0');
const A=document.getElementById('a'), B=document.getElementById('b'), P=[A,B];
let ac,an,gain=[],meas=[],t0=0,live=0,nextSeg=1,armed=false;
window.__done=false; window.__meas=()=>meas; window.__lead=LEAD;
function setupAudio(){
  ac=new (window.AudioContext||window.webkitAudioContext)(); if(ac.resume)ac.resume();
  an=ac.createAnalyser(); an.fftSize=16384;
  P.forEach((v,i)=>{ const s=ac.createMediaElementSource(v); const g=ac.createGain();
    g.gain.value=(i===0?1:0); s.connect(g); g.connect(an); gain[i]=g; });
  an.connect(ac.destination);
  const buf=new Float32Array(an.frequencyBinCount), binHz=ac.sampleRate/an.fftSize; t0=performance.now();
  setInterval(()=>{ an.getFloatFrequencyData(buf); let mi=1,mv=-Infinity;
    for(let i=1;i<buf.length;i++) if(buf[i]>mv){mv=buf[i];mi=i;}
    meas.push({t:+((performance.now()-t0)/1000).toFixed(3), hz:Math.round(mi*binHz), db:+mv.toFixed(1)}); },60);
}
function armSeam(){ armed=false; const lv=P[live];
  (function check(){
    if(!lv.duration){ return requestAnimationFrame(check); }
    const remain=(lv.duration-lv.currentTime)*1000;
    if(!armed && remain<=LEAD){ armed=true; const id=P[live^1]; try{id.currentTime=0;}catch(e){} id.play().catch(()=>{}); }
    if(remain<=20){ return doSwap(); }
    requestAnimationFrame(check);
  })();
}
function doSwap(){ const old=live, nw=live^1;
  gain[nw].gain.value=1; gain[old].gain.value=0;
  if(LEAD<=0){ try{P[nw].currentTime=0;}catch(e){} P[nw].play().catch(()=>{}); }
  live=nw; const seg=nextSeg+1; const o=P[old]; o.pause();
  if(seg<SEGS.length){ o.src=SEGS[seg]; o.load(); }
  nextSeg++;
  if(nextSeg<SEGS.length){ armSeam(); }
  else { P[live].addEventListener('ended',()=>{ window.__done=true; },{once:true}); }
}
function start(){ setupAudio(); A.src=SEGS[0]; B.src=SEGS[1]; A.load(); B.load();
  A.currentTime=0; A.play().then(armSeam).catch(()=>{ A.play(); armSeam(); }); }
start();
</script></body>""").encode()

class H(http.server.BaseHTTPRequestHandler):
    protocol_version="HTTP/1.1"
    def log_message(self,*a): pass
    def _send(self,b,ct):
        self.send_response(200); self.send_header("Content-Type",ct)
        self.send_header("Content-Length",str(len(b))); self.send_header("Cache-Control","no-cache"); self.end_headers()
        try: self.wfile.write(b)
        except (BrokenPipeError,ConnectionResetError): pass
    def do_GET(self):
        p=self.path.split("?")[0]
        if p in ("/","/index.html"): return self._send(PAGE,"text/html; charset=utf-8")
        if p.startswith("/seg_") and p.endswith(".webm"):
            fp=os.path.join(HERE, os.path.basename(p))
            if os.path.isfile(fp):
                with open(fp,"rb") as f: b=f.read()
                return self._send(b,"video/webm")
        self.send_response(404); self.send_header("Content-Length","0"); self.end_headers()

class S(socketserver.ThreadingTCPServer): allow_reuse_address=True; daemon_threads=True
if __name__=="__main__":
    with S(("0.0.0.0",PORT),H) as s:
        print(f"handoff test server on :{PORT}  (?lead=ms)"); s.serve_forever()
