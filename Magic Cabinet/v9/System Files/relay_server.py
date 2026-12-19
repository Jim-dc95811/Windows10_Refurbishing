#!/usr/bin/env python3
# Magic Cabinet v9.1 relay - cluster-aware broadcast, ONE viewer, flat RAM.
#
# Fix over v9: a viewer that joins after the broadcast has run is served from a WebM CLUSTER
# boundary (every MediaRecorder cluster begins with a keyframe), not an arbitrary piece boundary.
# A piece boundary lands mid-cluster -> the <video> froze for seconds until the next keyframe.
# Serving from a cluster boundary hands the decoder a keyframe immediately -> clean picture at once.
#
#   recorder.html POSTs the webm in ordered ~1s pieces (POST /chunk?seq=N).
#   This relay keeps the pinned INIT segment (bytes before the first cluster) + a rolling window of
#   recent bytes, indexes cluster starts, frees everything older (flat RAM), and serves GET /feed =
#   INIT + bytes from the oldest retained cluster + live-forward. One VM : one Win10 : one viewer.
import http.server, socketserver, threading, os, socket, urllib.parse, webbrowser
from collections import deque

PORT = int(os.environ.get("MC_PORT", "8830"))
HOST = "0.0.0.0"
ROOT = os.path.dirname(os.path.abspath(__file__))
WINDOW_SECONDS = int(os.environ.get("MC_WINDOW", "30"))   # ~1 cluster/sec, so ~= clusters retained
WINDOW_CLUSTERS = max(2, WINDOW_SECONDS)
CID = b"\x1fC\xb6u"                                        # EBML Cluster element id: 1F 43 B6 75


def read_size(buf, pos):                                  # EBML size VINT
    b0 = buf[pos]; mask = 0x80; length = 1
    while length <= 8 and not (b0 & mask):
        mask >>= 1; length += 1
    val = b0 & (mask - 1)
    for i in range(1, length):
        val = (val << 8) | buf[pos + i]
    return val, pos + length


class Broadcast:
    def __init__(self):
        self.cv = threading.Condition()
        self.init = None            # bytes before the first cluster (pinned, needed to decode)
        self.buf = bytearray()      # retained recent bytes (contiguous)
        self.buf_start = 0          # absolute offset of buf[0]
        self.total = 0              # absolute offset of the live edge (== buf_start + len(buf))
        self.clusters = deque()     # absolute offsets of cluster starts within the retained buffer
        self.carry = b""            # tail of the last append, to catch a cluster id split across pieces
        self.expected = 0           # next seq expected (ordering guard; the recorder POSTs in order)
        self.gen = 0
        self.live = False

    def start(self):
        with self.cv:
            self.init = None; self.buf = bytearray(); self.buf_start = 0; self.total = 0
            self.clusters = deque(); self.carry = b""; self.expected = 0
            self.gen += 1; self.live = True
            self.cv.notify_all()

    def stop(self):
        with self.cv:
            self.live = False; self.cv.notify_all()

    def append(self, seq, data):
        with self.cv:
            if seq != self.expected:          # drop out-of-order / duplicate / stray pieces
                return
            self.expected += 1
            scan = self.carry + data
            scan_base = self.total - len(self.carry)
            newest = self.clusters[-1] if self.clusters else -1
            p = 0
            while True:
                f = scan.find(CID, p)
                if f < 0:
                    break
                p = f + 1
                abs_off = scan_base + f
                if abs_off <= newest:
                    continue
                if f + 8 > len(scan):         # not enough bytes to validate yet; the carry catches it next time
                    break
                try:
                    _sz, after = read_size(scan, f + 4)
                except Exception:
                    continue
                if after >= len(scan) or scan[after] != 0xE7:   # a real cluster begins with a Timecode child
                    continue
                self.clusters.append(abs_off); newest = abs_off
            self.buf += data; self.total += len(data)
            self.carry = bytes(self.buf[-16:])
            if self.init is None and self.clusters and self.buf_start == 0:
                fc = self.clusters[0]
                if self.total >= fc:
                    self.init = bytes(self.buf[:fc])
            while len(self.clusters) > WINDOW_CLUSTERS:        # free bytes older than the window; keeps RAM flat
                self.clusters.popleft()
                cut = self.clusters[0] - self.buf_start
                if cut > 0:
                    del self.buf[:cut]; self.buf_start += cut
            self.cv.notify_all()


BC = Broadcast()


def serve_feed(wfile):
    with BC.cv:
        while BC.init is None or not BC.clusters:
            BC.cv.wait()
        my_gen = BC.gen
        init = BC.init
        pos = BC.clusters[0]            # oldest retained cluster = deepest keyframe-aligned cushion
    try:
        wfile.write(init); wfile.flush()
    except OSError:
        return
    while True:
        with BC.cv:
            while True:
                if BC.gen != my_gen:
                    return
                if pos < BC.buf_start:            # fell behind the window -> resync to a fresh keyframe cluster
                    pos = BC.clusters[0]
                if pos < BC.total:
                    data = bytes(BC.buf[pos - BC.buf_start: BC.total - BC.buf_start]); pos = BC.total
                    break
                if not BC.live and pos >= BC.total:
                    return
                BC.cv.wait()
        try:
            wfile.write(data); wfile.flush()
        except OSError:
            return


class H(http.server.BaseHTTPRequestHandler):
    def _ok(self):
        self.send_response(200); self.send_header("Content-Length", "2"); self.end_headers(); self.wfile.write(b"ok")

    def _file(self, name, ctype):
        try:
            with open(os.path.join(ROOT, name), "rb") as f:
                b = f.read()
        except OSError:
            self.send_response(404); self.send_header("Content-Length", "0"); self.end_headers(); return
        self.send_response(200); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b))); self.send_header("Cache-Control", "no-store")
        self.end_headers(); self.wfile.write(b)

    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        if u.path == "/start":
            BC.start(); return self._ok()
        if u.path == "/chunk":
            try:
                seq = int(urllib.parse.parse_qs(u.query).get("seq", ["-1"])[0])
            except ValueError:
                seq = -1
            n = int(self.headers.get("Content-Length", "0"))
            data = self.rfile.read(n) if n > 0 else b""
            if seq >= 0 and data:
                BC.append(seq, data)
            return self._ok()
        if u.path == "/done":
            BC.stop(); return self._ok()
        self.send_response(404); self.send_header("Content-Length", "0"); self.end_headers()

    def do_GET(self):
        p = urllib.parse.urlparse(self.path).path
        if p in ("/", "/watch", "/viewer"):
            return self._file("viewer.html", "text/html; charset=utf-8")
        if p in ("/record", "/recorder"):
            return self._file("recorder.html", "text/html; charset=utf-8")
        if p == "/feed":
            try:
                self.send_response(200); self.send_header("Content-Type", "video/webm")
                self.send_header("Cache-Control", "no-store"); self.end_headers()
            except OSError:
                return
            return serve_feed(self.wfile)
        self.send_response(404); self.send_header("Content-Length", "0"); self.end_headers()

    def log_message(self, *a):
        pass


class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def lan_ips():
    ips = set()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(("8.8.8.8", 80))
        ips.add(s.getsockname()[0]); s.close()
    except OSError:
        pass
    return sorted(i for i in ips if not i.startswith("127."))


if __name__ == "__main__":
    with S((HOST, PORT), H) as srv:
        print("=" * 64)
        print("  MAGIC CABINET v9.1  -  keep this window open")
        print("=" * 64)
        print(f"  rolling window ~{WINDOW_SECONDS}s, cluster-aligned; init pinned; nothing older kept")
        ips = lan_ips()
        print("  ON THE WIN10 BOX: open a browser to:")
        for ip in (ips or ["<this-VM-IP>"]):
            print(f"       http://{ip}:{PORT}/")
        print("=" * 64)
        try:
            webbrowser.open(f"http://localhost:{PORT}/record")
        except Exception:
            pass
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped.")
