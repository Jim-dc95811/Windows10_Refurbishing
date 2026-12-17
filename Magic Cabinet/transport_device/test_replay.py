import subprocess, time, sys, json
from playwright.sync_api import sync_playwright

PORT=8822
srv=subprocess.Popen([sys.executable,"transport_server.py","--dir","chunks_webm","--port",str(PORT)])
time.sleep(1.0)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        pg=b.new_page()
        pg.goto(f"http://localhost:{PORT}/")
        # wait for chunk list
        for _ in range(20):
            st=pg.evaluate("window.__state()")
            if st["n"]>=1: break
            time.sleep(0.5)
        print("chunks listed:", st["names"])
        pg.evaluate("window.__start(true)")   # muted mechanism test
        shots=[]; seen=set(); samples=[]
        t0=time.time()
        while time.time()-t0 < 30:
            st=pg.evaluate("window.__state()")
            seen.add(st.get("activePos"))
            samples.append((round(time.time()-t0,1), st["idx"], round(st["activeTime"] or 0,1), st["transitions"], len(st["errors"])))
            # grab a frame early and after first transition
            if st["transitions"]==0 and not any(s[0]=="A" for s in shots):
                pg.screenshot(path="shot_A.png"); shots.append(("A",st["idx"]))
            if st["transitions"]>=1 and not any(s[0]=="B" for s in shots):
                pg.screenshot(path="shot_B.png"); shots.append(("B",st["idx"]))
            time.sleep(1.0)
        final=pg.evaluate("window.__state()")
        print("positions visited:", sorted(x for x in seen if x is not None))
        print("transitions:", final["transitions"], " errors:", final["errors"])
        print("trail:", final["trail"])
        print("timeline (t,idx,vidTime,transitions,errs):")
        for s in samples[::3]: print("  ",s)
        b.close()
finally:
    srv.terminate()
