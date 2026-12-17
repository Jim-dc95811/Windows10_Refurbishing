import asyncio, os, json, socket, urllib.request, pathlib
from playwright.async_api import async_playwright

HOST, PORT = "127.0.0.1", 8823
REC = pathlib.Path("recordings")

def raw_post(name, content_length, body):
    """Send a POST /save with a chosen Content-Length and body, half-close, return (status, json)."""
    s = socket.create_connection((HOST, PORT))
    hdr = (f"POST /save?name={name} HTTP/1.1\r\nHost: localhost\r\n"
           f"Content-Length: {content_length}\r\nContent-Type: application/octet-stream\r\n\r\n").encode()
    s.sendall(hdr + body)
    s.shutdown(socket.SHUT_WR)
    data = b""
    while True:
        part = s.recv(65536)
        if not part: break
        data += part
    s.close()
    head, _, payload = data.partition(b"\r\n\r\n")
    status = int(head.split()[1])
    try: j = json.loads(payload.decode())
    except Exception: j = {}
    return status, j

def http_get(path, headers=None):
    req = urllib.request.Request(f"http://{HOST}:{PORT}{path}", headers=headers or {})
    try:
        r = urllib.request.urlopen(req)
        return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as ex:
        return ex.code, ex.read(), dict(ex.headers)

async def main():
    results = []
    def check(name, ok, detail=""):
        results.append((ok, name, detail)); print(("PASS" if ok else "FAIL"), "-", name, detail)

    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        pg = await b.new_page(); await pg.goto(f"http://{HOST}:{PORT}/")
        rep = await pg.evaluate("ms => window.__selfTest(ms)", 3000)   # happy path via the real page
        await b.close()
    disk = (REC / rep["name"]).stat().st_size if (REC / rep["name"]).exists() else -1
    check("happy: record->save->on disk, size matches sent",
          rep.get("ok") and rep.get("bytes")==rep.get("sent") and disk==rep.get("bytes"),
          f'(sent={rep.get("sent")} disk={disk})')
    # read it back + range
    st, body, _ = http_get("/recordings/" + rep["name"])
    check("playback: full GET 200, right length", st==200 and len(body)==rep["bytes"], f"(status={st} len={len(body)})")
    st, body, hdrs = http_get("/recordings/" + rep["name"], {"Range":"bytes=0-99"})
    check("range: 0-99 -> 206, 100 bytes", st==206 and len(body)==100, f"(status={st} len={len(body)})")
    st, body, hdrs = http_get("/recordings/" + rep["name"], {"Range":"bytes=-50"})
    check("range: suffix -50 -> 206, last 50 bytes", st==206 and len(body)==50, f"(status={st} len={len(body)})")
    st, _, _ = http_get("/recordings/" + rep["name"], {"Range":f"bytes={rep['bytes']+10}-"})
    check("range: out-of-range -> 416", st==416, f"(status={st})")
    st, _, _ = http_get("/recordings/" + rep["name"], {"Range":"bytes=abc"})
    check("range: malformed -> 400", st==400, f"(status={st})")

    # THE FEARED FAILURES
    st, j = raw_post("trunc.webm", 1000, b"x"*500)   # Content-Length says 1000, send 500 then close
    left = (REC / "trunc.webm").exists()
    part_left = (REC / "trunc.webm.part").exists()
    check("truncated upload -> 400 ok:false, NO file left", st==400 and not j.get("ok") and not left and not part_left,
          f'(status={st} ok={j.get("ok")} file={left} part={part_left})')
    st, j = raw_post("empty.webm", 0, b"")
    check("empty/0-length upload -> 400 ok:false", st==400 and not j.get("ok"), f'(status={st})')
    st, j = raw_post("good.webm", 300, b"y"*300)      # full body -> accepted
    check("full upload -> 200 ok:true, bytes=300", st==200 and j.get("ok") and j.get("bytes")==300, f'(status={st} j={j})')

    bad = [r for r in results if not r[0]]
    print("\n", "ALL PASS" if not bad else f"{len(bad)} FAILED")
    return not bad

# fresh server per run
import subprocess, time, signal, sys
if REC.exists():
    for f in REC.glob("*"): f.unlink()
srv = subprocess.Popen([sys.executable, "recorder_server.py"])
time.sleep(1.0)
try:
    ok = asyncio.run(main())
finally:
    srv.send_signal(signal.SIGINT); srv.wait(timeout=5)
raise SystemExit(0 if ok else 1)
