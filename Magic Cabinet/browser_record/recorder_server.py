import http.server, socketserver, os, json, re, urllib.parse

PORT = 8823
HOST = "127.0.0.1"                      # localhost only (getDisplayMedia needs only a localhost secure context)
ROOT = os.path.dirname(os.path.abspath(__file__))
REC  = os.path.join(ROOT, "recordings")
os.makedirs(REC, exist_ok=True)

_SAFE = re.compile(r"[^A-Za-z0-9._-]")

def safe_name(raw):
    """Reduce a requested name to a plain <name>.webm inside REC. Returns None if nothing usable."""
    name = os.path.basename(raw or "")
    name = _SAFE.sub("_", name).strip("._")
    if not name:
        return None
    if not name.lower().endswith(".webm"):
        name += ".webm"
    return name

class H(http.server.BaseHTTPRequestHandler):
    def _hdr(self, code, ctype, length, extra=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(length))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()

    def _json(self, code, obj):
        b = json.dumps(obj).encode()
        self._hdr(code, "application/json", len(b))
        self.wfile.write(b)

    # ---- GET: page, list, and ranged playback ----
    def do_GET(self):
        try:
            u = urllib.parse.urlparse(self.path)
            path = urllib.parse.unquote(u.path)
            if path in ("/", "/index.html"):
                with open(os.path.join(ROOT, "index.html"), "rb") as f:
                    b = f.read()
                self._hdr(200, "text/html; charset=utf-8", len(b), {"Cache-Control": "no-cache"})
                self.wfile.write(b); return
            if path == "/list":
                data = []
                for n in sorted(os.listdir(REC)):
                    if not n.endswith(".webm"):
                        continue
                    try:
                        data.append({"name": n, "bytes": os.path.getsize(os.path.join(REC, n))})
                    except OSError:
                        pass   # deleted between listdir and getsize
                return self._json(200, data)
            if path.startswith("/recordings/"):
                return self._serve_recording(os.path.basename(path[len("/recordings/"):]))
            self._hdr(404, "text/plain", 9); self.wfile.write(b"not found")
        except (BrokenPipeError, ConnectionResetError):
            pass   # viewer went away mid-stream

    def _serve_recording(self, name):
        fp = os.path.join(REC, name)
        if not name.endswith(".webm") or not os.path.isfile(fp):
            self._hdr(404, "text/plain", 9); self.wfile.write(b"not found"); return
        size = os.path.getsize(fp)
        rng = self.headers.get("Range")
        s, e = 0, size - 1
        partial = False
        if rng and rng.startswith("bytes=") and "," not in rng:   # single range only
            spec = rng[6:]
            lo, dash, hi = spec.partition("-")
            if dash != "-":
                self._hdr(400, "text/plain", 11); self.wfile.write(b"bad range  "); return
            try:
                if lo == "":                      # suffix: bytes=-N  (last N bytes)
                    n = int(hi)
                    if n <= 0:
                        raise ValueError
                    s, e = max(0, size - n), size - 1
                else:
                    s = int(lo)
                    e = int(hi) if hi else size - 1
            except ValueError:
                self._hdr(400, "text/plain", 11); self.wfile.write(b"bad range  "); return
            if s < 0 or s >= size or e < s:       # unsatisfiable
                self._hdr(416, "text/plain", 6, {"Content-Range": f"bytes */{size}"})
                self.wfile.write(b"range!"); return
            e = min(e, size - 1)
            partial = True
        length = e - s + 1
        code = 206 if partial else 200
        extra = {"Accept-Ranges": "bytes"}
        if partial:
            extra["Content-Range"] = f"bytes {s}-{e}/{size}"
        self._hdr(code, "video/webm", length, extra)
        with open(fp, "rb") as f:
            f.seek(s)
            remaining = length
            while remaining > 0:
                chunk = f.read(min(65536, remaining))
                if not chunk:
                    break
                self.wfile.write(chunk)
                remaining -= len(chunk)

    # ---- POST: save a recording (stream to a .part, verify full length, then commit) ----
    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        if u.path != "/save":
            self._hdr(404, "text/plain", 9); self.wfile.write(b"not found"); return

        q = urllib.parse.parse_qs(u.query)
        name = safe_name(q.get("name", [""])[0])
        if not name:
            return self._json(400, {"ok": False, "error": "bad name"})

        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if length <= 0:
            return self._json(400, {"ok": False, "error": "no content-length / empty body"})

        final = os.path.join(REC, name)
        part  = final + ".part"
        got = 0
        try:
            with open(part, "wb") as f:
                remaining = length
                while remaining > 0:
                    chunk = self.rfile.read(min(65536, remaining))
                    if not chunk:
                        break                      # client disconnected mid-upload
                    f.write(chunk)
                    got += len(chunk)
                    remaining -= len(chunk)
            if got != length:                      # short / truncated upload -> reject, leave no bad file
                os.remove(part)
                return self._json(400, {"ok": False, "error": "short upload",
                                        "got": got, "expected": length})
            os.replace(part, final)                # atomic commit
            return self._json(200, {"ok": True, "name": name, "bytes": os.path.getsize(final)})
        except Exception as ex:
            try:
                if os.path.exists(part):
                    os.remove(part)
            except OSError:
                pass
            return self._json(500, {"ok": False, "error": str(ex)})

    def log_message(self, *a):
        pass

class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

if __name__ == "__main__":
    with S((HOST, PORT), H) as s:
        print(f"Browser Recorder server on http://localhost:{PORT}/   (recordings -> {REC})")
        try:
            s.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped.")
