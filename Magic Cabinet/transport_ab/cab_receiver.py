#!/usr/bin/env python3
"""
Cabinet transport A/B - RECEIVER. Plays the weak Win10 client.

Connects to the sender's /mjpeg or /sse, parses frames, pulls each frame's
(seq, produced_ns) out of its first 16 bytes, and after recording each frame
sleeps --slow ms to simulate a client that processes each frame slowly (the
weak receiver whose socket backs up). Reports, over the run:

  received / unique / dropped (gaps in seq)
  effective fps at the receiver
  LATENCY = recv - produced, reported as first vs last-second average
            -> if it GROWS without bound = compounding stall (the bug);
               if it stays bounded = graceful drop-to-live (the fix).
"""
import socket, time, struct, sys, json, base64, argparse

ap = argparse.ArgumentParser()
ap.add_argument("--path", required=True, choices=["/mjpeg", "/mjpeg_drop", "/sse"])
ap.add_argument("--slow-ms", type=float, default=0.0)
ap.add_argument("--secs", type=float, default=20.0)
ap.add_argument("--host", default="127.0.0.1")
ap.add_argument("--port", type=int, default=9900)
a = ap.parse_args()

s = socket.create_connection((a.host, a.port))
s.settimeout(3.0)      # a true stall (no bytes for 3s) ends the run + reports, never hangs
stalled = [False]
s.sendall(("GET %s HTTP/1.1\r\nHost: %s\r\nConnection: keep-alive\r\n\r\n"
           % (a.path, a.host)).encode())
buf = b""

def fill(n):
    global buf
    while len(buf) < n:
        chunk = s.recv(65536)
        if not chunk:
            raise ConnectionError("closed")
        buf += chunk

def readline():
    global buf
    while b"\r\n" not in buf:
        chunk = s.recv(65536)
        if not chunk:
            raise ConnectionError("closed")
        buf += chunk
    line, buf = buf.split(b"\r\n", 1)
    return line

# skip HTTP response headers
while True:
    ln = readline()
    if ln == b"":
        break

t0 = time.monotonic()
recs = []          # (seq, latency_s, recv_mono)
seen = set()

def record(seq, produced_ns):
    now = time.monotonic_ns()
    recs.append((seq, (now - produced_ns) / 1e9, time.monotonic()))
    seen.add(seq)
    if a.slow_ms:
        time.sleep(a.slow_ms / 1000.0)

try:
    if a.path != "/sse":
        while time.monotonic() - t0 < a.secs:
            ln = readline()
            if not ln.startswith(b"--frame"):
                continue
            clen = None
            while True:
                h = readline()
                if h == b"":
                    break
                if h.lower().startswith(b"content-length:"):
                    clen = int(h.split(b":", 1)[1].strip())
            fill(clen)
            body, buf_rest = buf[:clen], buf[clen:]
            globals()["buf"] = buf_rest
            seq, produced = struct.unpack("<QQ", body[:16])
            record(seq, produced)
    else:  # /sse
        while time.monotonic() - t0 < a.secs:
            ln = readline()
            if ln.startswith(b"data: ") and b'"d"' in ln:
                obj = json.loads(ln[6:].decode())
                raw = base64.b64decode(obj["d"])
                seq, produced = struct.unpack("<QQ", raw[:16])
                record(seq, produced)
except (ConnectionError, OSError) as e:
    if isinstance(e, (socket.timeout, TimeoutError)):
        stalled[0] = True

s.close()

if not recs:
    print("NO FRAMES RECEIVED"); sys.exit()

dur = recs[-1][2] - recs[0][2]
seqs = [r[0] for r in recs]
span = max(seqs) - min(seqs) + 1
dropped = span - len(seen)
fps = len(recs) / dur if dur > 0 else 0
# latency: first 1s avg vs last 1s avg
first_lat = [r[1] for r in recs if r[2] - recs[0][2] <= 1.0]
last_lat = [r[1] for r in recs if recs[-1][2] - r[2] <= 1.0]
avg = lambda xs: sum(xs) / len(xs) if xs else 0
print("path=%s  slow=%.0fms  dur=%.1fs" % (a.path, a.slow_ms, dur))
print("  frames received : %d   unique: %d" % (len(recs), len(seen)))
print("  seq span        : %d  (min %d .. max %d)" % (span, min(seqs), max(seqs)))
print("  dropped in-span  : %d  (%.0f%% of produced reached us)"
      % (dropped, 100.0 * len(seen) / span))
print("  receiver fps     : %.1f" % fps)
print("  latency first 1s : %.0f ms" % (avg(first_lat) * 1000))
print("  latency last  1s : %.0f ms   %s"
      % (avg(last_lat) * 1000,
         "<-- GROWING = compounding stall" if avg(last_lat) > avg(first_lat) * 3 + 0.3
         else "(bounded = graceful)"))
print("  max latency      : %.0f ms" % (max(r[1] for r in recs) * 1000))
if stalled[0]:
    print("  ** STREAM STALLED ** no bytes for 3s -> receiver gave up (hard stall)")
