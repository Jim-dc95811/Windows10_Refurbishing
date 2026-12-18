import http.server, socketserver, os, json, socket, urllib.parse

# v6 transport: serve the segment folder to OTHER machines on the LAN (read-only) AND
# serve the CONTINUOUS PLAYER page that stitches the segments into one feed.
# The recorder (localhost:8823) makes the segments; this hands them to the far box's browser.
PORT = 8824
HOST = "0.0.0.0"                                   # LAN-facing on purpose (play on a different machine)
ROOT = os.path.dirname(os.path.abspath(__file__))
REC  = os.path.join(ROOT, "recordings")
os.makedirs(REC, exist_ok=True)

PAGE = r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Continuous Feed</title>
<style>
 html,body{margin:0;background:#0b0f14;color:#e7eef7;font:15px/1.5 system-ui,Segoe UI,sans-serif}
 #wrap{max-width:1000px;margin:0 auto;padding:16px}
 h1{font-size:17px;margin:0 0 10px}
 #stage{position:relative;width:100%;aspect-ratio:16/9;max-height:80vh;background:#000;border:1px solid #26344a;border-radius:10px;overflow:hidden}
 #stage video{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;opacity:0;transition:opacity .08s linear;background:#000}
 #overlay{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;
          text-align:center;cursor:pointer;color:#e7eef7;background:rgba(7,11,16,.72)}
 #overlay b{font-size:24px} #overlay small{color:#9fb4d1;margin-top:6px}
 #status{color:#9fb4d1;margin:12px 2px;font-variant-numeric:tabular-nums}
 #status b{color:#e7eef7}
</style></head><body><div id="wrap">
<h1>Continuous Feed <span style="color:#8aa0bd;font-weight:400">· plays the segments back-to-back, one behind live</span></h1>
<div id="stage">
  <video id="va" playsinline></video>
  <video id="vb" playsinline></video>
  <div id="overlay"><b>&#9654; Start watching</b><small>click to begin (enables sound)</small></div>
</div>
<div id="status">connecting…</div>
<script>
const va=document.getElementById('va'), vb=document.getElementById('vb'), V=[va,vb];
const overlay=document.getElementById('overlay'), statusEl=document.getElementById('status');
let known=[], active=0, playIdx=-1, started=false, waiting=false;

function setStatus(t){ statusEl.innerHTML=t; }

function loadInto(i, name){
  if(!name || V[i].dataset.name===name) return;
  V[i].dataset.name=name;
  V[i].preload='auto';
  V[i].src='/recordings/'+encodeURIComponent(name);
  V[i].load();
}
function show(i){ V[i].style.opacity=1; V[1-i].style.opacity=0; }
function ensurePreload(){ loadInto(1-active, known[playIdx+1]); }

function begin(){
  if(started || !known.length) return;
  started=true; overlay.style.display='none';
  active=0; playIdx=0;
  loadInto(0, known[0]); show(0);
  V[0].muted=false;
  V[0].play().catch(()=>{ V[0].muted=true; V[0].play().catch(()=>{}); });   // fall back to muted if blocked
  ensurePreload();
  setStatus('playing segment <b>1</b>');
}

function advance(){
  const nextIdx=playIdx+1;
  if(nextIdx>=known.length){ waiting=true; setStatus('caught up — waiting for the next segment…'); return; }
  const inactive=1-active;
  loadInto(inactive, known[nextIdx]);
  V[inactive].muted=V[active].muted;
  try{ V[active].pause(); }catch(e){}
  show(inactive);
  V[inactive].play().catch(()=>{});
  active=inactive; playIdx=nextIdx; waiting=false;
  setStatus('playing segment <b>'+(playIdx+1)+'</b> of '+known.length);
  ensurePreload();
}

// one ended handler; only the ACTIVE video ending advances the feed
V.forEach((v,i)=>{ v.addEventListener('ended', ()=>{ if(i===active && started) advance(); }); });
overlay.onclick=begin;

async function poll(){
  try{
    const r=await fetch('/list',{cache:'no-store'});
    const items=await r.json();
    let added=false;
    for(const it of items){
      const n=it.name;
      if(n && n.endsWith('.webm') && !known.includes(n)){ known.push(n); added=true; }
    }
    if(added){
      known.sort();                                 // seg-<session>-<padded seq> => chronological
      if(started){ if(waiting && known[playIdx+1]) advance(); else ensurePreload(); }
    }
    if(!started){
      setStatus(known.length? ('ready · <b>'+known.length+'</b> segment(s) banked — click <b>Start</b>')
                            : 'waiting for the first segment…');
    }
  }catch(e){ setStatus('cannot reach the box: '+e.message); }
}
poll(); setInterval(poll, 1500);

// headless test hooks
window.__begin=begin;
window.__state=()=>({started,waiting,playIdx,active,knownN:known.length,
  curName:V[active]&&V[active].dataset.name, curTime:V[active]?V[active].currentTime:0,
  curReady:V[active]?V[active].readyState:0});
</script></div></body></html>"""

class H(http.server.BaseHTTPRequestHandler):
    def _hdr(self, code, ctype, length, extra=None):
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(length))
        for k, v in (extra or {}).items(): self.send_header(k, v)
        self.end_headers()

    def do_GET(self):
        try:
            path = urllib.parse.unquote(urllib.parse.urlparse(self.path).path)
            if path in ("/", "/index.html"):
                b = PAGE.encode(); self._hdr(200, "text/html; charset=utf-8", len(b), {"Cache-Control":"no-cache"})
                self.wfile.write(b); return
            if path == "/list":
                data = []
                for n in sorted(os.listdir(REC)):
                    if not n.endswith(".webm"): continue
                    try: data.append({"name": n, "bytes": os.path.getsize(os.path.join(REC, n))})
                    except OSError: pass
                b = json.dumps(data).encode(); self._hdr(200, "application/json", len(b)); self.wfile.write(b); return
            if path.startswith("/recordings/"):
                return self._serve(os.path.basename(path[len("/recordings/"):]))
            self._hdr(404, "text/plain", 9); self.wfile.write(b"not found")
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _serve(self, name):
        fp = os.path.join(REC, name)
        if not name.endswith(".webm") or not os.path.isfile(fp):
            self._hdr(404, "text/plain", 9); self.wfile.write(b"not found"); return
        size = os.path.getsize(fp); rng = self.headers.get("Range")
        s, e, partial = 0, size - 1, False
        if rng and rng.startswith("bytes=") and "," not in rng:
            lo, dash, hi = rng[6:].partition("-")
            if dash != "-":
                self._hdr(400, "text/plain", 3); self.wfile.write(b"bad"); return
            try:
                if lo == "":
                    n = int(hi)
                    if n <= 0: raise ValueError
                    s, e = max(0, size - n), size - 1
                else:
                    s = int(lo); e = int(hi) if hi else size - 1
            except ValueError:
                self._hdr(400, "text/plain", 3); self.wfile.write(b"bad"); return
            if s < 0 or s >= size or e < s:
                self._hdr(416, "text/plain", 3, {"Content-Range": f"bytes */{size}"}); self.wfile.write(b"rng"); return
            e = min(e, size - 1); partial = True
        length = e - s + 1
        extra = {"Accept-Ranges": "bytes"}
        if partial: extra["Content-Range"] = f"bytes {s}-{e}/{size}"
        self._hdr(206 if partial else 200, "video/webm", length, extra)
        with open(fp, "rb") as f:
            f.seek(s); remaining = length
            while remaining > 0:
                chunk = f.read(min(65536, remaining))
                if not chunk: break
                self.wfile.write(chunk); remaining -= len(chunk)

    def log_message(self, *a): pass

class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

def lan_ips():
    ips = set()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(("8.8.8.8", 80))
        ips.add(s.getsockname()[0]); s.close()
    except OSError: pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ips.add(info[4][0])
    except OSError: pass
    return sorted(i for i in ips if not i.startswith("127."))

if __name__ == "__main__":
    with S((HOST, PORT), H) as srv:
        ips = lan_ips()
        print("Continuous-feed transport server is up.")
        if ips:
            print("On the OTHER machine, open a browser to one of:")
            for ip in ips: print(f"    http://{ip}:{PORT}/")
        else:
            print(f"Open  http://<this-VM's-IP>:{PORT}/  on the other machine (run ipconfig to find the IP).")
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped.")
