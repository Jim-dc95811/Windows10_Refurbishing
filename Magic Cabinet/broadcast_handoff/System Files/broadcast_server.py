#!/usr/bin/env python3
"""
Broadcast Handoff server (path A) — one server, two pages.

VM side  : open http://localhost:8850/record   (getDisplayMedia needs a secure
           context; localhost counts) -> records the playing tab into sequential,
           INDEPENDENTLY-PLAYABLE .webm segments and POSTs each finished one here.
Win10 box: open http://<vm-lan-ip>:8850/view    (a plain two-<video> A/B-roll page;
           just plays finished files in order, never reassembles a signal).

Routes:
  GET  /record            the recorder page (VM, localhost)
  GET  /view              the two-player viewer page (Win10, over the LAN)
  POST /seg?i=<n>         body = one finished .webm segment -> segments/seg_<n>.webm
  GET  /list              {"segs":[0,1,2,...]}  (grows as segments arrive)
  GET  /seg/<n>.webm      serve a segment, with HTTP Range (206) support
  GET  /ping             {"ok":true}

Stdlib only. Segments are cleared on start (fresh session).
"""
import http.server, socketserver, os, sys, re, json, shutil, threading

PORT = int(os.environ.get("BH_PORT", "8850"))
HERE = os.path.dirname(os.path.abspath(__file__))
SEG_DIR = os.path.join(HERE, "segments")
_lock = threading.Lock()

def _reset_segments():
    if os.path.isdir(SEG_DIR):
        shutil.rmtree(SEG_DIR, ignore_errors=True)
    os.makedirs(SEG_DIR, exist_ok=True)

def _seg_indices():
    out = []
    for n in os.listdir(SEG_DIR):
        m = re.fullmatch(r"seg_(\d+)\.webm", n)
        if m:
            out.append(int(m.group(1)))
    return sorted(out)

def _read_page(name):
    with open(os.path.join(HERE, name), "rb") as f:
        return f.read()

class H(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass

    def _hdrs(self, code, ctype, length, extra=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(length))
        self.send_header("Cache-Control", "no-cache, no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        if extra:
            for k, v in extra.items():
                self.send_header(k, v)
        self.end_headers()

    def _send(self, body, ctype):
        self._hdrs(200, ctype, len(body))
        try: self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError): pass

    def _json(self, obj):
        self._send(json.dumps(obj).encode(), "application/json")

    def do_GET(self):
        p = self.path.split("?")[0]
        if p in ("/", "/record"):
            return self._send(_read_page("recorder.html"), "text/html; charset=utf-8")
        if p == "/view":
            return self._send(_read_page("view.html"), "text/html; charset=utf-8")
        if p == "/ping":
            return self._json({"ok": True})
        if p == "/list":
            return self._json({"segs": _seg_indices()})
        m = re.fullmatch(r"/seg/(\d+)\.webm", p)
        if m:
            return self._serve_seg(int(m.group(1)))
        self._hdrs(404, "text/plain", 0)

    def _serve_seg(self, n):
        # Range handler lifted verbatim-in-logic from Browser Recorder v5 (the proven part):
        # single range, suffix bytes=-N, 416-unsatisfiable, chunked write, disconnect-safe.
        fp = os.path.join(SEG_DIR, f"seg_{n}.webm")
        if not os.path.isfile(fp):
            return self._hdrs(404, "text/plain", 0)
        try:
            size = os.path.getsize(fp)
            rng = self.headers.get("Range")
            s, e, partial = 0, size - 1, False
            if rng and rng.startswith("bytes=") and "," not in rng:   # single range only
                lo, dash, hi = rng[6:].partition("-")
                if dash != "-":
                    return self._hdrs(400, "text/plain", 0)
                try:
                    if lo == "":                       # suffix: bytes=-N (last N bytes)
                        nn = int(hi)
                        if nn <= 0:
                            raise ValueError
                        s, e = max(0, size - nn), size - 1
                    else:
                        s = int(lo)
                        e = int(hi) if hi else size - 1
                except ValueError:
                    return self._hdrs(400, "text/plain", 0)
                if s < 0 or s >= size or e < s:        # unsatisfiable
                    return self._hdrs(416, "text/plain", 0, {"Content-Range": f"bytes */{size}"})
                e = min(e, size - 1); partial = True
            length = e - s + 1
            extra = {"Accept-Ranges": "bytes"}
            if partial:
                extra["Content-Range"] = f"bytes {s}-{e}/{size}"
            self._hdrs(206 if partial else 200, "video/webm", length, extra)
            with open(fp, "rb") as f:
                f.seek(s); remaining = length
                while remaining > 0:
                    chunk = f.read(min(65536, remaining))
                    if not chunk: break
                    self.wfile.write(chunk); remaining -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass   # viewer went away mid-stream

    def do_POST(self):
        p = self.path.split("?")[0]
        if p != "/seg":
            return self._hdrs(404, "text/plain", 0)
        q = dict(re.findall(r"(\w+)=([^&]+)", self.path.split("?", 1)[1] if "?" in self.path else ""))
        try:
            i = int(q.get("i", "-1"))
        except ValueError:
            i = -1
        if i < 0:
            return self._hdrs(400, "text/plain", 0)
        length = int(self.headers.get("Content-Length", "0"))
        body = b""
        while len(body) < length:
            chunk = self.rfile.read(min(65536, length - len(body)))
            if not chunk: break
            body += chunk
        if len(body) != length or length == 0:
            return self._hdrs(400, "text/plain", 0)
        # atomic write: .part then rename, so /list never shows a half-written file
        with _lock:
            tmp = os.path.join(SEG_DIR, f"seg_{i}.webm.part")
            final = os.path.join(SEG_DIR, f"seg_{i}.webm")
            with open(tmp, "wb") as f:
                f.write(body)
            os.replace(tmp, final)
        self._json({"ok": True, "i": i, "bytes": length})

class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

if __name__ == "__main__":
    _reset_segments()
    with S(("0.0.0.0", PORT), H) as s:
        print(f"Broadcast Handoff server on :{PORT}")
        print(f"  VM (record): http://localhost:{PORT}/record")
        print(f"  Win10 (view): http://<this-PC-LAN-IP>:{PORT}/view")
        s.serve_forever()
