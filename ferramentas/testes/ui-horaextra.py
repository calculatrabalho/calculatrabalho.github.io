import asyncio, sys
from playwright.async_api import async_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8765/"
PAGES = ["", "hora-extra/", "rescisao/", "seguro-desemprego/", "13-salario/", "checklist-rescisao/", "artigos/",
         "artigos/fim-da-escala-6x1-o-que-muda/", "artigos/banco-de-horas-fim-da-escala-6x1/", "artigos/adicional-noturno-como-calcular/", "artigos/13-salario-nao-pago-o-que-fazer/", "sobre.html"]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        errs=[]; bad=[]; checked=set()
        for name,vp in [("desktop",{"width":1280,"height":900}),("celular",{"width":375,"height":740})]:
            pg = await b.new_page(viewport=vp)
            pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("response", lambda r: bad.append((r.status,r.url)) if r.status>=400 else None)
            for path in PAGES:
                await pg.goto(BASE+path)
                sw = await pg.evaluate("document.documentElement.scrollWidth")
                if sw > vp["width"]: print(name, "ESTOURO", path, sw)
                for a in await pg.eval_on_selector_all("a[href]", "els=>els.map(e=>e.href)"):
                    a = a.split('#')[0]
                    if a.startswith(BASE) and a not in checked:
                        checked.add(a); r = await pg.request.get(a)
                        if r.status>=400: bad.append((r.status,a))
            await pg.goto(BASE+"hora-extra/")
            await pg.click("button[type=submit]"); print(name, "vazio ->", await pg.text_content("#erro"))
            await pg.fill("#salario","3.000,00"); await pg.fill("#horas","10"); await pg.fill("#data","2026-12-15")
            await pg.click("button[type=submit]"); await pg.wait_for_selector("#res:not([hidden])")
            print(name, "3000/10h/15-12 ->", await pg.text_content("#res .big strong"))
            await pg.fill("#data","2026-12-16"); await pg.click("button[type=submit]")
            print(name, "3000/10h/16-12 ->", await pg.text_content("#res .big strong"))
            t = await pg.text_content("#res"); print(name, "DSR 16-12 (esperado R$ 35,71) ->", "35,71" in t)
            await pg.fill("#data","2026-12-15"); await pg.click("button[type=submit]")
            t = await pg.text_content("#res"); print(name, "DSR 15-12 (esperado ausente) ->", "DSR" not in t)
            await pg.fill("#data","2026-12-16")
            await pg.fill("#horas","10:00"); await pg.fill("#noturnas","7"); await pg.click("button[type=submit]")
            print(name, "+7h noturnas ->", await pg.text_content("#res .big strong"))
            await pg.fill("#noturnas",""); await pg.select_option("#jornada","200"); await pg.fill("#data","2026-11-30"); await pg.click("button[type=submit]")
            print(name, "40h ->", await pg.text_content("#res .big strong"))
            await pg.select_option("#adicional","outro"); await pg.fill("#adOutro","40"); await pg.click("button[type=submit]")
            print(name, "adicional 40 ->", await pg.text_content("#erro"))
            sw = await pg.evaluate("document.documentElement.scrollWidth"); print(name,"largura",sw,"viewport",vp["width"])
            await pg.screenshot(path=f"{sys.argv[2] if len(sys.argv)>2 else '/tmp'}/he-{name}.png", full_page=True)
        print("ERROS JS:", errs); print("LINKS RUINS:", bad)
        await b.close()
asyncio.run(main())
