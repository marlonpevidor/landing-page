/* Mestres do Cassiciacum — lista de dados da camada "Quem conduz" (index.html, #mestres).
   Para acrescentar um professor, copie um item da lista e troque os campos. O layout não muda.
   Campos:
     nome   — nome do mestre (obrigatório)
     papel  — papel no Cassiciacum, aparece acima do nome (obrigatório)
     foto   — caminho da imagem quadrada, a partir da raiz do site (opcional; sem foto, o nome fica sozinho)
     mini   — mini-biografia: o primeiro parágrafo, sempre visível (obrigatório)
     bio    — parágrafos seguintes da biografia (opcional; lista vazia para uma apresentação curta)
     fatos  — quadro ao lado: [termo, descrição, id opcional] (opcional)
   Os textos aceitam <em> (palavras estrangeiras e títulos de obras) e links <a>.
   Regras de redação: ver CLAUDE.md. Não inventar nomes, títulos nem resultados. */
window.MESTRES = [
  {
    nome: "Marlon Pevidor",
    papel: "Fundador do Cassiciacum",
    foto: "assets/marlon.webp",
    mini: "Marlon Pevidor está em sala de aula há 27 anos. Durante 17 deles, foi o que muitos de nós somos: um bom crente que não sabia integrar fé e pedagogia. Crer era uma coisa; ensinar, outra.",
    bio: [
      "A virada veio em 2015, quando descobriu, por meio de <em>Como ler livros</em>, de Mortimer Adler, o <em>trivium</em>, o <em>quadrivium</em>, as sete artes liberais e a grande conversa. Mudou a maneira de ensinar, e mudou o propósito.",
      "Antes de qualquer coisa, Marlon é discípulo de Jesus Cristo: foi convencido de seus pecados, redimido e selado pelo Espírito Santo em 1999. É casado com Kelen desde 2004 e pai de três filhos, Victoria, Arthur e Miguel, que também confessaram Jesus como Senhor.",
      "A família é membro da Igreja Batista Central de Taguatinga, em Brasília, onde Marlon serviu como diretor de educação cristã de 2021 a 2024, aplicando os princípios da educação cristã clássica no contexto da igreja local.",
      "Em 2022, aos 45 anos, Marlon recebeu a confirmação de uma vocação intelectual: formar pessoas e, em especial, professores. Dessa vocação nasceu o Cassiciacum."
    ],
    fatos: [
      ["Formação", "Licenciatura em História (UniCEUB) e em Geografia (Cruzeiro do Sul)"],
      ["Especialização", "Pós-graduação em Educação Cristã Clássica, Faculdade Internacional Cidade Viva"],
      ["Atuação", "Professor de humanidades integradas na Logos Online School"],
      ["Livro", "<em>Como transformar a mente e o coração de sua família através da educação cristã clássica</em> (<a href=\"https://a.co/d/04VDEUtd\" target=\"_blank\" rel=\"noopener\">adquira seu exemplar</a>)", "livro"],
      ["Fundação", "Cassiciacum, formação de professores cristãos clássicos"],
      ["Igreja", "Igreja Batista Central de Taguatinga, Brasília"]
    ]
  }
];

/* Desenha um cartão por mestre dentro de #mestres. */
(function () {
  var alvo = document.getElementById("mestres");
  if (!alvo) return;
  alvo.innerHTML = window.MESTRES.map(function (m) {
    var foto = m.foto ? '<img src="' + m.foto + '" alt="" width="840" height="840" loading="lazy">' : "";
    var bio = [m.mini].concat(m.bio || []).map(function (p) { return "<p>" + p + "</p>"; }).join("");
    var fatos = (m.fatos || []).length
      ? '<dl class="facts">' + m.fatos.map(function (f) {
          return "<div" + (f[2] ? ' id="' + f[2] + '"' : "") + "><dt>" + f[0] + "</dt><dd>" + f[1] + "</dd></div>";
        }).join("") + "</dl>"
      : "";
    return '<article class="mestre"><div class="stack"><div class="byline">' + foto +
      '<div><p class="caps">' + m.papel + "</p><h2>" + m.nome + "</h2></div></div>" + bio + "</div>" + fatos + "</article>";
  }).join("");
  // Se a página foi aberta direto em #livro (ou outra âncora de dentro do cartão), rola até ela agora que existe.
  if (location.hash && alvo.querySelector(location.hash.replace(/[^#\w-]/g, ""))) {
    alvo.querySelector(location.hash.replace(/[^#\w-]/g, "")).scrollIntoView();
  }
})();
