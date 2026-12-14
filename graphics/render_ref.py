import asyncio, pathlib
from playwright.async_api import async_playwright
src = pathlib.Path("win10_technical_reference.html").resolve()
out = pathlib.Path("/tmp/claude-0/-home-claude/0538666f-0b95-5128-958e-e4b3b04f84fa/scratchpad/Win10_Technical_Reference.pdf")
HEADER = '<div></div>'  # top header dropped — repeated table theads collide with it (Chromium print quirk); footer carries orientation
FOOTER = ('<div style="font-family:Inter,Arial,sans-serif;font-size:7.5pt;color:#5a6680;'
          'width:100%;padding:0 0.75in;display:flex;justify-content:space-between;">'
          '<span>Keeping Windows&nbsp;10 Alive</span>'
          '<span>Page <span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        await pg.goto(src.as_uri(), wait_until="networkidle")
        await pg.pdf(path=str(out), format="Letter",
                     display_header_footer=True, header_template=HEADER, footer_template=FOOTER,
                     margin={"top":"0.68in","bottom":"0.62in","left":"0.75in","right":"0.75in"},
                     print_background=True)
        await b.close()
    print("wrote", out, out.stat().st_size, "bytes")
asyncio.run(main())
