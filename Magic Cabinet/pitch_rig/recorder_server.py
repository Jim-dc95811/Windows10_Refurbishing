import http.server, socketserver, os, json, re, urllib.parse, glob

# v7 recorder server: localhost only. Takes the ONE continuous recording's ordered chunks
# (chunk 0 = the webm init segment; chunks 1..N = clusters) and stores each by index.
# The LAN-facing transport_server reads the same chunks/ folder and feeds them to the viewer via MSE.
PORT = 8823
HOST = "127.0.0.1"
ROOT = os.path.dirname(os.path.abspath(__file__))
CH   = os.path.join(ROOT, "chunks")
os.makedirs(CH, exist_ok=True)

def chunk_path(n): return os.path.join(CH, f"chunk-{int(n):08d}.webm")
_MIME_OK = re.compile(r"^[A-Za-z0-9=;,.\-/\" ]{1,120}$")

def clear_store():
    for f in glob.glob(os.path.join(CH, "chunk-*.webm")) + \
             glob.glob(os.path.join(CH, "chunk-*.webm.part")):
        try: os.remove(f)
        except OSError: pass
    for f in ("mime.txt", "done.flag"):
        try: os.remove(os.path.join(CH, f))
        except OSError: pass

class H(http.server.BaseHTTPRequestHandler):
    def _hdr(self, code, ctype, length, extra=None):
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(length))
        for k, v in (extra or {}).items(): self.send_header(k, v)
        self.end_headers()
    def _json(self, code, obj):
        b = json.dumps(obj).encode(); self._hdr(code, "application/json", len(b)); self.wfile.write(b)

    def do_GET(self):
        try:
            path = urllib.parse.unquote(urllib.parse.urlparse(self.path).path)
            if path in ("/", "/index.html"):
                with open(os.path.join(ROOT, "index.html"), "rb") as f: b = f.read()
                self._hdr(200, "text/html; charset=utf-8", len(b), {"Cache-Control": "no-cache"})
                self.wfile.write(b); return
            self._hdr(404, "text/plain", 9); self.wfile.write(b"not found")
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        q = urllib.parse.parse_qs(u.query)
        if u.path == "/start":
            clear_store()
            mime = (q.get("mime", ["video/webm"])[0] or "video/webm")
            if not _MIME_OK.match(mime): mime = "video/webm"
            with open(os.path.join(CH, "mime.txt"), "w", encoding="utf-8") as f: f.write(mime)
            return self._json(200, {"ok": True, "mime": mime})
        if u.path == "/stop":
            open(os.path.join(CH, "done.flag"), "w").close()
            return self._json(200, {"ok": True})
        if u.path == "/push":
            try: n = int(q.get("n", ["-1"])[0])
            except ValueError: n = -1
            if n < 0: return self._json(400, {"ok": False, "error": "bad index"})
            try: length = int(self.headers.get("Content-Length", "0"))
            except ValueError: length = 0
            if length <= 0: return self._json(400, {"ok": False, "error": "empty chunk"})
            final = chunk_path(n); part = final + ".part"; got = 0
            try:
                with open(part, "wb") as f:
                    remaining = length
                    while remaining > 0:
                        b = self.rfile.read(min(65536, remaining))
                        if not b: break
                        f.write(b); got += len(b); remaining -= len(b)
                if got != length:
                    os.remove(part)
                    return self._json(400, {"ok": False, "error": "short chunk", "got": got, "expected": length})
                os.replace(part, final)
                return self._json(200, {"ok": True, "n": n, "bytes": got})
            except Exception as ex:
                try:
                    if os.path.exists(part): os.remove(part)
                except OSError: pass
                return self._json(500, {"ok": False, "error": str(ex)})
        self._hdr(404, "text/plain", 9); self.wfile.write(b"not found")

    def log_message(self, *a): pass

class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

if __name__ == "__main__":
    with S((HOST, PORT), H) as s:
        print(f"Browser Recorder v7 server on http://localhost:{PORT}/   (chunks -> {CH})")
        try: s.serve_forever()
        except KeyboardInterrupt: print("\nstopped.")
