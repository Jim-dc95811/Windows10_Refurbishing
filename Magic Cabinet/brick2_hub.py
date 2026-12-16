#!/usr/bin/env python3
"""
Magic Cabinet - brick 2: real transport + real per-tile encode + byte measurement.

A server-side PRODUCER (PIL) draws a synthetic scene, finds the tiles that changed,
PNG-encodes ONLY those, and fans them to every connected browser VIEWER over SSE
(Server-Sent Events, stdlib HTTP - no WebSocket, no library). This is the first time
the stream crosses a real socket, so it's the first time we can MEASURE real bytes/sec.

Run:   python3 brick2_hub.py       (needs Pillow:  pip install pillow)
Then open http://localhost:8808/ in two browser tabs = your one-to-many over the wire.

Wire format = the SAME contract brick 1 froze; only 'pix' changed from raw ImageData
to a base64 PNG blob. SSE events: 'config' (once), 'tile' {c,r,f,d}, 'frameEnd' {f,t}.
Base64 inflates ~33% - we measure WITH it, so the byte number is honest worst-case
(WebSocket binary would be ~25% smaller; noted, not needed to prove the point).
"""
import http.server, threading, time, io, base64, json, os, sys, math
from collections import deque
try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("Magic Cabinet brick 2 needs Pillow.  Install it:  pip install pillow"); sys.exit(1)

W, H, TILE = 640, 360, 40
COLS, ROWS = W // TILE, H // TILE          # 16 x 9 = 144 tiles
FPS = 30
PORT = 8808
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = ImageFont.load_default()

# ---- shared producer state ----
clients = []                                # list of _Client
clients_lock = threading.Lock()
cur_tiles = {}                              # (c,r) -> latest PNG bytes (for keyframe on join)
cur_lock = threading.Lock()
last_hash = [None] * (COLS * ROWS)
stats = {"frame": 0, "changed_total": 0, "payload_bytes": 0, "t0": time.time()}


class _Client:
    def __init__(self): self.q = deque(); self.ev = threading.Event()


def _sse(event, obj):
    return f"event: {event}\ndata: {json.dumps(obj)}\n\n"


def _encode_tile(img, c, r):
    buf = io.BytesIO()
    img.crop((c * TILE, r * TILE, (c + 1) * TILE, (r + 1) * TILE)).save(buf, "PNG")
    return buf.getvalue()


def _scene(t, frame):
    img = Image.new("RGB", (W, H), (11, 15, 23))
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=(34, 48, 73), width=2)          # static
    d.text((20, 16), "STATIC UI - never resent", fill=(79, 209, 197), font=FONT)  # static
    bx = W / 2 + math.sin(t / 0.65) * (W / 2 - 70)                            # moving ball
    by = H / 2 + math.cos(t / 0.43) * (H / 2 - 70)
    d.ellipse([bx - 22, by - 22, bx + 22, by + 22], fill=(242, 180, 65))
    d.rectangle([20, H - 54, 230, H - 20], fill=(23, 32, 47))                 # clock box
    d.text((30, H - 44), "t=%6.2fs  f%d" % (t, frame), fill=(231, 238, 247), font=FONT)
    return img


def _producer_loop():
    while True:
        tick = time.time()
        t = tick - stats["t0"]
        frame = stats["frame"]
        img = _scene(t, frame)
        changed = []
        for r in range(ROWS):
            base = r * TILE
            for c in range(COLS):
                raw = img.crop((c * TILE, base, (c + 1) * TILE, base + TILE)).tobytes()  # cheap change-check
                idx = r * COLS + c
                h = hash(raw)
                if h != last_hash[idx]:
                    last_hash[idx] = h
                    data = _encode_tile(img, c, r)                            # encode ONLY changed
                    with cur_lock: cur_tiles[(c, r)] = data
                    changed.append((c, r, data))
        parts = [_sse("tile", {"c": c, "r": r, "f": frame, "d": base64.b64encode(data).decode()})
                 for (c, r, data) in changed]
        parts.append(_sse("frameEnd", {"f": frame, "t": round(t * 1000)}))
        payload = "".join(parts).encode()
        with clients_lock:
            for cl in clients:
                cl.q.append(payload); cl.ev.set()
        stats["changed_total"] += len(changed)
        stats["payload_bytes"] += len(payload)
        stats["frame"] += 1
        time.sleep(max(0, 1.0 / FPS - (time.time() - tick)))


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_GET(self):
        if self.path == "/" or self.path.startswith("/viewer"):
            return self._file("brick2_viewer.html", "text/html")
        if self.path == "/stats":
            el = max(1e-6, time.time() - stats["t0"])
            with clients_lock: n = len(clients)
            body = json.dumps({
                "frame": stats["frame"], "elapsed": round(el, 1),
                "fps": round(stats["frame"] / el, 1),
                "avg_changed_per_frame": round(stats["changed_total"] / max(1, stats["frame"]), 1),
                "total_tiles": COLS * ROWS,
                "per_viewer_bytes_per_sec": round(stats["payload_bytes"] / el),
                "viewers": n,
                "all_viewers_bytes_per_sec": round(stats["payload_bytes"] / el * max(1, n)),
            }).encode()
            self.send_response(200); self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body))); self.end_headers()
            return self.wfile.write(body)
        if self.path == "/stream":
            return self._stream()
        self.send_error(404)

    def _file(self, name, ctype):
        try:
            with open(os.path.join(HERE, name), "rb") as f: body = f.read()
        except OSError:
            return self.send_error(404)
        self.send_response(200); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)

    def _stream(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        cl = _Client()
        with clients_lock: clients.append(cl)
        try:
            # config + keyframe: every current tile, so a late viewer gets the full picture
            self.wfile.write(_sse("config", {"tileW": TILE, "tileH": TILE, "cols": COLS,
                                             "rows": ROWS, "w": W, "h": H, "fps": FPS}).encode())
            with cur_lock: snap = list(cur_tiles.items())
            for (c, r), data in snap:
                self.wfile.write(_sse("tile", {"c": c, "r": r, "f": stats["frame"],
                                               "d": base64.b64encode(data).decode()}).encode())
            self.wfile.write(_sse("frameEnd", {"f": stats["frame"],
                                               "t": round((time.time() - stats['t0']) * 1000)}).encode())
            self.wfile.flush()
            while True:
                cl.ev.wait(1.0); cl.ev.clear()
                while cl.q:
                    self.wfile.write(cl.q.popleft())
                self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass
        finally:
            with clients_lock:
                if cl in clients: clients.remove(cl)


def main():
    threading.Thread(target=_producer_loop, daemon=True).start()
    srv = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print("Magic Cabinet brick 2 hub on http://localhost:%d/  (open two tabs)  Ctrl+C to stop" % PORT)

    def _report():
        while True:
            time.sleep(2)
            el = max(1e-6, time.time() - stats["t0"])
            with clients_lock: n = len(clients)
            print("frame %d  %.1ffps  changed/frame %.1f/%d  per-viewer %.0f KB/s  viewers %d  total %.0f KB/s"
                  % (stats["frame"], stats["frame"] / el, stats["changed_total"] / max(1, stats["frame"]),
                     COLS * ROWS, stats["payload_bytes"] / el / 1024, n,
                     stats["payload_bytes"] / el / 1024 * max(1, n)))
    threading.Thread(target=_report, daemon=True).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


if __name__ == "__main__":
    main()
