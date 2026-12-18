import http.server, socketserver, os, json, socket, urllib.parse

# Pitch Rig transport + MEASURE PLAYER.
# Serves the ordered chunks (chunk 0 = webm init, 1..N = clusters) to the other machine,
# and a player that stitches them into ONE MSE timeline (like v7) BUT:
#   - sets sb.mode from ?mode=sequence|segments   (default sequence = the candidate fix)
#   - taps the PLAYED audio with a WebAudio AnalyserNode and reads the tone's peak frequency
#     as a NUMBER over time, alongside played-time vs wall-clock and buffered.end.
# So "is the audio at the right pitch" becomes a measured number, not a judgement by ear.
PORT = 8824
HOST = "0.0.0.0"
ROOT = os.path.dirname(os.path.abspath(__file__))
CH   = os.path.join(ROOT, "chunks")
os.makedirs(CH, exist_ok=True)

def chunk_path(n): return os.path.join(CH, f"chunk-{int(n):08d}.webm")
def contiguous_count():
    n = 0
    while os.path.isfile(chunk_path(n)): n += 1
    return n

PAGE = r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Pitch Meter</title>
<style>
 html,body{margin:0;background:#0b0f14;color:#e7eef7;font:15px/1.5 system-ui,Segoe UI,sans-serif}
 #wrap{max-width:1000px;margin:0 auto;padding:16px}
 h1{font-size:17px;margin:0 0 6px} .sub{color:#8aa0bd}
 #stage{position:relative;width:100%;aspect-ratio:16/9;max-height:52vh;background:#000;border:1px solid #26344a;border-radius:10px;overflow:hidden}
 #v{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#000}
 #overlay{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;
          text-align:center;cursor:pointer;background:rgba(7,11,16,.72)}
 #overlay b{font-size:24px} #overlay small{color:#9fb4d1;margin-top:6px}
 #big{font-size:40px;font-weight:700;font-variant-numeric:tabular-nums;margin:14px 0 2px}
 #big small{font-size:16px;color:#8aa0bd;font-weight:400}
 #status{color:#9fb4d1;margin:4px 2px;font-variant-numeric:tabular-nums}
 #status b{color:#e7eef7}
 table{width:100%;border-collapse:collapse;margin-top:10px;font-variant-numeric:tabular-nums}
 th,td{border-bottom:1px solid #1f2b3d;padding:4px 8px;text-align:right;font-size:13px}
 th:first-child,td:first-child{text-align:left}
 .ok{color:#39ff9a} .bad{color:#ff6b6b}
</style></head><body><div id="wrap">
<h1>Pitch Meter <span class="sub" id="modelabel"></span></h1>
<div id="stage">
  <video id="v" playsinline></video>
  <div id="overlay"><b>&#9654; Start watching</b><small>click to begin &amp; measure (enables sound)</small></div>
</div>
<div id="big">&mdash; <small>Hz measured</small></div>
<div id="status">connecting...</div>
<table id="tbl"><thead><tr><th>wall s</th><th>played s</th><th>buffered s</th><th>peak Hz</th></tr></thead><tbody></tbody></table>
<script>
const MODE = (new URLSearchParams(location.search).get('mode') || 'sequence');
const EXPECT = parseInt(new URLSearchParams(location.search).get('tone') || '1000', 10);
document.getElementById('modelabel').textContent = '\u00b7 SourceBuffer mode = "' + MODE + '"  \u00b7 expecting ' + EXPECT + ' Hz';
const v=document.getElementById('v'), overlay=document.getElementById('overlay'),
      statusEl=document.getElementById('status'), bigEl=document.getElementById('big'),
      tb=document.querySelector('#tbl tbody');
const START_AHEAD=3.0, KEEP_BEHIND=30.0;
let ms, sb, mime='', nextIdx=0, queue=[], ready=false, playing=false, ended=false;
let ac, analyser, srcNode, meas=[], playStart=0;
function setStatus(t){ statusEl.innerHTML=t; }
function sleep(ms){ return new Promise(r=>setTimeout(r,ms)); }

async function init(){
  while(true){ const r=await fetch('/mime',{cache:'no-store'}); if(r.ok){ mime=(await r.text()).trim(); break; }
    setStatus('waiting for the sender to start...'); await sleep(500); }
  if(!('MediaSource' in window) || !MediaSource.isTypeSupported(mime)){ setStatus('this browser cannot play '+mime+' via MSE'); return; }
  ms=new MediaSource(); v.src=URL.createObjectURL(ms);
  ms.addEventListener('sourceopen', onOpen, {once:true});
}
function onOpen(){
  sb=ms.addSourceBuffer(mime);
  try{ sb.mode = MODE; }catch(e){ setStatus('mode "'+MODE+'" rejected: '+e); }
  sb.addEventListener('updateend', pump);
  fetchLoop(); setInterval(evict, 4000);
}
function pump(){ if(!sb||sb.updating) return; if(queue.length){ try{ sb.appendBuffer(queue.shift()); }catch(e){ evict(true); } } }
function bEnd(){ try{ return sb.buffered.length? sb.buffered.end(sb.buffered.length-1):0; }catch(e){ return 0; } }
async function fetchLoop(){
  while(true){
    const r=await fetch('/chunk/'+nextIdx,{cache:'no-store'});
    if(r.status===404){ const c=await (await fetch('/count',{cache:'no-store'})).json();
      if(c.done && nextIdx>=c.count){ ended=true; if(!queue.length && (!sb||!sb.updating)) setStatus('feed ended'); return; }
      await sleep(200); continue; }
    queue.push(new Uint8Array(await r.arrayBuffer())); nextIdx++; pump();
    if(!ready && bEnd()>=START_AHEAD){ ready=true; if(!playing) setStatus('ready - '+bEnd().toFixed(1)+'s banked - click Start'); }
    await sleep(0);
  }
}
function evict(force){ if(!sb||sb.updating) return;
  try{ const t=v.currentTime-KEEP_BEHIND; if(t>0 && sb.buffered.length && sb.buffered.start(0)<t) sb.remove(sb.buffered.start(0), t); }catch(e){} }

function startMeter(){
  ac = new (window.AudioContext||window.webkitAudioContext)();
  if(ac.resume) ac.resume();
  srcNode = ac.createMediaElementSource(v);
  analyser = ac.createAnalyser(); analyser.fftSize = 16384;
  srcNode.connect(analyser); analyser.connect(ac.destination);
  const buf = new Float32Array(analyser.frequencyBinCount);
  const binHz = ac.sampleRate / analyser.fftSize;
  playStart = performance.now();
  setInterval(()=>{
    if(v.paused) return;
    analyser.getFloatFrequencyData(buf);
    let mi=1, mv=-Infinity;
    for(let i=1;i<buf.length;i++){ if(buf[i]>mv){ mv=buf[i]; mi=i; } }
    const hz = Math.round(mi*binHz);
    const wall = (performance.now()-playStart)/1000;
    const row = {wall:+wall.toFixed(2), ct:+v.currentTime.toFixed(2), bEnd:+bEnd().toFixed(2), hz, db:+mv.toFixed(1)};
    meas.push(row);
    const good = Math.abs(hz-EXPECT) <= 40;
    bigEl.innerHTML = '<span class="'+(good?'ok':'bad')+'">'+hz+'</span> <small>Hz measured ('+(good?'OK':'OFF by '+(hz-EXPECT))+')</small>';
    const tr=document.createElement('tr');
    tr.innerHTML = '<td>'+row.wall.toFixed(1)+'</td><td>'+row.ct.toFixed(1)+'</td><td>'+row.bEnd.toFixed(1)+'</td><td class="'+(good?'ok':'bad')+'">'+hz+'</td>';
    tb.appendChild(tr); while(tb.children.length>14) tb.removeChild(tb.firstChild);
  }, 1000);
}
function begin(){
  overlay.style.display='none'; v.muted=false;
  v.play().catch(()=>{ v.muted=true; v.play().catch(()=>{}); });
  playing=true; startMeter();
  setInterval(()=>{ if(playing&&!ended) setStatus('playing <b>'+v.currentTime.toFixed(1)+'s</b> &middot; buffered to '+bEnd().toFixed(1)+'s &middot; mode='+MODE); }, 500);
}
overlay.onclick=()=>{ if(ready) begin(); };
init();

// headless hooks for the self-test harness
window.__begin=begin;
window.__measurements=()=>meas;
window.__state=()=>({mime, mode:MODE, next:nextIdx, ct:+v.currentTime.toFixed(2), bEnd:+bEnd().toFixed(2),
  paused:v.paused, ready, ended, err:(v.error&&v.error.code)||0, rs:v.readyState, n:meas.length});
</script></div></body></html>"""

class H(http.server.BaseHTTPRequestHandler):
    def _hdr(self, code, ctype, length, extra=None):
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(length))
        for k, v in (extra or {}).items(): self.send_header(k, v)
        self.end_headers()
    def _json(self, code, obj):
        b=json.dumps(obj).encode(); self._hdr(code, "application/json", len(b), {"Cache-Control":"no-cache"}); self.wfile.write(b)
    def do_GET(self):
        try:
            path = urllib.parse.unquote(urllib.parse.urlparse(self.path).path)
            if path in ("/", "/index.html"):
                b=PAGE.encode(); self._hdr(200, "text/html; charset=utf-8", len(b), {"Cache-Control":"no-cache"}); self.wfile.write(b); return
            if path == "/mime":
                fp=os.path.join(CH, "mime.txt")
                if not os.path.isfile(fp): self._hdr(404,"text/plain",9); self.wfile.write(b"not yet "); return
                with open(fp,"rb") as f: b=f.read()
                self._hdr(200,"text/plain; charset=utf-8",len(b),{"Cache-Control":"no-cache"}); self.wfile.write(b); return
            if path == "/count":
                return self._json(200, {"count": contiguous_count(), "done": os.path.isfile(os.path.join(CH, "done.flag"))})
            if path.startswith("/chunk/"):
                try: n=int(path[len("/chunk/"):])
                except ValueError: n=-1
                fp=chunk_path(n) if n>=0 else ""
                if not fp or not os.path.isfile(fp): self._hdr(404,"text/plain",9); self.wfile.write(b"not yet "); return
                with open(fp,"rb") as f: b=f.read()
                self._hdr(200,"video/webm",len(b),{"Cache-Control":"no-cache"}); self.wfile.write(b); return
            self._hdr(404,"text/plain",9); self.wfile.write(b"not found")
        except (BrokenPipeError, ConnectionResetError): pass
    def log_message(self,*a): pass

class S(socketserver.ThreadingTCPServer):
    allow_reuse_address=True; daemon_threads=True

def lan_ips():
    ips=set()
    try:
        s=socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(("8.8.8.8",80)); ips.add(s.getsockname()[0]); s.close()
    except OSError: pass
    return sorted(i for i in ips if not i.startswith("127."))

if __name__ == "__main__":
    with S((HOST, PORT), H) as srv:
        ips=lan_ips()
        print("Pitch Meter transport server is up.")
        print("On the viewing machine, open:")
        for ip in (ips or ["<this-machine-IP>"]): print(f"    http://{ip}:{PORT}/            (mode=sequence, the candidate fix)")
        for ip in (ips or ["<this-machine-IP>"]): print(f"    http://{ip}:{PORT}/?mode=segments   (to compare the old default)")
        try: srv.serve_forever()
        except KeyboardInterrupt: print("\nstopped.")
