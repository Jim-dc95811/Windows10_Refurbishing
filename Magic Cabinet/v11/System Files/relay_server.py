#!/usr/bin/env python3
# Magic Cabinet v11 relay - a true LIVE ~20s window. ONE VM : ONE Win10 : ONE viewer.
#
# THE FIX over v9 (which froze at 0:30): v9 served each viewer from the OLDEST piece in the window,
# so the reader rode the purge edge and they collided at 30s. v11 serves each viewer from the
# NEWEST keyframe (the live edge). The reader sits at the FRONT; the purge trims the back ~20s
# behind it; they never meet -> no freeze. A refresh REJOINS LIVE (not the beginning). The whole
# file is NEVER stored: RAM holds only the last ~20s plus the pinned header.
#
#   recorder.html POSTs the webm in ordered pieces (POST /chunk?seq=N); piece 0 carries the header.
#   This relay pins the INIT segment (bytes before the first cluster), keeps a rolling ~20s window of
#   recent bytes, indexes cluster starts, frees everything older, and serves GET /feed =
#   INIT + bytes from the NEWEST cluster + live-forward.
import http.server, socketserver, threading, os, socket, urllib.parse, webbrowser, json
from collections import deque
PORT = int(os.environ.get("MC_PORT", "8830")); HOST = "0.0.0.0"
ROOT = os.path.dirname(os.path.abspath(__file__))
WINDOW_SECONDS = int(os.environ.get("MC_WINDOW", "20"))    # the live window you can see
WINDOW_CLUSTERS = max(2, WINDOW_SECONDS)                   # ~1 cluster/sec
CID = b"\x1fC\xb6u"                                        # EBML Cluster id: 1F 43 B6 75

def read_size(buf, pos):                                   # EBML size VINT
    b0 = buf[pos]; mask = 0x80; length = 1
    while length <= 8 and not (b0 & mask): mask >>= 1; length += 1
    val = b0 & (mask - 1)
    for i in range(1, length): val = (val << 8) | buf[pos + i]
    return val, pos + length

class Broadcast:
    def __init__(self):
        self.cv = threading.Condition()
        self.init = None; self.buf = bytearray(); self.buf_start = 0; self.total = 0
        self.clusters = deque(); self.carry = b""; self.expected = 0; self.gen = 0; self.live = False
    def start(self):
        with self.cv:
            self.init = None; self.buf = bytearray(); self.buf_start = 0; self.total = 0
            self.clusters = deque(); self.carry = b""; self.expected = 0; self.gen += 1; self.live = True
            self.cv.notify_all()
    def stop(self):
        with self.cv: self.live = False; self.cv.notify_all()
    def append(self, seq, data):
        with self.cv:
            if seq != self.expected: return
            self.expected += 1
            scan = self.carry + data; scan_base = self.total - len(self.carry)
            newest = self.clusters[-1] if self.clusters else -1; p = 0
            while True:
                f = scan.find(CID, p)
                if f < 0: break
                p = f + 1; abs_off = scan_base + f
                if abs_off <= newest: continue
                if f + 8 > len(scan): break
                try: _sz, after = read_size(scan, f + 4)
                except Exception: continue
                if after >= len(scan) or scan[after] != 0xE7: continue   # real cluster starts with Timecode child
                self.clusters.append(abs_off); newest = abs_off
            self.buf += data; self.total += len(data); self.carry = bytes(self.buf[-16:])
            if self.init is None and self.clusters and self.buf_start == 0:
                fc = self.clusters[0]
                if self.total >= fc: self.init = bytes(self.buf[:fc])
            while len(self.clusters) > WINDOW_CLUSTERS:        # free everything older than the window -> flat RAM
                self.clusters.popleft(); cut = self.clusters[0] - self.buf_start
                if cut > 0: del self.buf[:cut]; self.buf_start += cut
            self.cv.notify_all()

BC = Broadcast()

def serve_feed(wfile):
    with BC.cv:
        while BC.init is None or not BC.clusters: BC.cv.wait()
        my_gen = BC.gen; init = BC.init
        pos = BC.clusters[-1]            # NEWEST cluster = the live edge (v9's bug was clusters[0], the oldest)
    try: wfile.write(init); wfile.flush()
    except OSError: return
    while True:
        with BC.cv:
            while True:
                if BC.gen != my_gen: return
                if pos < BC.buf_start: pos = BC.clusters[-1]   # if ever behind, resync to LIVE, never to the oldest
                if pos < BC.total:
                    data = bytes(BC.buf[pos - BC.buf_start: BC.total - BC.buf_start]); pos = BC.total; break
                if not BC.live and pos >= BC.total: return
                BC.cv.wait()
        try: wfile.write(data); wfile.flush()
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
        if p == "/stat":
            with BC.cv: body = json.dumps({"retained_bytes":len(BC.buf),"total_bytes":BC.total,"clusters":len(BC.clusters),"window_s":WINDOW_SECONDS}).encode()
            self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(body)))
            self.send_header("Cache-Control","no-store"); self.end_headers(); self.wfile.write(body); return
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
        print("=" * 64); print("  MAGIC CABINET v11  -  keep this window open"); print("=" * 64)
        print(f"  LIVE ~{WINDOW_SECONDS}s window; refresh rejoins live; the file is NOT stored")
        print("  ON THE WIN10 BOX: open a browser to:")
        for ip in (lan_ips() or ["<this-VM-IP>"]): print(f"       http://{ip}:{PORT}/")
        print("=" * 64)
        try: webbrowser.open(f"http://localhost:{PORT}/record")
        except Exception: pass
        try: srv.serve_forever()
        except KeyboardInterrupt: print("\nstopped.")
