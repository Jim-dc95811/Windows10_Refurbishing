#!/usr/bin/env python3
"""
Magic Cabinet - brick 3b MEASURE: an INSTRUMENTED producer to find what stalls it.

Brick 1 (the known-input rig) proved the stutter is the PRODUCER on the VM stalling
to ~0 fps for 1-3 s at a time, NOT the viewer and NOT the network. A sandbox benchmark
then proved the per-tile Python hash is only ~1 ms/frame -- so it is NOT the hash.
This build times EVERY producer stage per frame so a LOOPBACK run on the VM (no network,
no viewer needed) names the real culprit:

    grab   = cam.grab()                 <- if this is the seconds, DDA/virtual-display stalls
    hash   = per-tile dirty detect      <- (benchmark says ~1 ms; confirm on the VM)
    coal   = 4-connected coalescing
    enc    = cv2 JPEG per region        <- big region = big encode
    unacct = interval - stages - sleep  <- if THIS is the seconds, the thread was PREEMPTED
                                           (CPU starved by the full-screen video decoder)

It prints a rolling readout every 2 s and writes producer_log.csv next to the script.
The producer runs even with ZERO viewers, so loopback needs nothing but this script +
the clip playing full-screen on the VM.

Run REAL on the VM:   python brick3b_measure_hub.py      (deps: dxcam, opencv-python, numpy)
Self-test (here):     python3 brick3b_measure_hub.py --selftest   (mock capture, injected stalls)
"""
import http.server, threading, time, base64, json, os, sys, csv
from collections import deque

TILE = 40
PORT = 8810
JPEG_Q = 70
HERE = os.path.dirname(os.path.abspath(__file__))
SELFTEST = "--selftest" in sys.argv

try:
    import numpy as np
except ImportError:
    print("needs numpy"); sys.exit(1)
if not SELFTEST:
    try:
        import cv2
    except ImportError:
        print("brick 3b needs opencv-python (cv2) + dxcam on the VM"); sys.exit(1)


def _jpeg(bgr):
    if SELFTEST:
        return bytes(min(len(bgr.tobytes()), 2000))        # stand-in: cheap, deterministic
    ok, buf = cv2.imencode(".jpg", bgr, [int(cv2.IMWRITE_JPEG_QUALITY), JPEG_Q])
    return buf.tobytes() if ok else b""


def _sse(event, obj):
    return "event: %s\ndata: %s\n\n" % (event, json.dumps(obj))


# ---- capture source -----------------------------------------------------------
class MockCam:
    """Synthetic 1280x720 BGR frames with a moving band, plus injectable stalls so the
    self-test can prove the instrumentation attributes a stall to the right stage."""
    def __init__(self):
        self.W, self.H, self.n = 1280, 720, 0
        self.base = np.zeros((self.H, self.W, 3), dtype=np.uint8)
    def grab(self):
        self.n += 1
        if self.n == 30:                     # inject a GRAB stall (simulated DDA block)
            time.sleep(0.8)
        f = self.base.copy()
        ph = (self.n * 7) % 255
        f[400:720, :, :] = (np.arange(self.W, dtype=np.uint8)[None, :, None] + ph)  # moving band
        return f


def open_capture():
    if SELFTEST:
        c = MockCam(); return c, c.W, c.H
    import dxcam
    cam = dxcam.create(output_color="BGR")
    first = None
    for _ in range(200):
        first = cam.grab()
        if first is not None:
            break
        time.sleep(0.02)
    if first is None:
        print("capture returned no frame - is the VM display active?"); sys.exit(1)
    return cam, first.shape[1], first.shape[0]


cam, W, H = open_capture()
COLS = (W + TILE - 1) // TILE
ROWS = (H + TILE - 1) // TILE
last_hash = [None] * (COLS * ROWS)
latest = [None]
clients = []; clients_lock = threading.Lock()
stats = {"frame": 0, "t0": time.time()}
rec = []                                      # per-frame timing rows (also -> CSV)
TARGET_DT = 1.0 / 30


class _Client:
    __slots__ = ("q", "ev")
    def __init__(self): self.q = deque(); self.ev = threading.Event()


def _components(dirty):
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


def _producer_loop(max_frames=None, inject_preempt=None):
    pc = time.perf_counter
    prev_start = pc()
    prev_work_end = None                       # when the previous frame finished all work (before its sleep)
    roll = {"n": 0, "grab": 0.0, "hash": 0.0, "coal": 0.0, "enc": 0.0, "unacct": 0.0,
            "stalls": 0, "worst_stage": "-", "worst": 0.0, "t": time.time()}
    while True:
        t_start = pc()
        interval = (t_start - prev_start) * 1000       # full frame period (start-to-start)
        prev_start = t_start
        # unacct = time the thread was NOT running between frames, beyond the intended sleep.
        # Measured from the PREVIOUS frame's work-end to this start, so a slow grab/encode in the
        # prior frame can't leak into it -- only a real preemption (CPU starvation) shows here.
        if prev_work_end is not None:
            unacct = max(0.0, (t_start - prev_work_end) * 1000 - TARGET_DT * 1000)
        else:
            unacct = 0.0

        t0 = pc(); frame = cam.grab(); grab_ms = (pc() - t0) * 1000
        if frame is None:
            time.sleep(0.005); continue
        latest[0] = frame

        t0 = pc()
        dirty = [False] * (COLS * ROWS)
        for r in range(ROWS):
            y0 = r * TILE; y1 = min(H, y0 + TILE)
            for c in range(COLS):
                x0 = c * TILE; x1 = min(W, x0 + TILE)
                h = hash(frame[y0:y1, x0:x1].tobytes())
                idx = r * COLS + c
                if h != last_hash[idx]:
                    last_hash[idx] = h; dirty[idx] = True
        hash_ms = (pc() - t0) * 1000

        t0 = pc(); regions = _components(dirty); coal_ms = (pc() - t0) * 1000

        t0 = pc()
        parts = []
        for (minc, minr, maxc, maxr) in regions:
            x0 = minc * TILE; y0 = minr * TILE
            x1 = min(W, (maxc + 1) * TILE); y1 = min(H, (maxr + 1) * TILE)
            d = base64.b64encode(_jpeg(frame[y0:y1, x0:x1])).decode()
            parts.append(_sse("rect", {"f": stats["frame"], "x": x0, "y": y0,
                                       "w": x1 - x0, "h": y1 - y0, "d": d}))
        enc_ms = (pc() - t0) * 1000

        t = round((time.time() - stats["t0"]) * 1000)
        parts.append(_sse("frameEnd", {"f": stats["frame"], "t": t}))
        delta = ("".join(parts)).encode()
        with clients_lock:
            for cl in clients:
                cl.q.append(delta); cl.ev.set()
        prev_work_end = pc()                       # all work done; what follows is sleep (+ any preemption)

        row = {"f": stats["frame"], "ms": round((time.time()-stats["t0"])*1000),
               "interval": round(interval, 1), "grab": round(grab_ms, 1), "hash": round(hash_ms, 1),
               "coal": round(coal_ms, 1), "enc": round(enc_ms, 1), "unacct": round(unacct, 1),
               "regions": len(regions)}
        rec.append(row)
        stats["frame"] += 1

        # rolling accounting
        roll["n"] += 1
        for k in ("grab", "hash", "coal", "enc", "unacct"):
            roll[k] += row[k]
        if interval > 500 and stats["frame"] > 1:
            roll["stalls"] += 1
            cand = {"grab": grab_ms, "hash": hash_ms, "coal": coal_ms, "enc": enc_ms, "unacct": unacct}
            st = max(cand, key=cand.get)
            if cand[st] > roll["worst"]:
                roll["worst"] = cand[st]; roll["worst_stage"] = st
        if time.time() - roll["t"] >= 2.0 and roll["n"]:
            el = time.time() - roll["t"]; n = roll["n"]
            print("[prod] %.1f fps | avg ms grab %.1f hash %.1f coal %.1f enc %.1f unacct %.1f | "
                  "stalls %d (worst %s %.0fms) | last-frame regions %d"
                  % (n/el, roll["grab"]/n, roll["hash"]/n, roll["coal"]/n, roll["enc"]/n,
                     roll["unacct"]/n, roll["stalls"], roll["worst_stage"], roll["worst"], row["regions"]),
                  flush=True)
            roll = {"n": 0, "grab": 0.0, "hash": 0.0, "coal": 0.0, "enc": 0.0, "unacct": 0.0,
                    "stalls": 0, "worst_stage": "-", "worst": 0.0, "t": time.time()}
            try:
                with open(os.path.join(HERE, "producer_log.csv"), "w", newline="") as fp:
                    w = csv.DictWriter(fp, fieldnames=list(rec[0].keys())); w.writeheader(); w.writerows(rec)
            except OSError:
                pass

        if inject_preempt and stats["frame"] in inject_preempt:
            time.sleep(0.8)                   # simulated CPU preemption (time lost outside any stage)
        if max_frames and stats["frame"] >= max_frames:
            return
        time.sleep(TARGET_DT)


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path == "/" or self.path.startswith("/viewer"):
            return self._file("brick1rig_viewer.html", "text/html")
        if self.path == "/stats":
            el = max(1e-6, time.time() - stats["t0"])
            body = json.dumps({"frame": stats["frame"], "fps": round(stats["frame"]/el, 1)}).encode()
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
            self.wfile.write(_sse("config", {"w": W, "h": H, "fps": 30}).encode()); self.wfile.flush()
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
    print("brick 3b MEASURE on http://localhost:%d/  (loopback needs no viewer) Ctrl+C to stop" % PORT, flush=True)
    try:
        http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


def selftest():
    print("self-test: mock capture; a GRAB stall (~0.8s) injected in cam.grab(), a PREEMPT")
    print("           stall (~0.8s) injected between frames. The instrument must attribute each")
    print("           to the RIGHT stage (grab vs unacct), which is the whole job on the VM.")
    _producer_loop(max_frames=90, inject_preempt={60})
    import statistics
    # don't assume exact frame numbers (the mock grab counter leads stats['frame'] by one, and a
    # preempt sleep lands in the NEXT frame's interval) -> find where each stall actually registered
    gmax = max(rec, key=lambda r: r["grab"])
    umax = max(rec, key=lambda r: r["unacct"])
    ok_grab = gmax["grab"] > 700
    ok_pre  = umax["unacct"] > 700
    ok_distinct = gmax["f"] != umax["f"]                       # the two stalls are told apart
    normal = [r for r in rec if r["f"] not in (0, gmax["f"], umax["f"])]
    worst_normal_grab = max(r["grab"] for r in normal)
    worst_normal_unacct = max(r["unacct"] for r in normal)
    med_hash = statistics.median(r["hash"] for r in normal)
    ok_clean = worst_normal_grab < 200 and worst_normal_unacct < 200   # normal frames don't false-flag
    print("  GRAB stall landed at frame %d: grab_ms=%.0f   (expect >700)         -> %s"
          % (gmax["f"], gmax["grab"], "PASS" if ok_grab else "FAIL"))
    print("  PREEMPT stall landed at frame %d: unacct_ms=%.0f (expect >700)       -> %s"
          % (umax["f"], umax["unacct"], "PASS" if ok_pre else "FAIL"))
    print("  attributed to DIFFERENT frames/stages (grab vs unacct)               -> %s"
          % ("PASS" if ok_distinct else "FAIL"))
    print("  normal frames stay small: worst grab %.0f / unacct %.0f ms, median hash %.2f -> %s"
          % (worst_normal_grab, worst_normal_unacct, med_hash, "PASS" if ok_clean else "FAIL"))
    print("RESULT:", "ALL PASS" if (ok_grab and ok_pre and ok_distinct and ok_clean) else "FAIL")


if __name__ == "__main__":
    if SELFTEST: selftest()
    else: main()
