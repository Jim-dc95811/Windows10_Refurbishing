#!/usr/bin/env python3
# Maintainer self-test for the v9 relay. Not shipped in the package.
# Proves: (A) RAM stays bounded (purge works), (B) a viewer connected at the start gets the
# whole stream byte-identical, (C) a restart ends a live feed, (D) a mid-session joiner gets
# header + the live-edge window (not from piece 0), bounded.
import os, sys, time, threading, http.client
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "System Files")
sys.path.insert(0, HERE)
import relay_server as R

PORT = 8831
fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

def post(path, body=b""):
    c = http.client.HTTPConnection("127.0.0.1", PORT, timeout=5)
    c.request("POST", path, body=body); c.getresponse().read(); c.close()

def read_feed(nbytes, out, done):
    c = http.client.HTTPConnection("127.0.0.1", PORT, timeout=5)
    c.request("GET", "/feed"); r = c.getresponse()
    buf = b""
    try:
        while len(buf) < nbytes:
            chunk = r.read(min(4096, nbytes - len(buf)))
            if not chunk: break           # EOF = feed closed
            buf += chunk
    except Exception:
        pass
    out.append(buf); done.set(); c.close()

# ---- (A) purge / bounded RAM : direct unit test on the Broadcast class ----
bc = R.Broadcast(); bc.start()
for i in range(500):
    bc.put(i, bytes([i % 251]) * 20)
check("A bounded RAM (<= window+header)", len(bc.pieces) <= R.WINDOW_PIECES + 1)
check("A header pinned (piece 0 kept)", bc.header is not None and 0 in bc.pieces)
check("A oldest purged (seq 1 gone)", 1 not in bc.pieces and bc.newest == 499)

# ---- start the real server for the live tests ----
srv = R.S((R.HOST, PORT), R.H); threading.Thread(target=srv.serve_forever, daemon=True).start()
time.sleep(0.2)

# ---- (B) start-viewer gets the whole stream byte-identical ----
R.BC.start()                              # fresh session (also covers /start via the object)
N = 20                                    # < window, so nothing is purged before the viewer reads
pieces = [bytes([100 + i]) * 50 for i in range(N)]
expected = b"".join(pieces)
out, done = [], threading.Event()
t = threading.Thread(target=read_feed, args=(len(expected), out, done), daemon=True); t.start()
time.sleep(0.2)                           # let the feed connect and block on header
for i, p in enumerate(pieces):
    post("/chunk?seq=%d" % i, p); time.sleep(0.01)
done.wait(5)
check("B start-viewer stream byte-identical", out and out[0] == expected)

# ---- (C) a restart ends a live feed ----
out2, done2 = [], threading.Event()
t2 = threading.Thread(target=read_feed, args=(10_000_000, out2, done2), daemon=True); t2.start()
time.sleep(0.2)
post("/start")                            # new session -> stale feed must end (EOF)
ended = done2.wait(3)
check("C restart ends the live feed", ended)

# ---- (D) mid-session joiner gets header + live edge, not piece 0's body ----
R.BC.start()
hdr = b"HDR" + bytes([0]) * 40
post("/chunk?seq=0", hdr)
for i in range(1, 101):
    post("/chunk?seq=%d" % i, b"P%03d" % i + bytes([i % 7]) * 30)
start = R.BC.window_start()               # should be 71 with a 30s window and newest=100
out3, done3 = [], threading.Event()
# header(43) + first body piece(34) = 77 bytes is enough to identify the join point
t3 = threading.Thread(target=read_feed, args=(77, out3, done3), daemon=True); t3.start()
done3.wait(3)
got = out3[0] if out3 else b""
check("D joiner gets header first", got[:43] == hdr)
check("D joiner starts at live-edge window (seq %d)" % start, got[43:47] == (b"P%03d" % start))

srv.shutdown()
print("\n" + ("ALL PASS" if not fails else "FAILURES: " + ", ".join(fails)))
sys.exit(1 if fails else 0)
