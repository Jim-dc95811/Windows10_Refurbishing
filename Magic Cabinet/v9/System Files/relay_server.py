#!/usr/bin/env python3
# Magic Cabinet v9 - one continuous broadcast, ONE viewer, flat RAM.
#
#   WIN11 VM  : recorder.html runs a single never-stopping MediaRecorder; it emits the
#               webm in ordered ~1s pieces AS IT ENCODES (no file is ever formed) and
#               POSTs each piece here in order. Piece 0 carries the webm header.
#   THIS RELAY: keeps ONLY the header (piece 0, pinned) + a rolling WINDOW of the most
#               recent pieces. Every piece older than the window is freed, so memory
#               stays flat no matter how long the broadcast runs. It is a buffer, not a log.
#   WIN10     : viewer.html opens /feed ONCE and plays it as one continuous webm. It is a
#               passive receiver - it cannot request, seek, or replay. If it ever drops,
#               the operator restarts the broadcast over RDP (a fresh session, fresh header).
#
# One VM : one Win10 : one viewer. No sharing, no history, no mid-stream catch-up logic.
import http.server, socketserver, threading, os, socket, urllib.parse, webbrowser

PORT = int(os.environ.get("MC_PORT", "8830"))
HOST = "0.0.0.0"
ROOT = os.path.dirname(os.path.abspath(__file__))
SLICE_MS = 1000                                          # recorder timeslice; one piece ~= 1s
WINDOW_SECONDS = int(os.environ.get("MC_WINDOW", "30"))  # rolling deep-buffer cushion
WINDOW_PIECES = max(1, WINDOW_SECONDS * 1000 // SLICE_MS)


class Broadcast:
    """Header + a bounded rolling window of the newest pieces. Nothing older is kept."""
    def __init__(self):
        self.cv = threading.Condition()
        self.header = None      # piece 0 bytes, pinned for the life of a session
        self.pieces = {}        # seq -> bytes, ONLY the current window
        self.newest = -1        # highest seq received this session
        self.gen = 0            # session id; bumped on /start so stale viewer feeds end
        self.live = False       # a session is currently broadcasting

    def start(self):            # new session: drop everything, a fresh header will arrive
        with self.cv:
            self.header = None
            self.pieces.clear()
            self.newest = -1
            self.gen += 1
            self.live = True
            self.cv.notify_all()

    def stop(self):
        with self.cv:
            self.live = False
            self.cv.notify_all()

    def put(self, seq, data):
        with self.cv:
            if seq == 0:
                self.header = data
            self.pieces[seq] = data
            if seq > self.newest:
                self.newest = seq
            cutoff = self.newest - WINDOW_PIECES         # free everything older than the window
            for s in [s for s in self.pieces if s != 0 and s <= cutoff]:
                del self.pieces[s]
            self.cv.notify_all()

    def window_start(self):     # oldest body seq a viewer should begin at (deepest cushion)
        return max(1, self.newest - WINDOW_PIECES + 1)


BC = Broadcast()


def serve_feed(wfile):
    # Hand the viewer the header, then the current window, then every new piece - forever.
    with BC.cv:
        while BC.header is None:                 # wait for a session to have a header
            BC.cv.wait()
        my_gen = BC.gen
        header = BC.header
        i = BC.window_start()
    try:
        wfile.write(header); wfile.flush()
    except (BrokenPipeError, ConnectionResetError):
        return
    while True:
        with BC.cv:
            while True:
                if BC.gen != my_gen:             # operator restarted -> end this feed
                    return
                if i in BC.pieces:
                    data = BC.pieces[i]; i += 1
                    break
                if i < BC.window_start():        # viewer lagged past the window -> resync to live
                    i = BC.window_start()
                    continue
                if not BC.live and i > BC.newest:  # session stopped and fully drained
                    return
                BC.cv.wait()
        try:
            wfile.write(data); wfile.flush()
        except (BrokenPipeError, ConnectionResetError):
            return


class H(http.server.BaseHTTPRequestHandler):
    def _ok(self):
        self.send_response(200); self.send_header("Content-Length", "2"); self.end_headers()
        self.wfile.write(b"ok")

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
                BC.put(seq, data)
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
            except (BrokenPipeError, ConnectionResetError):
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
        print("  MAGIC CABINET v9  -  keep this window open")
        print("=" * 64)
        print(f"  rolling buffer: {WINDOW_SECONDS}s window, header pinned, nothing older kept")
        print()
        print("  ON THIS VM: the recorder page is opening now.")
        print("     play your video in another tab -> Start the cabinet -> pick that tab + Share tab audio.")
        print("     (leave a blank/test tab showing between videos - the broadcast runs continuously.)")
        print()
        ips = lan_ips()
        print("  ON THE WIN10 BOX: open a browser to:")
        for ip in (ips or ["<this-VM-IP>"]):
            print(f"       http://{ip}:{PORT}/")
        print("     for hands-free sound, launch that browser with the autoplay flag, e.g.:")
        print('       msedge.exe --autoplay-policy=no-user-gesture-required "http://<vm-ip>:%d/"' % PORT)
        print("=" * 64)
        try:
            webbrowser.open(f"http://localhost:{PORT}/record")
        except Exception:
            pass
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped.")
