import asyncio, sys
from playwright.async_api import async_playwright
BASE=sys.argv[1] if len(sys.argv)>1 else "http://localhost:8765/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]; bad=[]
        for name,vp in [("desktop",{"width":1280,"height":900}),("celular",{"width":375,"height":740})]:
            pg=await b.new_page(viewport=vp)
            pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            for path in ["", "checklist-rescisao/", "rescisao/", "seguro-desemprego/", "13-salario/"]:
                r=await pg.goto(BASE+path)
                if r.status>=400: bad.append((r.status,path))
                for a in await pg.eval_on_selector_all("a[href]","els=>els.map(e=>e.href)"):
                    if a.startswith(BASE):
                        rr=await pg.request.get(a)
                        if rr.status>=400: bad.append((rr.status,a))
                sw=await pg.evaluate("document.documentElement.scrollWidth")
                if sw>vp["width"]: bad.append(("estouro",path,sw))
            pdf=await pg.request.get(BASE+"checklist-rescisao/checklist-rescisao-2026.pdf")
            print(name,"pdf",pdf.status,pdf.headers.get("content-type"))
        print("ERROS JS:",errs); print("PROBLEMAS:",bad)
asyncio.run(main())
