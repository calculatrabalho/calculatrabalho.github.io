import pymupdf as f, sys
src, out = sys.argv[1], sys.argv[2]
d = f.open(src); p = d[0]
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
p.insert_font(fontname="djb", fontfile=B)
# link no endereço já existente (texto aprovado em 28/11)
p.insert_link({"kind": f.LINK_URI, "from": f.Rect(48, 630, 284, 647), "uri": "https://calculatrabalho.github.io/rescisao/"})
# 2º quadro: hora extra
p.draw_rect(f.Rect(40, 664, 555.28, 708), color=None, fill=(1.0, 0.9647, 0.8784))
p.insert_text((50, 678), "Fez hora extra? Veja quanto vale cada hora:", fontname="djb", fontsize=10, color=(0x1d/255, 0x24/255, 0x33/255))
p.insert_text((50, 698), "calculatrabalho.github.io/hora-extra", fontname="djb", fontsize=12, color=(0x1f/255, 0x6f/255, 0x5c/255))
p.insert_link({"kind": f.LINK_URI, "from": f.Rect(48, 684, 300, 702), "uri": "https://calculatrabalho.github.io/hora-extra/"})
d.subset_fonts()
d.set_metadata({**d.metadata, "modDate": "D:20261201090000-03'00'"})
d.save(out, garbage=3, deflate=True)
