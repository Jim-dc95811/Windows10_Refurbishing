import asyncio, pathlib
from playwright.async_api import async_playwright

async def main():
    url = pathlib.Path("Browser Recorder.html").resolve().as_uri()
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        pg = await b.new_page()
        await pg.goto(url)
        # record a canvas stream for 3s, then decode the result back
        res = await pg.evaluate("ms => window.__selfTest(ms)", 3000)
        await b.close()
        print("self-test result:", res)
        ok = res.get("size",0) > 2000 and res.get("w",0) > 0 and res.get("h",0) > 0 and not res.get("error")
        print("PASS" if ok else "FAIL",
              "— MediaRecorder produced a", res.get("type"),
              "of", round(res.get("size",0)/1024,1), "KB that DECODED BACK at",
              f'{res.get("w")}x{res.get("h")}' if ok else f'(error: {res.get("error")})')
        return ok

ok = asyncio.get_event_loop().run_until_complete(main())
raise SystemExit(0 if ok else 1)
