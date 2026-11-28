import asyncio, sys
from playwright.async_api import async_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8765/"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        errs=[]; bad=[]
        for name,vp in [("desktop",{"width":1280,"height":900}),("celular",{"width":375,"height":740})]:
            pg = await b.new_page(viewport=vp)
            pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("response", lambda r: bad.append((r.status,r.url)) if r.status>=400 else None)
            for path in ["", "13-salario/", "rescisao/", "seguro-desemprego/", "sobre.html"]:
                await pg.goto(BASE+path)
                for a in await pg.eval_on_selector_all("a[href]", "els=>els.map(e=>e.href)"):
                    if a.startswith(BASE):
                        r = await pg.request.get(a)
                        if r.status>=400: bad.append((r.status,a))
            await pg.goto(BASE+"13-salario/")
            await pg.fill("#meses",""); await pg.click("button[type=submit]")
            print(name, "erro vazio ->", await pg.text_content("#erro"))
            await pg.fill("#salario","6.000,00"); await pg.fill("#meses","12")
            await pg.click("button[type=submit]")
            await pg.wait_for_selector("#res:not([hidden])")
            print(name, "liquido ->", await pg.text_content("#res .big strong"), "| 2a ->", await pg.text_content("#res tr.total td:last-child"))
            await pg.fill("#salario","3000"); await pg.click("button[type=submit]")
            print(name, "3000 ->", await pg.text_content("#res .big strong"))
            sw = await pg.evaluate("document.documentElement.scrollWidth"); print(name,"largura",sw,"viewport",vp["width"])
            await pg.screenshot(path=f"/tmp/claude-0/ui13-{name}.png", full_page=True)
        print("ERROS JS:", errs); print("LINKS RUINS:", bad)
        await b.close()
asyncio.run(main())
