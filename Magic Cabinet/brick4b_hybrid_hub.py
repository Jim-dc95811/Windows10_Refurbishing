#!/usr/bin/env python3
"""
Magic Cabinet - brick 4b: the production-shaped HYBRID pipe (contract v2).

Bricks 1-4 proved the mechanism with a fixed tile grid and per-tile encoding (the heaviest form).
Brick 3c measured that COALESCING dirty tiles into one region JPEG is ~6.8x smaller. This brick
builds that into the live pipe:

  capture -> find dirty tiles (hash) -> COALESCE into connected dirty REGIONS -> one JPEG per region
  -> SSE {x,y,w,h,jpeg} updates -> viewer drawImage(region, x, y) from behind the buffer -> N viewers.

Wire-format v2: the fixed-tile `{col,row}` of brick 1 generalizes to arbitrary `{x,y,w,h}` regions.
The tile grid survives ONLY as the producer's internal change-detector; the wire + viewer are now
rectangle-based -- which is also the shape DDA hands you natively (brick 3b), so the coalescing +
the rect viewer here carry straight to the real OS-capture producer. Only the hash dirty-detector
gets replaced by DDA's dirty-rects.

Run:  python3 brick4b_hybrid_hub.py [url-or-file]   (default: the video-in-a-window scene)
      needs Pillow + Playwright chromium.  Open http://localhost:8810/ in two tabs.
"""
import http.server, threading, time, io, base64, json, os, sys
from collections import deque
try:
    from PIL import Image
    from playwright.sync_api import sync_playwright
except ImportError:
    print("needs Pillow + Playwright:  pip install pillow playwright && playwright install chromium"); sys.exit(1)

W, H, TILE = 1280, 720, 40
PORT = 8810
JPEG_Q = 70
HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = sys.argv[1] if len(sys.argv) > 1 else "file://" + os.path.join(HERE, "brick3_scene_window.html")
COLS, ROWS = W // TILE, H // TILE

clients = []; clients_lock = threading.Lock()
last_hash = [None] * (COLS * ROWS)
last_full = {"jpeg": None}                 # most recent full-frame JPEG, for keyframe on join
stats = {"frame": 0, "regions_total": 0, "payload_bytes": 0, "t0": time.time()}


class _Client:
    def __init__(self): self.q = deque(); self.ev = threading.Event()


def _sse(event, obj):
    return f"event: {event}\ndata: {json.dumps(obj)}\n\n"


def _jpeg(im):
    b = io.BytesIO(); im.save(b, "JPEG", quality=JPEG_Q); return b.getvalue()


def _components(dirty):
    """Connected-components (4-conn) over the COLS x ROWS dirty-tile grid -> list of tile-bboxes.
    Separate moving regions stay separate (two windows -> two rects), so we never blow one tiny
    change up into a full-screen bbox. This is also how you'd merge DDA's dirty-rects."""
    seen = [False] * (COLS * ROWS); out = []
    for s in range(COLS * ROWS):
        if not dirty[s] or seen[s]:
            continue
        stack = [s]; seen[s] = True
        minc = maxc = s % COLS; minr = maxr = s // COLS
        while stack:
            k = stack.pop(); c = k % COLS; r = k // COLS
            minc, maxc, minr, maxr = min(minc, c), max(maxc, c), min(minr, r), max(maxr, r)
            for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nc, nr = c + dc, r + dr
                if 0 <= nc < COLS and 0 <= nr < ROWS:
                    nk = nr * COLS + nc
                    if dirty[nk] and not seen[nk]:
                        seen[nk] = True; stack.append(nk)
        out.append((minc, minr, maxc, maxr))
    return out


def _producer_loop():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto(TARGET); pg.wait_for_timeout(400)
        print("capturing:", TARGET)
        while True:
            tick = time.time(); t = tick - stats["t0"]; frame = stats["frame"]
            img = Image.open(io.BytesIO(pg.screenshot())).convert("RGB").resize((W, H))
            dirty = [False] * (COLS * ROWS)
            for r in range(ROWS):
                for c in range(COLS):
                    h = hash(img.crop((c*TILE, r*TILE, c*TILE+TILE, r*TILE+TILE)).tobytes())
                    idx = r*COLS + c
                    if h != last_hash[idx]:
                        last_hash[idx] = h; dirty[idx] = True
            parts = []
            for (minc, minr, maxc, maxr) in _components(dirty):
                x, y = minc*TILE, minr*TILE
                w, hh = (maxc-minc+1)*TILE, (maxr-minr+1)*TILE
                data = _jpeg(img.crop((x, y, x+w, y+hh)))     # ONE JPEG per coalesced region
                parts.append(_sse("rect", {"f": frame, "x": x, "y": y, "w": w, "h": hh,
                                           "d": base64.b64encode(data).decode()}))
                stats["regions_total"] += 1
            last_full["jpeg"] = _jpeg(img)                     # keep a full-frame for late joiners
            parts.append(_sse("frameEnd", {"f": frame, "t": round(t*1000)}))
            payload = "".join(parts).encode()
            with clients_lock:
                for cl in clients: cl.q.append(payload); cl.ev.set()
            stats["payload_bytes"] += len(payload); stats["frame"] += 1


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_GET(self):
        if self.path == "/" or self.path.startswith("/viewer"):
            return self._file("brick4b_viewer.html", "text/html")
        if self.path == "/stats":
            el = max(1e-6, time.time() - stats["t0"])
            with clients_lock: n = len(clients)
            body = json.dumps({"frame": stats["frame"], "fps": round(stats["frame"]/el, 1),
                               "avg_regions_per_frame": round(stats["regions_total"]/max(1, stats["frame"]), 2),
                               "viewers": n, "per_viewer_mbps": round(stats["payload_bytes"]/el*8/1e6, 2)}).encode()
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
            self.wfile.write(_sse("config", {"w": W, "h": H, "fps": 30}).encode())
            if last_full["jpeg"]:                              # keyframe = the whole frame as one rect
                self.wfile.write(_sse("rect", {"f": stats["frame"], "x": 0, "y": 0, "w": W, "h": H,
                                               "d": base64.b64encode(last_full["jpeg"]).decode()}).encode())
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
    print("Magic Cabinet brick 4b (hybrid/coalesced) on http://localhost:%d/  Ctrl+C to stop" % PORT)
    try:
        http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


if __name__ == "__main__":
    main()
