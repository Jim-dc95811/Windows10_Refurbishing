#!/usr/bin/env python3
"""
Magic Cabinet - brick 5: REAL VM-desktop capture -> coalesced mirror -> browser viewer.

This is brick 4b's proven pipe (dirty-rectangles + connected-components coalescing + JPEG + SSE
+ buffered viewer) with ONE change: the producer now captures the VM's ACTUAL desktop with
dxcam (DXGI Desktop Duplication) instead of a headless browser screenshot. Everything downstream
of the capture call is the already-proven mirror.

Runs ON the Win11 VM. Open http://localhost:8810/ in a browser on the VM (loopback proof), or
http://<this-VM's-LAN-IP>:8810/ from the Win10 / host, to see the VM's screen mirrored live.

Deps (all already installed on the VM): dxcam, opencv-python (cv2), numpy. No Pillow needed.
Run:  python brick5_vm_hub.py
"""
import http.server, threading, time, base64, json, os, sys
from collections import deque
try:
    import dxcam, cv2, numpy as np
except ImportError as e:
    print("brick 5 needs dxcam + opencv-python + numpy:", e); sys.exit(1)

TILE = 40
PORT = 8810
JPEG_Q = 70
HERE = os.path.dirname(os.path.abspath(__file__))

cam = dxcam.create(output_color="BGR")     # BGR = cv2-native, so cv2.imencode writes correct colors

# grab the first real frame to learn the desktop resolution
_first = None
for _ in range(200):
    _first = cam.grab()
    if _first is not None:
        break
    time.sleep(0.02)
if _first is None:
    print("capture returned no frame - is the VM display active?"); sys.exit(1)
H, W = _first.shape[:2]
COLS = (W + TILE - 1) // TILE
ROWS = (H + TILE - 1) // TILE
print("capturing the VM desktop at %dx%d (%d tiles)" % (W, H, COLS * ROWS))

clients = []; clients_lock = threading.Lock()
last_hash = [None] * (COLS * ROWS)
last_full = {"jpeg": None}
stats = {"frame": 0, "regions_total": 0, "payload_bytes": 0, "t0": time.time()}


class _Client:
    def __init__(self): self.q = deque(); self.ev = threading.Event()


def _sse(event, obj):
    return f"event: {event}\ndata: {json.dumps(obj)}\n\n"


def _jpeg(bgr):
    ok, buf = cv2.imencode(".jpg", bgr, [int(cv2.IMWRITE_JPEG_QUALITY), JPEG_Q])
    return buf.tobytes() if ok else b""


def _components(dirty):
    """4-connected components over the COLS x ROWS dirty grid -> list of tile-bboxes.
    Separate moving regions stay separate (a cursor + a video window = two rects)."""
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
    global last_full
    while True:
        frame = cam.grab()                 # None when nothing changed on the desktop
        if frame is None:
            time.sleep(0.005); continue
        t = time.time() - stats["t0"]; fnum = stats["frame"]
        dirty = [False] * (COLS * ROWS)
        for r in range(ROWS):
            y0 = r * TILE; y1 = min(H, y0 + TILE)
            for c in range(COLS):
                x0 = c * TILE; x1 = min(W, x0 + TILE)
                h = hash(frame[y0:y1, x0:x1].tobytes())
                idx = r * COLS + c
                if h != last_hash[idx]:
                    last_hash[idx] = h; dirty[idx] = True
        parts = []
        for (minc, minr, maxc, maxr) in _components(dirty):
            x0 = minc * TILE; y0 = minr * TILE
            x1 = min(W, (maxc + 1) * TILE); y1 = min(H, (maxr + 1) * TILE)
            data = _jpeg(frame[y0:y1, x0:x1])          # one JPEG per coalesced region
            parts.append(_sse("rect", {"f": fnum, "x": x0, "y": y0, "w": x1 - x0, "h": y1 - y0,
                                       "d": base64.b64encode(data).decode()}))
            stats["regions_total"] += 1
        last_full = {"jpeg": _jpeg(frame)}             # whole frame for late joiners
        parts.append(_sse("frameEnd", {"f": fnum, "t": round(t * 1000)}))
        payload = "".join(parts).encode()
        with clients_lock:
            for cl in clients: cl.q.append(payload); cl.ev.set()
        stats["payload_bytes"] += len(payload); stats["frame"] += 1
        time.sleep(1 / 30)                              # cap ~30 fps; buffer absorbs the rest


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_GET(self):
        if self.path == "/" or self.path.startswith("/viewer"):
            return self._file("brick4b_viewer.html", "text/html")   # same contract -> reuse brick 4b viewer
        if self.path == "/stats":
            el = max(1e-6, time.time() - stats["t0"])
            with clients_lock: n = len(clients)
            body = json.dumps({"frame": stats["frame"], "fps": round(stats["frame"]/el, 1),
                               "avg_regions_per_frame": round(stats["regions_total"]/max(1, stats["frame"]), 2),
                               "viewers": n, "per_viewer_mbps": round(stats["payload_bytes"]/el*8/1e6, 2),
                               "w": W, "h": H}).encode()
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
            return self.send_error(404, "put brick4b_viewer.html next to this script")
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
            if last_full["jpeg"]:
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
    print("Magic Cabinet brick 5 (real VM capture) on http://localhost:%d/  (also reachable at this VM's LAN IP)  Ctrl+C to stop" % PORT)
    try:
        http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


if __name__ == "__main__":
    main()
