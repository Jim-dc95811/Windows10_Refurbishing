#!/usr/bin/env python3
# Magic Cabinet v10 relay - BASIC split / buffer / rejoin. ONE VM : ONE Win10 : ONE viewer.
#
# No window, no purge, no cluster math (all of that was v9's 30-second freeze - gone).
#   recorder.html POSTs the webm in ordered pieces (POST /chunk?seq=N); piece 0 carries the header.
#   This relay BUFFERS the ordered pieces of the CURRENT broadcast (a plain list).
#   The viewer REJOINS them from piece 0 and plays the whole current video (GET /feed).
#   A new broadcast (POST /start) clears the buffer; the viewer's feed ends and it reconnects to piece 0.
# RAM is bounded by ONE short video and cleared on each /start - the restart IS the purge.
import http.server, socketserver, threading, os, socket, urllib.parse, webbrowser
PORT = int(os.environ.get("MC_PORT", "8830")); HOST = "0.0.0.0"
ROOT = os.path.dirname(os.path.abspath(__file__))

class Broadcast:
    def __init__(self):
        self.cv = threading.Condition()
        self.pieces = []     # ordered pieces of the current broadcast; pieces[0] = webm header
        self.expected = 0    # next seq expected (recorder POSTs in order)
        self.gen = 0         # bumps on each /start; an open feed ends when gen changes
        self.live = False
    def start(self):
        with self.cv:
            self.pieces = []; self.expected = 0; self.gen += 1; self.live = True; self.cv.notify_all()
    def stop(self):
        with self.cv:
            self.live = False; self.cv.notify_all()
    def append(self, seq, data):
        with self.cv:
            if not self.live or seq != self.expected: return
            self.expected += 1; self.pieces.append(data); self.cv.notify_all()

BC = Broadcast()

def serve_feed(wfile):
    with BC.cv:
        while not (BC.live and BC.pieces): BC.cv.wait()
        my_gen = BC.gen
    i = 0
    while True:
        with BC.cv:
            while True:
                if BC.gen != my_gen: return            # broadcast restarted -> end feed, viewer reconnects
                if i < len(BC.pieces): chunk = BC.pieces[i]; i += 1; break
                if not BC.live: return                 # /done and caught up -> end feed
                BC.cv.wait()
        try: wfile.write(chunk); wfile.flush()
        except OSError: return

class H(http.server.BaseHTTPRequestHandler):
    def _ok(self): self.send_response(200); self.send_header("Content-Length","2"); self.end_headers(); self.wfile.write(b"ok")
    def _file(self, name, ctype):
        try:
            with open(os.path.join(ROOT, name), "rb") as f: b = f.read()
        except OSError:
            self.send_response(404); self.send_header("Content-Length","0"); self.end_headers(); return
        self.send_response(200); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control","no-store"); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        if u.path == "/start": BC.start(); return self._ok()
        if u.path == "/chunk":
            try: seq = int(urllib.parse.parse_qs(u.query).get("seq", ["-1"])[0])
            except ValueError: seq = -1
            n = int(self.headers.get("Content-Length","0")); data = self.rfile.read(n) if n > 0 else b""
            if seq >= 0 and data: BC.append(seq, data)
            return self._ok()
        if u.path == "/done": BC.stop(); return self._ok()
        self.send_response(404); self.send_header("Content-Length","0"); self.end_headers()
    def do_GET(self):
        p = urllib.parse.urlparse(self.path).path
        if p in ("/","/watch","/viewer"): return self._file("viewer.html","text/html; charset=utf-8")
        if p in ("/record","/recorder"): return self._file("recorder.html","text/html; charset=utf-8")
        if p == "/feed":
            try:
                self.send_response(200); self.send_header("Content-Type","video/webm")
                self.send_header("Cache-Control","no-store"); self.end_headers()
            except OSError: return
            return serve_feed(self.wfile)
        self.send_response(404); self.send_header("Content-Length","0"); self.end_headers()
    def log_message(self, *a): pass

class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True; daemon_threads = True

def lan_ips():
    ips = set()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(("8.8.8.8", 80)); ips.add(s.getsockname()[0]); s.close()
    except OSError: pass
    return sorted(i for i in ips if not i.startswith("127."))

if __name__ == "__main__":
    with S((HOST, PORT), H) as srv:
        print("=" * 64); print("  MAGIC CABINET v10  -  keep this window open"); print("=" * 64)
        print("  basic split / buffer / rejoin; buffer cleared on each restart")
        print("  ON THE WIN10 BOX: open a browser to:")
        for ip in (lan_ips() or ["<this-VM-IP>"]): print(f"       http://{ip}:{PORT}/")
        print("=" * 64)
        try: webbrowser.open(f"http://localhost:{PORT}/record")
        except Exception: pass
        try: srv.serve_forever()
        except KeyboardInterrupt: print("\nstopped.")
