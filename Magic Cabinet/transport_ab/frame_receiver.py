#!/usr/bin/env python3
"""
REQUEST/ACK receiver: models a browser <img> whose onload fetches the next frame.
Loop: GET /frame (server returns the NEWEST frame), process it (--slow ms), repeat.
Only one frame is ever in flight, so latency is bounded to ~one frame no matter
how slow the client is - it just pulls fewer, newer frames.
"""
import socket, time, struct, argparse
ap = argparse.ArgumentParser()
ap.add_argument("--slow-ms", type=float, default=0.0)
ap.add_argument("--secs", type=float, default=12.0)
ap.add_argument("--host", default="127.0.0.1")
ap.add_argument("--port", type=int, default=9900)
a = ap.parse_args()

s = socket.create_connection((a.host, a.port)); s.settimeout(3.0)
buf = b""
def readline():
    global buf
    while b"\r\n" not in buf:
        c = s.recv(65536)
        if not c: raise ConnectionError
        buf += c
    ln, buf = buf.split(b"\r\n", 1); return ln
def fill(n):
    global buf
    while len(buf) < n:
        c = s.recv(65536)
        if not c: raise ConnectionError
        buf += c

t0 = time.monotonic(); recs = []; seen = set(); stalled = False
try:
    while time.monotonic() - t0 < a.secs:
        s.sendall(b"GET /frame HTTP/1.1\r\nHost: x\r\nConnection: keep-alive\r\n\r\n")
        readline()                                   # status line
        clen = None
        while True:
            h = readline()
            if h == b"": break
            if h.lower().startswith(b"content-length:"): clen = int(h.split(b":",1)[1])
        fill(clen); body, buf = (lambda b=buf: (b[:clen], b[clen:]))()
        globals()["buf"] = buf
        seq, produced = struct.unpack("<QQ", body[:16])
        now = time.monotonic_ns()
        recs.append((seq, (now - produced)/1e9, time.monotonic())); seen.add(seq)
        if a.slow_ms: time.sleep(a.slow_ms/1000.0)
except (ConnectionError, OSError) as e:
    if isinstance(e, (socket.timeout, TimeoutError)): stalled = True
s.close()

if not recs:
    print("NO FRAMES"); raise SystemExit
dur = recs[-1][2] - recs[0][2]; seqs = [r[0] for r in recs]; span = max(seqs)-min(seqs)+1
first = [r[1] for r in recs if r[2]-recs[0][2] <= 1.0]
last = [r[1] for r in recs if recs[-1][2]-r[2] <= 1.0]
avg = lambda xs: sum(xs)/len(xs) if xs else 0
print("path=/frame (request/ack)  slow=%.0fms  dur=%.1fs" % (a.slow_ms, dur))
print("  frames received : %d   unique: %d" % (len(recs), len(seen)))
print("  seq span        : %d   dropped in-span: %d (%.0f%% reached us)"
      % (span, span-len(seen), 100.0*len(seen)/span))
print("  receiver fps     : %.1f" % (len(recs)/dur if dur>0 else 0))
print("  latency first 1s : %.0f ms" % (avg(first)*1000))
print("  latency last  1s : %.0f ms   %s" % (avg(last)*1000,
      "<-- GROWING" if avg(last) > avg(first)*3+0.3 else "(BOUNDED = graceful)"))
print("  max latency      : %.0f ms" % (max(r[1] for r in recs)*1000))
if stalled: print("  ** STALLED **")
