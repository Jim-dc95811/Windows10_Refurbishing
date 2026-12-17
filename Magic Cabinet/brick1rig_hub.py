#!/usr/bin/env python3
"""
Magic Cabinet - brick 1 RIG hub: the SAME proven brick-6 pipe, serving the MEASUREMENT viewer (brick1rig_viewer.html). Capture the known test clip full-screen; the viewer logs per-frame timing + flash-vs-beep drift.

Same proven capture + coalescing pipe as brick 5 (dxcam/DDA -> dirty tiles ->
4-connected coalescing -> one JPEG per region -> SSE), with the one thing the
pcap proved we were missing: FLOW CONTROL.

The freeze was never the network (one healthy connection the whole time, the
viewer's TCP window never even shrank). It was an UNBOUNDED per-client backlog:
under heavy motion the producer out-ran the viewer, the extra frames piled up,
latency grew without bound, and nothing ever shed it -> only a manual refresh
(a fresh connection + keyframe) recovered.

The fix here: each client's send queue is BOUNDED. A client that falls behind
is RESYNCED to the current whole frame with a single keyframe (drop-to-live),
instead of accumulating deltas it can't consume. A slow client then simply gets
whole-frame refreshes at its own pace (graceful MJPEG-like degradation), never a
backlog. Also: the full-frame keyframe is encoded only when someone actually
needs it (join or resync), not every frame -> a real producer-CPU win under
motion; and the capture loop is guarded so one bad grab/encode can't kill it.

Serves brick1rig_viewer.html (the self-healing viewer). Run ON the VM:
    python brick6_vm_hub.py
Deps already on the VM: dxcam, opencv-python (cv2), numpy.
"""
import http.server, threading, time, base64, json, os, sys
from collections import deque
try:
    import dxcam, cv2, numpy as np
except ImportError as e:
    print("brick 6 needs dxcam + opencv-python + numpy:", e); sys.exit(1)

TILE = 40
PORT = 8810
JPEG_Q = 70
CAP_FRAMES = 3          # per-client backlog cap; beyond this we resync to a keyframe
HERE = os.path.dirname(os.path.abspath(__file__))

cam = dxcam.create(output_color="BGR")     # BGR = cv2-native, correct colors on imencode

# learn the desktop resolution from the first real frame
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
latest = [_first]                 # most-recent BGR frame (reference) for keyframe encode
stats = {"frame": 0, "regions": 0, "bytes": 0, "resyncs": 0, "t0": time.time()}


class _Client:
    __slots__ = ("q", "ev", "behind")
    def __init__(self):
        self.q = deque(); self.ev = threading.Event(); self.behind = 0


def _sse(event, obj):
    return "event: %s\ndata: %s\n\n" % (event, json.dumps(obj))


def _jpeg(bgr):
    ok, buf = cv2.imencode(".jpg", bgr, [int(cv2.IMWRITE_JPEG_QUALITY), JPEG_Q])
    return buf.tobytes() if ok else b""


def _components(dirty):
    """4-connected components over the COLS x ROWS dirty grid -> tile-bboxes.
    Separate moving regions stay separate (cursor + video window = two rects)."""
    seen = [False] * (COLS * ROWS); out = []
    for s in range(COLS * ROWS):
        if not dirty[s] or seen[s]:
            continue
        stack = [s]; seen[s] = True
        minc = maxc = s % COLS; minr = maxr = s // COLS
        while stack:
            k = stack.pop(); c = k % COLS; r = k // COLS
            if c < minc: minc = c
            if c > maxc: maxc = c
            if r < minr: minr = r
            if r > maxr: maxr = r
            for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nc, nr = c + dc, r + dr
                if 0 <= nc < COLS and 0 <= nr < ROWS:
                    nk = nr * COLS + nc
                    if dirty[nk] and not seen[nk]:
                        seen[nk] = True; stack.append(nk)
        out.append((minc, minr, maxc, maxr))
    return out


def _keyframe_payload(fnum, t):
    """The whole current frame as ONE rect + frameEnd. Used for join and for
    resyncing a client that fell behind (drop-to-live, no stale pixels)."""
    bgr = latest[0]
    if bgr is None:
        return None
    d = base64.b64encode(_jpeg(bgr)).decode()
    return (_sse("rect", {"f": fnum, "x": 0, "y": 0, "w": W, "h": H, "d": d})
            + _sse("frameEnd", {"f": fnum, "t": t})).encode()


def _producer_loop():
    last_send = time.time()
    while True:
        try:
            frame = cam.grab()                 # None when nothing changed on the desktop
            if frame is None:
                # A static screen legitimately sends NO frames (that's the efficiency win) - but
                # emit a ~1 Hz heartbeat so the viewer's stall-watchdog never mistakes "nothing
                # changed" (e.g. a PAUSED video) for "stream dead" and reset. A truly dead link
                # sends no heartbeats, so the watchdog still catches a real drop.
                if time.time() - last_send > 1.0:
                    hb = _sse("frameEnd", {"f": stats["frame"],
                                           "t": round((time.time() - stats["t0"]) * 1000)}).encode()
                    with clients_lock:
                        for cl in clients:
                            cl.q.append(hb); cl.ev.set()
                    last_send = time.time()
                time.sleep(0.005); continue
            latest[0] = frame
            t = round((time.time() - stats["t0"]) * 1000); fnum = stats["frame"]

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
                d = base64.b64encode(_jpeg(frame[y0:y1, x0:x1])).decode()
                parts.append(_sse("rect", {"f": fnum, "x": x0, "y": y0,
                                           "w": x1 - x0, "h": y1 - y0, "d": d}))
                stats["regions"] += 1
            parts.append(_sse("frameEnd", {"f": fnum, "t": t}))
            delta = ("".join(parts)).encode()

            # Encode a resync keyframe at most ONCE per iteration, and only if a
            # client is actually behind (keeps CPU off the keyframe otherwise).
            with clients_lock:
                anyone_behind = any(len(cl.q) >= CAP_FRAMES for cl in clients)
            key = _keyframe_payload(fnum, t) if anyone_behind else None

            with clients_lock:
                for cl in clients:
                    if len(cl.q) >= CAP_FRAMES and key is not None:
                        cl.q.clear(); cl.q.append(key)          # drop-to-live
                        cl.behind += 1; stats["resyncs"] += 1
                    else:
                        cl.q.append(delta)
                    cl.ev.set()

            stats["bytes"] += len(delta); stats["frame"] += 1
            last_send = time.time()
            time.sleep(1 / 30)                 # cap ~30 fps; buffer absorbs the rest
        except Exception:
            # one bad grab/encode must never kill the producer thread
            time.sleep(0.01)


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_GET(self):
        if self.path == "/" or self.path.startswith("/viewer"):
            return self._file("brick1rig_viewer.html", "text/html")
        if self.path == "/stats":
            el = max(1e-6, time.time() - stats["t0"])
            with clients_lock: n = len(clients)
            body = json.dumps({"frame": stats["frame"], "fps": round(stats["frame"] / el, 1),
                               "avg_regions_per_frame": round(stats["regions"] / max(1, stats["frame"]), 2),
                               "resyncs": stats["resyncs"], "viewers": n,
                               "per_viewer_mbps": round(stats["bytes"] / el * 8 / 1e6, 2),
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
            return self.send_error(404, "put brick1rig_viewer.html next to this script")
        self.send_response(200); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)

    def _stream(self):
        self.send_response(200); self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache"); self.end_headers()
        cl = _Client()
        with clients_lock: clients.append(cl)
        try:
            t = round((time.time() - stats["t0"]) * 1000)
            self.wfile.write(_sse("config", {"w": W, "h": H, "fps": 30}).encode())
            kf = _keyframe_payload(stats["frame"], t)     # full current frame on join
            if kf:
                self.wfile.write(kf)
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
    print("Magic Cabinet brick 1 RIG (measurement) on http://localhost:%d/  (also this VM's LAN IP)  Ctrl+C to stop" % PORT)
    try:
        http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


if __name__ == "__main__":
    main()
