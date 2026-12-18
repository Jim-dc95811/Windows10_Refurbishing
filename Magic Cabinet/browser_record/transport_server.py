import http.server, socketserver, os, json, socket, urllib.parse

# v7 transport: serve the continuous chunk stream to OTHER machines on the LAN (read-only) and
# serve the MSE PLAYER that stitches chunk 0 (init) + chunks 1..N into ONE video element / one
# timeline -> gapless, audio & video locked to a single clock.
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
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Continuous Feed</title>
<style>
 html,body{margin:0;background:#0b0f14;color:#e7eef7;font:15px/1.5 system-ui,Segoe UI,sans-serif}
 #wrap{max-width:1000px;margin:0 auto;padding:16px}
 h1{font-size:17px;margin:0 0 10px}
 #stage{position:relative;width:100%;aspect-ratio:16/9;max-height:80vh;background:#000;border:1px solid #26344a;border-radius:10px;overflow:hidden}
 #v{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#000}
 #overlay{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;
          text-align:center;cursor:pointer;color:#e7eef7;background:rgba(7,11,16,.72)}
 #overlay b{font-size:24px} #overlay small{color:#9fb4d1;margin-top:6px}
 #status{color:#9fb4d1;margin:12px 2px;font-variant-numeric:tabular-nums}
 #status b{color:#e7eef7}
</style></head><body><div id="wrap">
<h1>Continuous Feed <span style="color:#8aa0bd;font-weight:400">· one stitched timeline (MSE) · gapless audio + video</span></h1>
<div id="stage">
  <video id="v" playsinline></video>
  <div id="overlay"><b>&#9654; Start watching</b><small>click to begin (enables sound)</small></div>
</div>
<div id="status">connecting...</div>
<script>
const v=document.getElementById('v'), overlay=document.getElementById('overlay'), statusEl=document.getElementById('status');
const START_AHEAD=3.0, KEEP_BEHIND=30.0;
let ms, sb, mime='', nextIdx=0, queue=[], ready=false, playing=false, ended=false;
function setStatus(t){ statusEl.innerHTML=t; }
function sleep(ms){ return new Promise(r=>setTimeout(r,ms)); }

async function init(){
  while(true){ const r=await fetch('/mime',{cache:'no-store'}); if(r.ok){ mime=(await r.text()).trim(); break; }
    setStatus('waiting for the recorder to start...'); await sleep(500); }
  if(!('MediaSource' in window) || !MediaSource.isTypeSupported(mime)){ setStatus('this browser cannot play '+mime+' via MSE'); return; }
  ms=new MediaSource(); v.src=URL.createObjectURL(ms);
  ms.addEventListener('sourceopen', onOpen, {once:true});
}
function onOpen(){
  sb=ms.addSourceBuffer(mime);
  sb.addEventListener('updateend', pump);
  fetchLoop(); setInterval(evict, 4000);
}
function pump(){
  if(!sb || sb.updating) return;
  if(queue.length){ try{ sb.appendBuffer(queue.shift()); }catch(e){ evict(true); } }
}
function bEnd(){ try{ return sb.buffered.length? sb.buffered.end(sb.buffered.length-1):0; }catch(e){ return 0; } }
async function fetchLoop(){
  while(true){
    const r=await fetch('/chunk/'+nextIdx,{cache:'no-store'});
    if(r.status===404){
      const c=await (await fetch('/count',{cache:'no-store'})).json();
      if(c.done && nextIdx>=c.count){ ended=true; if(!queue.length && (!sb||!sb.updating)) setStatus('feed ended'); return; }
      await sleep(200); continue;
    }
    queue.push(new Uint8Array(await r.arrayBuffer())); nextIdx++;
    pump();
    if(!ready && bEnd()>=START_AHEAD){ ready=true; overlay.querySelector('b').innerHTML='&#9654; Start watching';
      if(!playing) setStatus('ready - '+bEnd().toFixed(1)+'s banked - click Start'); }
    await sleep(0);
  }
}
function evict(force){
  if(!sb || sb.updating) return;
  try{ const t=v.currentTime-KEEP_BEHIND;
    if(t>0 && sb.buffered.length && sb.buffered.start(0)<t) sb.remove(sb.buffered.start(0), t);
  }catch(e){}
}
function begin(){
  overlay.style.display='none'; v.muted=false;
  v.play().catch(()=>{ v.muted=true; v.play().catch(()=>{}); });
  playing=true;
  setInterval(()=>{ if(playing && !ended) setStatus('playing <b>'+v.currentTime.toFixed(1)+'s</b> · buffered to '+bEnd().toFixed(1)+'s'); }, 500);
}
overlay.onclick=()=>{ if(ready) begin(); };
init();

// headless hooks
window.__begin=begin;
window.__state=()=>{ let ranges=[]; try{ for(let i=0;i<sb.buffered.length;i++) ranges.push([+sb.buffered.start(i).toFixed(2),+sb.buffered.end(i).toFixed(2)]); }catch(e){}
  return {mime, next:nextIdx, ranges, ct:+v.currentTime.toFixed(2), paused:v.paused, ready, ended,
          err:(v.error&&v.error.code)||0, net:v.networkState, rs:v.readyState}; };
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
                if not os.path.isfile(fp): self._hdr(404, "text/plain", 9); self.wfile.write(b"not yet "); return
                with open(fp, "rb") as f: b=f.read()
                self._hdr(200, "text/plain; charset=utf-8", len(b), {"Cache-Control":"no-cache"}); self.wfile.write(b); return
            if path == "/count":
                return self._json(200, {"count": contiguous_count(), "done": os.path.isfile(os.path.join(CH, "done.flag"))})
            if path.startswith("/chunk/"):
                try: n=int(path[len("/chunk/"):])
                except ValueError: n=-1
                fp=chunk_path(n) if n>=0 else ""
                if not fp or not os.path.isfile(fp): self._hdr(404, "text/plain", 9); self.wfile.write(b"not yet "); return
                with open(fp, "rb") as f: b=f.read()
                self._hdr(200, "video/webm", len(b), {"Cache-Control":"no-cache"}); self.wfile.write(b); return
            self._hdr(404, "text/plain", 9); self.wfile.write(b"not found")
        except (BrokenPipeError, ConnectionResetError):
            pass
    def log_message(self, *a): pass

class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

def lan_ips():
    ips=set()
    try:
        s=socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(("8.8.8.8", 80)); ips.add(s.getsockname()[0]); s.close()
    except OSError: pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET): ips.add(info[4][0])
    except OSError: pass
    return sorted(i for i in ips if not i.startswith("127."))

if __name__ == "__main__":
    with S((HOST, PORT), H) as srv:
        ips=lan_ips()
        print("Continuous-feed (MSE) transport server is up.")
        if ips:
            print("On the OTHER machine, open a browser to one of:")
            for ip in ips: print(f"    http://{ip}:{PORT}/")
        else:
            print(f"Open  http://<this-VM's-IP>:{PORT}/  on the other machine (run ipconfig to find the IP).")
        try: srv.serve_forever()
        except KeyboardInterrupt: print("\nstopped.")
