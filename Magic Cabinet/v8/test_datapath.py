import subprocess, time, threading, hashlib, urllib.request, os, sys, signal

SRV = "/home/claude/magic_cabinet_v8/System Files/relay_server.py"
KNOWN = "/home/claude/cabinet_test/data/known.webm"
PORT = 8831
PRIME, HOLD = 5, 2
env = dict(os.environ, MC_PORT=str(PORT), MC_PRIME=str(PRIME), MC_HOLD=str(HOLD))
proc = subprocess.Popen([sys.executable, SRV], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.0)
base = f"http://127.0.0.1:{PORT}"

def post(path, body=b""):
    r = urllib.request.Request(base+path, data=body, method="POST")
    return urllib.request.urlopen(r, timeout=10).read()

data = open(KNOWN, "rb").read()
N = 60
step = (len(data)+N-1)//N
chunks = [data[i:i+step] for i in range(0, len(data), step)]

posted = {"n": 0}
first_feed = {"t": None, "posted_when_first_byte": None}

received = bytearray()
def consume():
    # open /feed and read to EOF (server closes when done+drained)
    r = urllib.request.urlopen(base+"/feed", timeout=60)
    while True:
        b = r.read(65536)
        if not b: break
        if first_feed["t"] is None:
            first_feed["t"] = time.time()
            first_feed["posted_when_first_byte"] = posted["n"]
        received.extend(b)

post("/start")
t = threading.Thread(target=consume, daemon=True); t.start()
time.sleep(0.2)
# live producer: POST pieces in order with a delay, like a real ~1s timeslice recorder
for i, c in enumerate(chunks):
    post(f"/chunk?seq={i}", c)
    posted["n"] = i+1
    time.sleep(0.03)
post("/done")
t.join(timeout=30)

proc.send_signal(signal.SIGTERM); proc.wait()

ok_bytes = (bytes(received) == data)
sha_in  = hashlib.sha256(data).hexdigest()
sha_out = hashlib.sha256(bytes(received)).hexdigest()
primed  = (first_feed["posted_when_first_byte"] or 0) >= PRIME

print(f"input bytes      : {len(data)}")
print(f"received bytes   : {len(received)}")
print(f"sha in           : {sha_in}")
print(f"sha out          : {sha_out}")
print(f"BYTE-IDENTICAL   : {'PASS' if ok_bytes else 'FAIL'}")
print(f"pieces posted before first feed byte: {first_feed['posted_when_first_byte']}  (PRIME={PRIME})")
print(f"DEEP-BUFFER PRIME: {'PASS' if primed else 'FAIL'}")

open("/home/claude/mc_v8_test/received.webm","wb").write(bytes(received))
sys.exit(0 if (ok_bytes and primed) else 1)
