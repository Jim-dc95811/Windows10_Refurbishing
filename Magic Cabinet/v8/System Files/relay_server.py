#!/usr/bin/env python3
# Magic Cabinet v8 — the canonical CONCURRENT PIPELINE, one server.
# Every stage runs at the SAME TIME; nothing waits for the whole video.
#
#   browser plays the video, streams a/v out  (recorder.html: getDisplayMedia -> ONE MediaRecorder, timeslice)
#   -> sliced into finished pieces in REAL TIME (the timeslice IS the cut; ONE timeline; POST /chunk live)
#   -> deep buffer banks the pieces            (this Bank; so the reassembler is never time-stressed)
#   -> reassembled into ONE continuous webm    (GET /feed: shared header [chunk0] + pieces in order, verbatim)
#   -> broadcast to the Win10, played as one file to EOF  (viewer.html: a plain <video src="/feed">)
#
# The feed is a DUMB byte pipe: it writes the pieces back out in order, byte-for-byte, so the served
# stream is byte-identical to the one continuous recording (sandbox-proven). No MSE, no re-basing.
# The recorder keeps capturing the TAIL while the Win10 plays the HEAD from behind the deep buffer.
import http.server, socketserver, threading, os, socket, urllib.parse, webbrowser

PORT = int(os.environ.get("MC_PORT", "8830"))
HOST = "0.0.0.0"
ROOT = os.path.dirname(os.path.abspath(__file__))
PRIME_CHUNKS = int(os.environ.get("MC_PRIME", "20"))   # bank this many ~1s pieces before the viewer starts (deep buffer)
HOLD_CHUNKS  = int(os.environ.get("MC_HOLD",  "10"))   # keep the viewer this far BEHIND the live write edge (never catch it)

class Bank:
    def __init__(self):
        self.cv = threading.Condition()
        self.chunks = {}      # seq -> bytes (the ordered pieces of the one webm)
        self.done = False
    def reset(self):
        with self.cv:
            self.chunks = {}; self.done = False; self.cv.notify_all()
    def put(self, seq, data):
        with self.cv:
            self.chunks[seq] = data; self.cv.notify_all()
    def finish(self):
        with self.cv:
            self.done = True; self.cv.notify_all()
    def contiguous(self):
        n = 0
        while n in self.chunks:
            n += 1
        return n              # how many pieces we hold unbroken from 0

BANK = Bank()

def serve_feed(wfile):
    # Prime the pump: don't emit a byte until the deep buffer has filled (or recording already ended).
    with BANK.cv:
        while BANK.contiguous() < PRIME_CHUNKS and not BANK.done:
            BANK.cv.wait()
    i = 0
    while True:
        with BANK.cv:
            while True:
                c = BANK.contiguous()
                limit = c if BANK.done else max(0, c - HOLD_CHUNKS)   # while live, hold the newest HOLD pieces back
                if i < limit:
                    data = BANK.chunks[i]; i += 1
                    break
                if BANK.done and i >= c:
                    return     # fully drained -> let the response close = end-of-file
                BANK.cv.wait()
        try:
            wfile.write(data); wfile.flush()
        except (BrokenPipeError, ConnectionResetError):
            return

class H(http.server.BaseHTTPRequestHandler):
    def _ok(self):
        self.send_response(200); self.send_header("Content-Length", "2"); self.end_headers(); self.wfile.write(b"ok")
    def _404(self):
        self.send_response(404); self.send_header("Content-Length", "0"); self.end_headers()
    def _file(self, name, ctype):
        try:
            with open(os.path.join(ROOT, name), "rb") as f:
                b = f.read()
        except OSError:
            return self._404()
        self.send_response(200); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b))); self.send_header("Cache-Control", "no-store"); self.end_headers()
        self.wfile.write(b)

    def do_POST(self):
        u = urllib.parse.urlparse(self.path); p = u.path
        q = urllib.parse.parse_qs(u.query)
        if p == "/start":
            BANK.reset(); return self._ok()
        if p == "/chunk":
            try: seq = int(q.get("seq", ["-1"])[0])
            except ValueError: seq = -1
            n = int(self.headers.get("Content-Length", "0"))
            data = self.rfile.read(n) if n > 0 else b""
            if seq >= 0 and data:
                BANK.put(seq, data)
            return self._ok()
        if p == "/done":
            BANK.finish(); return self._ok()
        self._404()

    def do_GET(self):
        p = urllib.parse.urlparse(self.path).path
        if p in ("/", "/watch", "/viewer"):
            return self._file("viewer.html", "text/html; charset=utf-8")
        if p in ("/record", "/recorder"):
            return self._file("recorder.html", "text/html; charset=utf-8")
        if p == "/feed":
            try:
                self.send_response(200)
                self.send_header("Content-Type", "video/webm")
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
            except (BrokenPipeError, ConnectionResetError):
                return
            return serve_feed(self.wfile)
        self._404()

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
    except OSError: pass
    return sorted(i for i in ips if not i.startswith("127."))

if __name__ == "__main__":
    with S((HOST, PORT), H) as srv:
        print("=" * 64)
        print("  MAGIC CABINET v8  —  keep this window open")
        print("=" * 64)
        print(f"  deep buffer: prime {PRIME_CHUNKS}s, hold {HOLD_CHUNKS}s behind the live edge")
        print()
        print("  ON THIS MACHINE (the VM): the recorder page is opening now.")
        print("     play your video in another tab -> Record -> pick that tab + Share tab audio.")
        print()
        ips = lan_ips()
        if ips:
            print("  ON THE WIN10 BOX: open a browser to:")
            for ip in ips:
                print(f"       http://{ip}:{PORT}/")
        else:
            print(f"  ON THE WIN10 BOX: open  http://<this-VM-IP>:{PORT}/   (run ipconfig for the IP)")
        print("=" * 64)
        try:
            webbrowser.open(f"http://localhost:{PORT}/record")
        except Exception:
            pass
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped.")
