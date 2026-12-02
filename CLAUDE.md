# Site do Cassiciacum

Site estático (HTML + CSS + JS puro, sem build), publicado no Cloudflare Pages a partir do branch `main`.
Endereço novo (dez./2026): `cassiciacum.pages.dev` (projeto novo do Cloudflare Pages, ligado a este repositório).
Endereços antigos, mantidos no ar enquanto Instagram e Hotmart forem atualizados: `marlonpevidor.pages.dev` e
`curso-iecc.pages.dev` (não apagar). canonical, og:url, og:image e o schema.org já usam `cassiciacum.pages.dev`.
O site é do INSTITUTO (voz institucional: "o Cassiciacum", "nós"); Marlon Pevidor é, por ora, o único mestre.
O site gira em torno do **Cassiciacum**, um *studium* (casa de estudos) de formação de professores cristãos clássicos,
organizado em quatro graus (I a IV).

## Estrutura
- Todas as páginas seguem o MESMO modelo estético e usam só `estilo.css`. Partes comuns: barra clara no topo
  (escudo + "Cassiciacum"; menu à direita; no celular, marca e menu centralizados), seções separadas por linhas
  finas, rodapé com *Nisi Dominus, frustra.* e a fonte "Salmo 127:1".
- `index.html` (`/`): página inicial do Cassiciacum, em sequência persuasiva (dez./2026). Menu (pedido do professor):
  A transformação (#problema, início da sequência problema → causa → virada → caminho), O percurso (#cursos),
  Quem conduz (#sobre), Perguntas (#perguntas). Os mesmos quatro links (com `../`) na página da profissão de fé. Camadas, nesta ordem:
  1. abertura (rótulo "Para professores cristãos", H1 "Antes da técnica, *a mente.*", foto com legenda
     "Marlon Pevidor / Fundador do Cassiciacum", botões "Veja o percurso" → #cursos e "Conheça o método" → #metodo);
  2. #problema; 3. #causa (`.story`; o rótulo fica fora do `.stack` e ocupa as duas colunas, para a citação de
     Lucas 6:45 ARA alinhar com o título no computador); 4. #virada (*metanoia* com grego, tradução e pronúncia;
     Romanos 2:4 ARA; missão em `.note`); 5. #caminho (dois livros, doze meses, quatro encontros) + faixa #metodo (`.band.four`); 6. #cursos (os quatro graus,
     2 × 2; só o Grau I clicável); O rótulo de #cursos é "O percurso". 7. #prova, rótulo "Como decidir" (um cartão, "Aulas abertas" → grau-i/#aula-1) e um bloco #depoimentos COMENTADO/oculto; 8. #oferta (lectio
     R$ 247 e collegium R$ 447; botão "Veja como se matricular" → grau-i/#como-funciona); 9. #sobre "Quem conduz": cartões de mestre desenhados por `mestres.js` (lista `MESTRES`:
     nome, papel, foto opcional, mini-biografia, parágrafos da biografia, quadro de termos). Acrescentar um professor =
     acrescentar um item à lista, sem mexer no layout. Hoje há um cartão (Marlon Pevidor, "Fundador do Cassiciacum"), com
     a biografia inteira e o quadro de termos; o item "Livro" (`id="livro"`) leva à Amazon;
     "A história do Cassiciacum" e "Profissão de fé" → `profissao-de-fe/`); 10. #perguntas; 11. chamada final
     ("Veja o Grau I" + WhatsApp; "Matrículas a partir de dezembro de 2026; aulas a partir de fevereiro de 2027.").
  Os links de pagamento ficam SÓ em grau-i (constantes da Hotmart); a página inicial leva para lá.
- `profissao-de-fe/index.html` (`/profissao-de-fe/`): profissão de fé do Cassiciacum (Confissão de Fé Batista de
  1689 e visão de mundo da educação cristã clássica). Menu igual ao da página inicial. Camadas: abertura `.hero.solo` com o H1, o H2 "A confissão que a casa recebe" e o parágrafo; depois uma camada por H2 (`.stack`); as duas listas em
  `ul.lista` (✦ azul, começo de cada item em `<strong>`); sem fecho próprio (o lema fica só no rodapé).
  Usa a imagem de compartilhamento da página inicial. Não há sitemap nem robots.txt no site.
- `index.html` tem schema.org `EducationalOrganization` (JSON-LD no `<head>`), com Marlon Pevidor como `founder`.
- `grau-i/index.html` (`/grau-i/`): página do Grau I (feita a partir da antiga página de curso). Menu: O grau,
  Como funciona, Sala de aula, O percurso (`../#cursos`), Perguntas. Camadas: abertura (`.hero.solo`, rótulo
  "Grau I do Cassiciacum (1 ano)"), #sobre (`.story` + Jeremias 6:16, alinhada com o título), faixa PGMAFT (`.band`), #para-quem (`.paths.three`), #como-funciona (dois cartões `.pillars.two`
  com preços e botões de matrícula, seguidos de `.note`), #aulas (sala de aula), #perguntas, chamada final.
- Saíram do site (nov./2026): a página da mentoria, a página do curso gratuito antigo (iecc) e a oferta via Pix.
  `_redirects` (Cloudflare Pages) manda `/mentoria/` e `/iecc/` para `/grau-i/` (301).
  `pix.js` e `qrcode.js` continuam no repositório, mas NÃO são carregados por nenhuma página.
- `site.js` (em todas as páginas, `defer`): mede a altura real da barra do topo e grava em `--topbar-h`;
  `html { scroll-padding-top: calc(var(--topbar-h) - 1px) }` faz os links do menu pararem exatamente no início
  da camada. Toda página nova precisa de `site.js`.
- Sala de aula (páginas de grau): API oficial do YouTube; progresso no navegador (localStorage, chave
  `<grau>-progresso`, ex.: `grau-i-progresso`): última aula, minuto em que parou (a cada 5 s, ao pausar, ao sair)
  e aulas assistidas (≥ 90%). Cada aula de `MODULOS` tem `gratuita: true/false`:
  sem `youtube` → "Em breve"; com link e gratuita → "Assista" e toca; com link e `gratuita: false` → selo
  "Para alunos" com cadeado, o vídeo NÃO é carregado e aparecem os botões de matrícula. A passagem automática
  só vai para a próxima aula publicada E gratuita. Contador: "{publicadas} de {total} aulas publicadas · {n} gratuitas"
  (gratuitas = publicadas e gratuitas). O bloqueio é só visual: o link do YouTube fica no código-fonte.
- Constantes no topo do script de cada grau: `HOTMART_LECTIO_URL` e `HOTMART_COLLEGIUM_URL` (links de pagamento).
  Vazias → botões desativados com "Matrículas em dezembro de 2026".
- Toda página interna volta à página inicial pela marca do topo (`../`); na página inicial a marca usa `#top`.
- Marca do topo bem maior que o menu: "CASSICIACUM" 1,15rem (celular 1,05rem) e escudo 38 px (celular 34 px);
  links do menu 0,8rem (celular 0,74rem).
- Abaixo da foto da abertura: ~30 px visíveis do anel até o nome e ~15 px do nome até a linha de baixo (2:1).
  No celular: espaço do início da camada até o anel = do anel até o nome = 36 px (`--photo-gap`).
- Barra do topo no celular: espaço visível IGUAL (22 px, `--tb-gap`) entre borda, marca, linhas do menu e borda.
- Links do menu repetem o rótulo da seção de destino; só os BOTÕES usam imperativo.
- Perguntas frequentes: o texto de cada `<summary>` vai dentro de um `<span>` (senão palavras em `<em>` estouram
  a largura no celular). Botões com `<em>` no texto também levam `<span>` em volta do texto.
- Livro na Amazon (item "Livro" do quadro da biografia, `id="livro"`): https://a.co/d/04VDEUtd (link enviado pelo
  professor em dez./2026), sem sublinhado.
- Grau I: a abertura termina nos botões (a linha "2 aulas — Entrada em qualquer mês — Matrículas…" saiu, a pedido).
  Links vindos de outra página para `grau-i/#aula-N` rolam só depois do `load` e das fontes, para parar no início
  da camada #aulas.

### Passo a passo: abrir a página de um novo grau (II, III, IV)
1. Copie `grau-i/` para `grau-ii/` (ou iii, iv). Os caminhos `../` continuam válidos.
2. No `<head>`: `title`, `description`, `canonical`, `og:url`, `og:title`, `og:description`,
   `og:image` (`https://cassiciacum.pages.dev/grau-ii/compartilhar.png?v=1`).
3. Troque os textos de cada camada (abertura, #sobre, faixa, #para-quem, #como-funciona, #perguntas, final).
4. No script: troque `CHAVE` para `"grau-ii-progresso"`, preencha `HOTMART_LECTIO_URL`/`HOTMART_COLLEGIUM_URL`
   (ou deixe vazias) e substitua `MODULOS`.
5. Na página inicial (#cursos), transforme o cartão do grau em `<a class="pillar" href="grau-ii/">` e troque
   "Em breve" por "Acesse →".
6. Inclua a página em `ferramentas/gerar-imagens-compartilhamento.js`, `medir-blocos.js` e
   `medir-simetria-pixels.js`; gere a imagem; rode as verificações; confira 390 px e 1440 px sem rolagem lateral.

## Identidade visual
- Fontes: Cormorant Garamond (títulos, citações, numerais) e Libre Franklin (texto, rótulos em maiúsculas, botões).
  Não usar Cinzel: o "Ã" some em alguns navegadores.
- Paleta tirada da foto (azulejo cobalto e creme), tokens em `:root` de `estilo.css`: `--paper #F3EEE4`,
  `--paper-2 #E7DECB`, `--ink #0E1A44`, `--ink-soft #4A4F6B`, `--cobalt #0B2A7A`, `--azure #2F62B8`, `--rule #D8CFBC`,
  `--on-cobalt`. Há tema escuro automático (`prefers-color-scheme`); usar sempre os tokens, nunca cores soltas.
- Componentes (classes do modelo): `.caps` (rótulo azul), `.head`, `.lede`, `.btn-primary`/`.btn-ghost`, `.hero`
  (`.hero.solo` sem foto), `.portrait`+`.ring`, `.band` (faixa cobalto; `.band.three`), `.story`, `blockquote`,
  `.paths`/`.path`, `.pillars`/`.pillar`, `.destiny`, `.about`, `.facts`, `.faq`, `.final`, `.pillars.two`, `.band.four`, `.note`, `.historia`, `.lista`,
  sala de aula (`.player-grid`, `.stage`, `.syllabus`). Títulos com parte final em `<em>` (itálico cobalto).
- Símbolo (dez./2026): a ARCADA — pórtico de quatro arcos de pedra dentro de um círculo; os quatro arcos são os
  quatro graus. Substituiu o escudo com a cruz (arquivos antigos guardados em `arquivo-escudo/`, sem uso).
  Três desenhos, todos gerados por `python3 ferramentas/gerar-logotipo.py` (e os PNG/ICO por
  `node ferramentas/gerar-icones.js`):
  - topo das páginas (`<svg class="simbolo">`, 38 px; celular 34 px): arcada larga, traço grosso, `currentColor`
    (cobalto no tema claro, claro no tema escuro), `aria-hidden` porque o nome "Cassiciacum" vem ao lado;
  - pequeno (`favicon.svg`, `favicon.ico` 16/32/48, `favicon-16.png`, `favicon-32.png`): grade de 16 px, anel, cornija,
    quatro vãos de arco e embasamento, cobalto sobre disco creme;
  - detalhado (`logo-cassiciacum.svg`, `logo-cassiciacum.png` 512 px para o schema.org, `apple-touch-icon.png` 180,
    `icon-192.png`, `icon-512.png` sobre quadrado creme) e `logo-cassiciacum-creme.svg` (linhas creme, para fundo escuro).
  Referências de ícone com `?v=2` (subir o número quando os ícones mudarem). Cores: só `--cobalt` #0B2A7A e `--paper` #F3EEE4.
- Toda página nova precisa dos `<link>` de ícone, do manifesto e do `theme-color` no `<head>` (copiar de `index.html`).
- Imagens de compartilhamento: `compartilhar.png` e `grau-i/compartilhar.png`, geradas com
  `node ferramentas/gerar-imagens-compartilhamento.js` (servidor local ligado). NÃO se atualizam sozinhas:
  gerar de novo quando a abertura mudar e aumentar o `?v=N` na meta `og:image`.

## Estilo de escrita — regra obrigatória (preferência do professor)
- "A casa" só na apresentação do nome (história do Cassiciacum: "é isso que queremos ser: uma casa") e na profissão de fé
  (página e resumo na página inicial); nos demais lugares, "o instituto" ou "o Cassiciacum".
- O Grau I estuda DOIS livros (dez./2026), sempre com título em português: *A tradição das artes liberais* (Kevin Clark e
  Ravi Scott Jain) e *A grande tradição* (Richard M. Gamble).
- Travessão longo (—), com espaços, no lugar do ponto mediano (·) em rótulos, menu, rodapé, contadores e metadados
  (title, og:title, manifesto). Ex.: "Aula 1 — Apresentação".
- Os cartões de preço dizem só *Lectio* e *Collegium* (sem "gravada").
- Palavra grega sempre com tradução e pronúncia aportuguesada: *metanoia* (μετάνοια, lê-se me-ta-NÓI-a).
- "a DECC"; a DECC é "herdeira da Reforma". (O Cassiciacum, na profissão de fé: "herdeiro da Reforma".)
- Não inventar depoimentos, números, resultados nem datas; não usar escassez ou urgência falsas.
  Garantia só se confirmada na Hotmart.
- Norma culta (Bechara). Maiúsculas só no início de frase e em nomes próprios (os rótulos em caixa alta vêm do CSS).
  Evitar "é sobre" / "não é sobre". Sempre "cristã clássica", nunca "clássica cristã".
- Textos entregues pelo professor como "revisados" são copiados LITERALMENTE (só se acrescenta itálico em latim e
  em títulos de obras). Se contrariarem alguma regra abaixo, copiar assim mesmo e avisar no relatório.
- Nunca usar artigo definido antes de pronome possessivo (meu, minha, seu, sua, nosso, nossa e plurais),
  nem nas contrações. Escrever: "de sua família", "em seu ritmo", "a seu filho", "por sua oferta", "sua jornada".
  Evitar: "da sua", "do seu", "na sua", "no seu", "à sua", "ao seu", "pela sua", "a sua jornada".
- Exceção: quando "todo/toda/todos/todas" exige o artigo ("todo o meu poder", "toda a sua vida").
- Exceção: citações literais (Bíblia, outros autores) ficam como no original.
- Exceção: possessivo substantivado ("o Senhor ordena aos seus", isto é, aos que são dele) leva o artigo.
- Vale também para textos tirados do material do professor: corrigir ao copiar.
- Referências bíblicas: sempre "Livro capítulo:versículo" com dois-pontos (ex.: Jeremias 6:16), nunca ponto,
  e texto sempre na Almeida Revista e Atualizada (ARA), indicada como "(ARA)".
  Jeremias 6:16 (ARA): "Ponde-vos à margem no caminho e vede, perguntai pelas veredas antigas, qual é o bom caminho;
  andai por ele e achareis descanso para a vossa alma".
- Quando a frase inteira já está em itálico (`.note`, citações), a palavra estrangeira volta a ser reta (CSS faz isso).
- Palavras estrangeiras sempre em itálico (`<em>`): iceberg, online, app, QR Code, afterschooling, homeschooling, trivium,
  quadrivium, imago Dei, paideia, frases em latim etc. Exceções: nomes próprios (Logos Online School, YouTube) e
  meta tags/título da aba, que não aceitam itálico. Em rótulos em maiúsculas, o `<em>` usa o itálico da Cormorant Garamond.
  Títulos e descrições das aulas (`MODULOS`) aceitam `<em>`.
- Tríade sempre em ordem alfabética: "beleza, bondade e verdade".
- Rodapé IGUAL em todas as páginas: *Nisi Dominus, frustra.* (itálico, sem tradução) e, embaixo, a fonte
  "Salmo 127:1" (Vulgata, Sl 127:1). É também o lema do Cassiciacum.
- Botões e chamadas de ação SEMPRE no imperativo (você): "Veja os cursos gratuitos", "Conheça o professor",
  "Acesse →", "Assista à primeira aula", "Veja o Grau I", "Matricule-se na lectio", "Fale conosco no WhatsApp" (voz institucional).
  Bio: "uma escola online que serve famílias educadoras".
- Verificar com: `grep -rniP "\b(d|n|pel)?[oa]s?\s+(meu|minha|seu|sua|nosso|nossa)s?\b" --include=*.html .`

## Simetria — regra obrigatória (o professor faz questão)
Usar sempre as medidas de `:root`; nunca valores soltos de padding/margin para seções e caixas.
O modelo é alinhado à esquerda: "right" maior que "left" é normal; o que precisa bater é top ≈ bottom.
- `--gutter: clamp(28px, 6vw, 40px)`: margem lateral do conteúdo (28 px no celular).
- `--section-y: clamp(64px, 10vw, 96px)`: espaço acima e abaixo de toda camada (64 px celular / 96 px computador).
- `--box-pad: clamp(22px, 5vw, 32px)`: espaço interno igual nos quatro lados de cartões e caixas.
- Títulos e parágrafos não têm margem própria: o espaço entre eles vem do `gap` dos blocos (`.stack`, `.head`…).
- Botões lado a lado ou empilhados têm a mesma largura.
- ESPAÇO ENTRE BLOCOS (pedido do professor): dentro de cada camada, a distância visível entre um bloco e o
  seguinte é SEMPRE a mesma. Bloco = rótulo, título, parágrafo, citação (com autor), grupo de botões, lista,
  quadro/cartão, grupo de valores do Pix, foto com legenda. Citação bíblica e referência
  (`blockquote p` → `cite`): METADE do `--block-gap` (16 px celular / 22 px computador; pedido do professor, dez./2026). Medidas (`:root`):
  `--block-gap` 32 px celular / 44 px computador (entre blocos de uma camada);
  `--box-gap` 22–26 px (entre blocos DENTRO de um quadro/cartão);
  `--tight-gap` 14 px (dentro de um mesmo bloco: dois botões, valores do Pix, nome + linha de baixo);
  `--list-gap` 16 px (itens de uma lista). Nunca usar outros valores de gap/margem entre blocos.
  Isso só funciona porque TODO bloco de texto tem `text-box: trim-both cap alphabetic` (vai da altura das maiúsculas
  à linha de base). Conferir com `node ferramentas/medir-blocos.js 390` e `... 1280`: todos os pares devem dar
  32/44, 14, 22–26 ou 16 (a capa do livro soma +12 da sombra).
- Faixas azuis (`.band`) usam o mesmo `--section-y` das outras camadas (não são mais compactas).
- Única exceção: a abertura da página inicial no celular (36 px acima da foto, ver acima).
- Exceção 2 (pedido do professor): em "O professor" ao lado da fotinho (`.byline`), o rótulo e o nome ficam à
  distância de uma troca de linha do texto (altura da linha − altura das maiúsculas ≈ 16–17 px), não do --block-gap.
- Rodapé usa metade de `--section-y`.

- Simetria ÓPTICA: `text-box: trim-* cap alphabetic` corta a folga invisível acima do primeiro texto e abaixo do
  último texto de cada bloco (bloco `@supports` no fim de `estilo.css`). Sem isso, rótulos `.caps` no topo das
  camadas sobravam ~7 px a mais. Elementos que desenham além da caixa (sombra da capa, anel da foto) compensam
  com margem (`.book-cover { margin-bottom: 12px }`, `.byline img { margin-block: 5px }`).
  Quando o H1 abre a camada sem rótulo acima, `.hero-copy > h1:first-child { margin-top: .1em }` compensa as
  hastes altas e os acentos que passam da altura das maiúsculas.

**Verificação antes de entregar qualquer página nova ou alterada:**
1. `python3 -m http.server 8765` na raiz.
2. `PNGJS_DIR=<pasta com pngjs> node ferramentas/medir-simetria-pixels.js` (mede pelos PIXELS o que o olho vê:
   do topo da camada ao primeiro pixel visível e do último pixel à base; é a medição que vale).
   `ferramentas/medir-simetria.js` (caixas de texto) fica como apoio. Diferença aceitável: até ~5 px, vinda só de
   partes das letras abaixo da linha (g, p, ç) ou acentos.
3. Em 390 px e 1280 px, top ≈ bottom e left ≈ right em cada camada (diferença máxima ~3 px,
   que é o espaço natural das letras). Texto alinhado à esquerda pode ter "right" um pouco maior.
4. Conferir que não há rolagem horizontal em 390 px e mandar captura do celular ao professor.

## Fluxo de trabalho
- Commits no branch de trabalho da sessão; o professor publica fazendo merge do pull request no GitHub.
- Forma de trabalho combinada: ir guardando as alterações no branch (commit + push, sem abrir PR) e só abrir
  o pull request QUANDO o professor pedir, já com todas as alterações acumuladas. Ao entregar, dar o link do PR
  logo no início da resposta (se o anterior já foi publicado, abrir um novo). As alterações já aparecem na prévia
  do Cloudflare do branch: https://<branch-com-hifens>.marlonpevidor.pages.dev
  (ex.: branch `claude/copy-home` → https://claude-copy-home.marlonpevidor.pages.dev; depois da mudança para o
  projeto novo, https://<branch-com-hifens>.cassiciacum.pages.dev)
  Cloudflare atualiza sozinho em ~1 minuto.
- Textos em português do Brasil. Mapa do site anterior à reforma do Cassiciacum: `levantamento-site/CONTEUDO.md`
  (pasta local, não versionada).

## Cursos pagos (decisão do professor)
- NÃO construir login, cadastro nem pagamento no site. O pagamento e as aulas pagas ficam na Hotmart (área de
  membros com vídeos protegidos). O site tem só a página de venda de cada grau e a sala de aula com as aulas
  gratuitas (as pagas aparecem listadas com cadeado).
- Os botões "Matricule-se na lectio / no collegium" usam `HOTMART_LECTIO_URL` e `HOTMART_COLLEGIUM_URL`.
- Vídeos de aulas pagas: hospedar na Hotmart, não no YouTube (link não listado continua visível no código-fonte).
- Grau I: lectio gravada R$ 247/mês; collegium R$ 447/mês (substitui a lectio); 12 meses a partir da entrada;
  collegium com 4 encontros online por ano (sábados de abril, junho, setembro e novembro), 5 a 12 alunos.

## Pendências conhecidas
- Links da Hotmart (`HOTMART_LECTIO_URL`, `HOTMART_COLLEGIUM_URL`) em `grau-i/index.html`.
- Capa real do livro.
- Aulas e vídeos do Grau I (hoje 2 aulas, ambas gratuitas e sem vídeo).
- Datas exatas dos encontros do collegium.
- Legenda "Fundador do Cassiciacum" abaixo da foto (a confirmar).
- Página inicial: depoimentos reais (bloco oculto), garantia da Hotmart, "método iceberg" (texto apagado; o professor vai escrever),
  resposta sobre leitura em inglês, sentido de "continuar custa menos" na oferta.
