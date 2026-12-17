import asyncio, os, json, urllib.request
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        pg = await b.new_page()
        await pg.goto("http://localhost:8823/")
        reply = await pg.evaluate("ms => window.__selfTest(ms)", 3000)   # record->POST /save
        print("server /save reply:", reply)
        # confirm the file is on disk, non-zero
        fp = os.path.join("recordings", reply["name"])
        disk = os.path.getsize(fp) if os.path.exists(fp) else -1
        print("on disk:", fp, disk, "bytes")
        # read it BACK from the server and decode it in a <video>
        decoded = await pg.evaluate("""async name => {
            const v=document.createElement('video'); v.muted=true;
            v.src='/recordings/'+encodeURIComponent(name);
            return await new Promise(r=>{
              v.addEventListener('loadeddata',()=>r({w:v.videoWidth,h:v.videoHeight}));
              v.addEventListener('error',()=>r({error:(v.error&&v.error.code)}));
              v.load();
            });
        }""", reply["name"])
        print("played back from server:", decoded)
        await b.close()
        ok = (reply.get("ok") and reply.get("bytes",0)>2000 and disk==reply.get("bytes")
              and decoded.get("w",0)>0 and not decoded.get("error"))
        print("PASS" if ok else "FAIL")
        return ok

ok = asyncio.run(main())
raise SystemExit(0 if ok else 1)
