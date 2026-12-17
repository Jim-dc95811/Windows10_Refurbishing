#!/usr/bin/env python3
"""
5-second transport device - SERVER half.
Serves a folder of short MP4 (or WebM) chunks + the player page, nothing else.
Proven pieces only: stdlib HTTP, range-capable, no framework.

Run on the VM (the recorder fills --dir with chunk_000.mp4, chunk_001.mp4, ...):
    python transport_server.py --dir chunks --port 8822
Then open http://<this-machine-ip>:8822/ in the Win10 browser.
"""
import argparse, json, os, re, mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
CHUNK_RE = re.compile(r"^chunk_\d+\.(mp4|webm)$")   # only serve chunk files, nothing else

def chunk_list(d):
    try:
        return sorted(f for f in os.listdir(d) if CHUNK_RE.match(f))
    except OSError:
        return []

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/" or path == "/player.html":
            return self._file(os.path.join(HERE, "player.html"), "text/html")
        if path == "/chunks":
            body = json.dumps({"chunks": chunk_list(self.server.chunk_dir)}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-cache")   # the list changes as chunks are recorded
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            return self.wfile.write(body)
        if path.startswith("/media/"):
            name = os.path.basename(path[len("/media/"):])
            if not CHUNK_RE.match(name):
                return self.send_error(404)
            return self._media(os.path.join(self.server.chunk_dir, name))
        self.send_error(404)

    def _file(self, p, ctype):
        try:
            with open(p, "rb") as f: body = f.read()
        except OSError:
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _media(self, p):
        # range-capable serve (browsers often request media with Range -> expect 206)
        try:
            size = os.path.getsize(p)
        except OSError:
            return self.send_error(404)
        ctype = mimetypes.guess_type(p)[0] or "application/octet-stream"
        rng = self.headers.get("Range")
        start, end = 0, size - 1
        status = 200
        if rng:
            m = re.match(r"bytes=(\d+)-(\d*)", rng)
            if m:
                start = int(m.group(1))
                if m.group(2): end = min(int(m.group(2)), size - 1)
                status = 206
        length = end - start + 1
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        if status == 206:
            self.send_header("Content-Range", "bytes %d-%d/%d" % (start, end, size))
        self.send_header("Content-Length", str(length))
        self.end_headers()
        with open(p, "rb") as f:
            f.seek(start)
            remaining = length
            while remaining > 0:
                buf = f.read(min(65536, remaining))
                if not buf: break
                try: self.wfile.write(buf)
                except (BrokenPipeError, ConnectionResetError): break
                remaining -= len(buf)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="chunks")
    ap.add_argument("--port", type=int, default=8822)
    a = ap.parse_args()
    srv = ThreadingHTTPServer(("0.0.0.0", a.port), H)
    srv.chunk_dir = os.path.abspath(a.dir)
    print("transport device serving %s on http://0.0.0.0:%d/  (open http://<this-ip>:%d/)" % (srv.chunk_dir, a.port, a.port))
    try: srv.serve_forever()
    except KeyboardInterrupt: print("\nstopped")

if __name__ == "__main__":
    main()
