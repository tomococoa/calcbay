# Run from repo root after `python3 build.py`: python3 tests/run.py
import asyncio,os
from playwright.async_api import async_playwright
BASE="https://tomococoa.github.io/calcbay"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page()
        async def route(r):
            u=r.request.url;path=u[len(BASE):].split('?')[0]
            f="docs"+path+("index.html" if path.endswith('/') else "")
            if os.path.exists(f): await r.fulfill(path=f)
            else: await r.abort()
        await pg.route(BASE+"/**",route)
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        import sys
        sys.path.insert(0,".");from tools import TOOLS
        for s in [t["slug"] for t in TOOLS]:
            await pg.goto(f"{BASE}/{s}/");t=await pg.inner_text("#out");print(s,"|",t.replace("\n"," ")[:150])
        await pg.goto(BASE+"/");await pg.set_viewport_size({"width":390,"height":800});await pg.screenshot(path="/tmp/calcbay_home.png",full_page=True)
        await pg.goto(BASE+"/loan-payment-calculator/");await pg.screenshot(path="/tmp/calcbay_tool.png")
        print("errors",errs);await b.close()
asyncio.run(main())
