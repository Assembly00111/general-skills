"""Print the HTML from build.py to a PDF with headless Chrome (no headers, footers or page numbers).
Usage: python3 render.py page.html out.pdf
"""
import asyncio, os, shutil, sys
from playwright.async_api import async_playwright

async def main(src, out):
    exe = next((p for p in [shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")] if p), None)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=exe, args=["--allow-file-access-from-files"]) if exe else await p.chromium.launch()
        pg = await b.new_page()
        await pg.goto("file://" + os.path.abspath(src))
        await pg.wait_for_selector("body[data-ready='1']", timeout=60000)
        await pg.pdf(path=out, format="Letter", print_background=True, prefer_css_page_size=True, display_header_footer=False)
        await b.close()

asyncio.run(main(sys.argv[1], sys.argv[2]))
