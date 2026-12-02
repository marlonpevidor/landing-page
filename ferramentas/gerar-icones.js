// Gera os ícones PNG e o favicon.ico a partir dos SVGs do logotipo (rode antes ferramentas/gerar-logotipo.py).
// Uso: na raiz,  node ferramentas/gerar-icones.js
//  - 16, 32 e 48 px: versão PEQUENA (favicon.svg, grade de 16 px), quatro vãos de arco e o círculo;
//  - 180, 192 e 512 px: versão DETALHADA (logo-cassiciacum.svg) sobre quadrado creme (o iPhone e o Android
//    recortam os cantos);  logo-cassiciacum.png: detalhada, fundo transparente fora do disco (schema.org).
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const raiz = path.join(__dirname, '..');
const svg = (f) => 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(raiz, f)).toString('base64');
const PAPER = '#F3EEE4';
(async () => {
  const b = await chromium.launch();
  async function render(out, size, src, { fundo = null, escala = 1 } = {}) {
    const p = await b.newPage({ viewport: { width: size, height: size }, deviceScaleFactor: 1 });
    const lado = Math.round(size * escala);
    await p.setContent(`<html><body style="margin:0;background:${fundo || 'transparent'};display:grid;place-items:center;width:${size}px;height:${size}px">
      <img src="${src}" width="${lado}" height="${lado}"></body></html>`);
    await p.waitForTimeout(100);
    const buf = await p.screenshot({ omitBackground: !fundo, type: 'png' });
    if (out) fs.writeFileSync(path.join(raiz, out), buf);
    await p.close();
    return buf;
  }
  const simples = svg('favicon.svg'), detalhado = svg('logo-cassiciacum.svg');
  const p16 = await render('favicon-16.png', 16, simples);
  const p32 = await render('favicon-32.png', 32, simples);
  const p48 = await render(null, 48, simples);
  await render('apple-touch-icon.png', 180, detalhado, { fundo: PAPER, escala: .9 });
  await render('icon-192.png', 192, detalhado, { fundo: PAPER, escala: .9 });
  await render('icon-512.png', 512, detalhado, { fundo: PAPER, escala: .9 });
  await render('logo-cassiciacum.png', 512, detalhado);
  // favicon.ico com três tamanhos (16, 32 e 48), cada um em PNG dentro do .ico
  const imgs = [[16, p16], [32, p32], [48, p48]];
  const cab = Buffer.alloc(6 + 16 * imgs.length);
  cab.writeUInt16LE(0, 0); cab.writeUInt16LE(1, 2); cab.writeUInt16LE(imgs.length, 4);
  let pos = cab.length;
  imgs.forEach(([s, buf], i) => {
    const o = 6 + 16 * i;
    cab.writeUInt8(s, o); cab.writeUInt8(s, o + 1); cab.writeUInt8(0, o + 2); cab.writeUInt8(0, o + 3);
    cab.writeUInt16LE(1, o + 4); cab.writeUInt16LE(32, o + 6);
    cab.writeUInt32LE(buf.length, o + 8); cab.writeUInt32LE(pos, o + 12); pos += buf.length;
  });
  fs.writeFileSync(path.join(raiz, 'favicon.ico'), Buffer.concat([cab, ...imgs.map((x) => x[1])]));
  await b.close();
  console.log('ícones gerados');
})();
