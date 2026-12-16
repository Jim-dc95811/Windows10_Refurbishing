#!/usr/bin/env python3
"""
Magic Cabinet - brick 4: the WHOLE pipe, end to end, on real captured content.

Brick 1 = viewer+buffer+fanout. Brick 2 = real transport + measurement. Brick 3 = real
capture + honest cost. Brick 4 bolts them together: a producer that CAPTURES real rendered
pixels (headless Chromium) -> tiles -> dirty-detect -> PNG -> fans over SSE to the SAME
brick-2 browser viewer (contract unchanged -> the viewer is reused verbatim). Capture ->
tile -> socket -> buffered paint -> N viewers, proven on arbitrary screen content.

Run:  python3 brick4_capture_hub.py [url-or-file]    (default: the brick-3 motion scene)
      needs Pillow + Playwright chromium.  Open http://localhost:8809/ in two tabs.

This is still a SOFTWARE capture (browser screenshot ~7fps in-sandbox). Real deployment
swaps that one function for a fast OS capture (Windows DXGI Desktop Duplication) = brick 3b.
Everything downstream of the capture call is the real, proven mirror.
"""
import http.server, threading, time, io, base64, json, os, sys
from collections import deque
try:
    from PIL import Image
    from playwright.sync_api import sync_playwright
except ImportError:
    print("brick 4 needs Pillow + Playwright:  pip install pillow playwright && playwright install chromium"); sys.exit(1)

W, H, TILE = 640, 360, 40
COLS, ROWS = W // TILE, H // TILE
PORT = 8809
HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = sys.argv[1] if len(sys.argv) > 1 else "file://" + os.path.join(HERE, "brick3_scene_motion.html")

clients = []; clients_lock = threading.Lock()
cur_tiles = {}; cur_lock = threading.Lock()
last_hash = [None] * (COLS * ROWS)
stats = {"frame": 0, "changed_total": 0, "payload_bytes": 0, "t0": time.time()}


class _Client:
    def __init__(self): self.q = deque(); self.ev = threading.Event()


def _sse(event, obj):
    return f"event: {event}\ndata: {json.dumps(obj)}\n\n"


def _producer_loop():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto(TARGET); pg.wait_for_timeout(400)
        print("capturing:", TARGET)
        while True:
            tick = time.time(); t = tick - stats["t0"]; frame = stats["frame"]
            img = Image.open(io.BytesIO(pg.screenshot())).convert("RGB").resize((W, H))  # the screen-grab
            changed = []
            for r in range(ROWS):
                for c in range(COLS):
                    crop = img.crop((c*TILE, r*TILE, c*TILE+TILE, r*TILE+TILE))
                    h = hash(crop.tobytes())
                    idx = r*COLS + c
                    if h != last_hash[idx]:
                        last_hash[idx] = h
                        buf = io.BytesIO(); crop.save(buf, "PNG"); data = buf.getvalue()
                        with cur_lock: cur_tiles[(c, r)] = data
                        changed.append((c, r, data))
            parts = [_sse("tile", {"c": c, "r": r, "f": frame, "d": base64.b64encode(d).decode()})
                     for (c, r, d) in changed]
            parts.append(_sse("frameEnd", {"f": frame, "t": round(t * 1000)}))
            payload = "".join(parts).encode()
            with clients_lock:
                for cl in clients: cl.q.append(payload); cl.ev.set()
            stats["changed_total"] += len(changed); stats["payload_bytes"] += len(payload); stats["frame"] += 1


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_GET(self):
        if self.path == "/" or self.path.startswith("/viewer"):
            return self._file("brick2_viewer.html", "text/html")   # same contract -> reuse brick-2 viewer
        if self.path == "/stats":
            el = max(1e-6, time.time() - stats["t0"])
            with clients_lock: n = len(clients)
            body = json.dumps({"frame": stats["frame"], "fps": round(stats["frame"]/el, 1),
                               "avg_changed_per_frame": round(stats["changed_total"]/max(1, stats["frame"]), 1),
                               "total_tiles": COLS*ROWS, "viewers": n,
                               "per_viewer_bytes_per_sec": round(stats["payload_bytes"]/el)}).encode()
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
        self.send_response(200); self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache"); self.end_headers()
        cl = _Client()
        with clients_lock: clients.append(cl)
        try:
            self.wfile.write(_sse("config", {"tileW": TILE, "tileH": TILE, "cols": COLS, "rows": ROWS, "w": W, "h": H, "fps": 30}).encode())
            with cur_lock: snap = list(cur_tiles.items())
            for (c, r), data in snap:
                self.wfile.write(_sse("tile", {"c": c, "r": r, "f": stats["frame"], "d": base64.b64encode(data).decode()}).encode())
            self.wfile.write(_sse("frameEnd", {"f": stats["frame"], "t": round((time.time()-stats['t0'])*1000)}).encode())
            self.wfile.flush()
            while True:
                cl.ev.wait(1.0); cl.ev.clear()
                while cl.q: self.wfile.write(cl.q.popleft())
                self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass
        finally:
            with clients_lock:
                if cl in clients: clients.remove(cl)


def main():
    threading.Thread(target=_producer_loop, daemon=True).start()
    print("Magic Cabinet brick 4 hub on http://localhost:%d/  (open two tabs)  Ctrl+C to stop" % PORT)
    try:
        http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


if __name__ == "__main__":
    main()
