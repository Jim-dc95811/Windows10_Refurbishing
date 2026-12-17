import http.server, socketserver, os, json, urllib.parse

PORT = 8823
ROOT = os.path.dirname(os.path.abspath(__file__))
REC  = os.path.join(ROOT, "recordings")
os.makedirs(REC, exist_ok=True)

class H(http.server.BaseHTTPRequestHandler):
    def _hdr(self, code, ctype, length, extra=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(length))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        path = urllib.parse.unquote(u.path)
        if path in ("/", "/index.html"):
            with open(os.path.join(ROOT, "index.html"), "rb") as f:
                b = f.read()
            self._hdr(200, "text/html; charset=utf-8", len(b), {"Cache-Control": "no-cache"})
            self.wfile.write(b); return
        if path == "/list":
            data = [{"name": n, "bytes": os.path.getsize(os.path.join(REC, n))}
                    for n in sorted(os.listdir(REC)) if n.endswith(".webm")]
            b = json.dumps(data).encode()
            self._hdr(200, "application/json", len(b)); self.wfile.write(b); return
        if path.startswith("/recordings/"):
            name = os.path.basename(path[len("/recordings/"):])
            fp = os.path.join(REC, name)
            if not os.path.isfile(fp):
                self._hdr(404, "text/plain", 9); self.wfile.write(b"not found"); return
            size = os.path.getsize(fp)
            rng = self.headers.get("Range")
            with open(fp, "rb") as f:
                if rng and rng.startswith("bytes="):
                    s, _, e = rng[6:].partition("-")
                    s = int(s) if s else 0
                    e = int(e) if e else size - 1
                    e = min(e, size - 1)
                    f.seek(s); body = f.read(e - s + 1)
                    self._hdr(206, "video/webm", len(body),
                              {"Accept-Ranges": "bytes",
                               "Content-Range": f"bytes {s}-{e}/{size}"})
                else:
                    body = f.read()
                    self._hdr(200, "video/webm", len(body), {"Accept-Ranges": "bytes"})
            self.wfile.write(body); return
        self._hdr(404, "text/plain", 9); self.wfile.write(b"not found")

    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        if u.path == "/save":
            q = urllib.parse.parse_qs(u.query)
            name = os.path.basename(q.get("name", ["recording.webm"])[0])
            if not name.endswith(".webm"):
                name += ".webm"
            length = int(self.headers.get("Content-Length", "0"))
            # read the whole body in chunks (large recordings)
            data = bytearray()
            while len(data) < length:
                part = self.rfile.read(min(65536, length - len(data)))
                if not part: break
                data += part
            fp = os.path.join(REC, name)
            with open(fp, "wb") as f:
                f.write(data)
            b = json.dumps({"ok": True, "name": name, "bytes": os.path.getsize(fp)}).encode()
            self._hdr(200, "application/json", len(b)); self.wfile.write(b); return
        self._hdr(404, "text/plain", 9); self.wfile.write(b"not found")

    def log_message(self, *a): pass

class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

if __name__ == "__main__":
    with S(("0.0.0.0", PORT), H) as s:
        print(f"Browser Recorder server on http://localhost:{PORT}/  (recordings -> {REC})")
        s.serve_forever()
