"""Desenha o logotipo do Cassiciacum (arcada de quatro arcos dentro de um círculo) em SVG.
Os quatro arcos representam os quatro graus. Gera:
  logo-cassiciacum.svg         versão detalhada, cobalto sobre disco creme (ícones grandes, schema.org)
  logo-cassiciacum-creme.svg   versão detalhada, linhas creme, fundo transparente (para fundos escuros)
  favicon.svg                  versão PEQUENA (16, 32 e 48 px), desenhada na grade de 16 × 16 px: anel, cornija,
                               quatro vãos de arco e embasamento, cobalto sobre disco creme
  e imprime o <svg> simplificado do topo das páginas (cor = currentColor).
Uso: na raiz,  python3 ferramentas/gerar-logotipo.py   e depois  node ferramentas/gerar-icones.js
"""
import math
COBALT, PAPER = "#0B2A7A", "#F3EEE4"
f = lambda v: ("%.2f" % v).rstrip("0").rstrip(".")

def detalhado(tinta, disco):
    xs = [21 + i * 14.5 for i in range(5)]          # eixos das cinco colunas
    sp, ri, ro = 48.5, 5.95, 8.05                    # linha de nascença, raio interno e externo dos arcos
    d = []
    d.append(f'<line x1="19" y1="37.6" x2="81" y2="37.6" stroke-width="1.6"/>')      # cornija
    d.append('<line x1="19.6" y1="39" x2="80.4" y2="39"/><line x1="19.6" y1="40.4" x2="80.4" y2="40.4"/>')
    x = 19.6
    while x < 80.4 - .1:                                                              # blocos do friso
        d.append(f'<line x1="{f(x)}" y1="39" x2="{f(x)}" y2="40.4" stroke-width=".8"/>'); x += 60.8 / 16
    d.append('<line x1="80.4" y1="39" x2="80.4" y2="40.4" stroke-width=".8"/>')
    corte = math.degrees(math.acos(7.25 / ro))
    for i in range(4):
        cx = xs[i] + 7.25
        d.append(f'<path d="M{f(cx-ri)} {sp} A{ri} {ri} 0 0 1 {f(cx+ri)} {sp}"/>')   # intradorso
        a0 = 180 if i == 0 else 180 - corte
        a1 = 0 if i == 3 else corte
        p = lambda a, r: (cx + r * math.cos(math.radians(a)), sp - r * math.sin(math.radians(a)))
        (x0, y0), (x1, y1) = p(a0, ro), p(a1, ro)
        d.append(f'<path d="M{f(x0)} {f(y0)} A{ro} {ro} 0 0 1 {f(x1)} {f(y1)}"/>')   # extradorso
        for a in (22.5, 45, 67.5, 90, 112.5, 135, 157.5):                              # aduelas
            (u0, v0), (u1, v1) = p(a, ri), p(a, ro)
            d.append(f'<line x1="{f(u0)}" y1="{f(v0)}" x2="{f(u1)}" y2="{f(v1)}" stroke-width=".8"/>')
    for x in xs:                                                                      # colunas
        d.append(f'<rect x="{f(x-2.1)}" y="48.5" width="4.2" height="1.6"/>')           # capitel
        d.append(f'<path d="M{f(x-1.3)} 50.1V58.4M{f(x+1.3)} 50.1V58.4"/>')            # fuste
        d.append(f'<line x1="{f(x)}" y1="51.2" x2="{f(x)}" y2="57.3" stroke-width=".6"/>')
        d.append(f'<rect x="{f(x-2.1)}" y="58.4" width="4.2" height="1.6"/>')           # base
    d.append('<line x1="19" y1="61.5" x2="81" y2="61.5" stroke-width="1.6"/>')        # embasamento
    fundo = f'<circle cx="50" cy="50" r="50" fill="{disco}" stroke="none"/>' if disco else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Cassiciacum">'
            f'<title>Cassiciacum</title>{fundo}<g fill="none" stroke="{tinta}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round">'
            f'<circle cx="50" cy="50" r="44" stroke-width="3.6"/>' + "".join(d) + '</g></svg>\n')

def simples_corpo(anel_r, anel_w):
    # topo das páginas (34–38 px): arcada larga e traço grosso, sem aduelas nem frisos
    xs = [17 + i * 16.5 for i in range(5)]
    arcos = "".join(f'M{f(x)} 66V50A8.25 8.25 0 0 1 {f(x+16.5)} 50' for x in xs[:4]) + f'M{f(xs[4])} 50V66'
    return (f'<circle cx="50" cy="50" r="{anel_r}" stroke-width="{anel_w}"/>'
            f'<path d="M15 34H85M15 66H85{arcos}"/>')

def simples(tinta, disco):
    fundo = f'<circle cx="50" cy="50" r="50" fill="{disco}" stroke="none"/>' if disco else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Cassiciacum">'
            f'<title>Cassiciacum</title>{fundo}<g fill="none" stroke="{tinta}" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round">'
            + simples_corpo(43.5, 7) + '</g></svg>\n')

open("logo-cassiciacum.svg", "w").write(detalhado(COBALT, PAPER))
open("logo-cassiciacum-creme.svg", "w").write(detalhado(PAPER, None))
def pequeno():
    # grade de 16 px: cada unidade é um pixel em 16 px, dois em 32 e três em 48 (sempre nítido)
    vaos = "".join(f"M{5+2*k} 10V6.5A.5 .5 0 0 1 {6+2*k} 6.5V10Z" for k in range(4))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" role="img" aria-label="Cassiciacum">'
            f'<title>Cassiciacum</title><circle cx="8" cy="8" r="8" fill="{PAPER}"/>'
            f'<circle cx="8" cy="8" r="6.9" fill="none" stroke="{COBALT}" stroke-width="1.2"/>'
            f'<path fill="{COBALT}" fill-rule="evenodd" d="M3 4H13V5H12V10H13V11H3V10H4V5H3Z{vaos}"/></svg>\n')
open("favicon.svg", "w").write(pequeno())
print('<svg class="simbolo" viewBox="0 0 100 100" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="6" '
      'stroke-linecap="round" stroke-linejoin="round">' + simples_corpo(46, 6) + '</svg>')
