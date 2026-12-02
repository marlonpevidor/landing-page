"""Gera o logotipo recortado e todos os ícones a partir do logotipo ORIGINAL do Cassiciacum (a arcada),
recolorido na paleta do site (azul cobalto #0B2A7A sobre creme #F3EEE4).
Fonte: assets/logo/cassiciacum-logo-1080.png (quadrado 1080 px, fundo creme).
Uso: na raiz,  python3 ferramentas/gerar-icones.py
Saídas:
  logo-cassiciacum.png    disco recortado rente ao anel, fundo transparente (topo das páginas, abertura, schema.org)
  favicon.ico (16, 32, 48), favicon-16.png, favicon-32.png   reduções do disco
  apple-touch-icon.png (180), icon-192.png, icon-512.png     reduções do quadrado creme
"""
from PIL import Image, ImageDraw
SRC = "assets/logo/cassiciacum-logo-1080.png"
CX, CY, R = 539.5, 539.5, 476          # centro e raio do disco (anel externo em ~464 px, mais uma folga)

quad = Image.open(SRC).convert("RGB")
box = (round(CX - R), round(CY - R), round(CX + R), round(CY + R))
disco = quad.crop(box).convert("RGBA")
lado = disco.size[0]
mask = Image.new("L", (lado * 4, lado * 4), 0)
ImageDraw.Draw(mask).ellipse((0, 0, lado * 4 - 1, lado * 4 - 1), fill=255)
disco.putalpha(mask.resize((lado, lado), Image.LANCZOS))

disco.resize((512, 512), Image.LANCZOS).save("logo-cassiciacum.png", optimize=True)
p = {s: disco.resize((s, s), Image.LANCZOS) for s in (16, 32, 48)}
p[16].save("favicon-16.png"); p[32].save("favicon-32.png")
p[48].save("favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)], append_images=[p[16], p[32]])
for s, out in ((180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png")):
    quad.resize((s, s), Image.LANCZOS).save(out, optimize=True)
print("ícones gerados")
