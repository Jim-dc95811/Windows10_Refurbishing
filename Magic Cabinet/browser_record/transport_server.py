import http.server, socketserver, os, json, socket, urllib.parse

# Rung 3: serve the recordings folder to OTHER machines on the LAN (read-only).
# The recorder (localhost:8823) makes the files; this hands them to another box's browser.
PORT = 8824
HOST = "0.0.0.0"                                   # LAN-facing on purpose (rung 3 = a different machine)
ROOT = os.path.dirname(os.path.abspath(__file__))
REC  = os.path.join(ROOT, "recordings")
os.makedirs(REC, exist_ok=True)

PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Recordings</title>
<style>
 html,body{margin:0;background:#0d1117;color:#e7eef7;font:15px/1.5 system-ui,Segoe UI,sans-serif}
 #wrap{max-width:900px;margin:0 auto;padding:22px}
 h1{font-size:18px;margin:0 0 12px}
 video{width:100%;background:#000;border:1px solid #26344a;border-radius:8px;margin:12px 0}
 .list a{display:block;color:#7fb0ff;padding:7px 0;cursor:pointer;text-decoration:none}
 .list a:hover{text-decoration:underline}
 .muted{color:#8aa0bd}
</style></head><body><div id="wrap">
<h1>Recordings on the box</h1>
<video id="v" controls playsinline></video>
<div class="list" id="list"><span class="muted">loading…</span></div>
<script>
const v=document.getElementById('v'), list=document.getElementById('list');
// Load the list ONCE and set the player ONCE. Nothing on a timer, so nothing resets.
(async function(){
  try{
    const r=await fetch('/list',{cache:'no-store'}); const items=await r.json();
    if(!items.length){ list.innerHTML='<span class="muted">no recordings yet — record one, then refresh this page</span>'; return; }
    list.innerHTML='';
    items.forEach(it=>{ const a=document.createElement('a');
      a.textContent='▶ '+it.name+'  ('+(it.bytes/1048576).toFixed(1)+' MB)';
      a.onclick=()=>{ v.src='/recordings/'+encodeURIComponent(it.name); v.play().catch(()=>{}); };
      list.appendChild(a); });
    v.src='/recordings/'+encodeURIComponent(items[items.length-1].name);  // newest, ready to play
  }catch(e){ list.innerHTML='<span class="muted">could not reach the box: '+e.message+'</span>'; }
})();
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
                    if n <= 0:
                        raise ValueError
                    s, e = max(0, size - n), size - 1
                else:
                    s = int(lo)
                    e = int(hi) if hi else size - 1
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
        print("Transport server serving the recordings over the LAN.")
        if ips:
            print("On the OTHER machine, open a browser to one of:")
            for ip in ips: print(f"    http://{ip}:{PORT}/")
        else:
            print(f"Open  http://<this-VM's-IP>:{PORT}/  on the other machine (run ipconfig to find the IP).")
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped.")
