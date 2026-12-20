'use strict';

const query = document.querySelector('#query');
const summary = document.querySelector('#summary');
const results = document.querySelector('#results');
const status = document.querySelector('#status');
const normalizar = texto => texto.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLocaleLowerCase('pt-BR').trim();

if (!Array.isArray(window.VERBETES)) {
  status.textContent = 'Dados não encontrados. Gere o site conforme as instruções do projeto.';
} else {
  const entradas = window.VERBETES.map(entrada => ({
    ...entrada,
    termoBusca: normalizar(entrada.term),
    traducoesBusca: entrada.grupos.flatMap(grupo => grupo.traducoes.map(normalizar))
  }));
  status.textContent = `${entradas.length.toLocaleString('pt-BR')} verbetes disponíveis offline.`;

  function prioridade(valor, busca) {
    if (valor === busca) return 0;
    let posicao = valor.indexOf(busca);
    let prefixo = false;
    while (posicao !== -1) {
      if (posicao === 0 || !/[\p{L}\p{N}]/u.test(valor[posicao - 1])) {
        const fim = posicao + busca.length;
        if (fim === valor.length || !/[\p{L}\p{N}]/u.test(valor[fim])) return 1;
        prefixo = true;
      }
      posicao = valor.indexOf(busca, posicao + 1);
    }
    return prefixo ? 2 : Infinity;
  }

  function buscar() {
    const texto = normalizar(query.value);
    results.replaceChildren();
    if (!texto) {
      summary.textContent = 'Digite uma palavra ou expressão para pesquisar.';
      return;
    }
    const direcao = document.querySelector('input[name="direction"]:checked').value;
    const encontrados = [];
    for (const entrada of entradas) {
      let melhor = Infinity;
      if (direcao !== 'por') melhor = prioridade(entrada.termoBusca, texto);
      if (direcao !== 'glb') {
        for (const traducao of entrada.traducoesBusca) melhor = Math.min(melhor, prioridade(traducao, texto));
      }
      if (melhor !== Infinity) encontrados.push({entrada, melhor});
    }
    encontrados.sort((a, b) => a.melhor - b.melhor || a.entrada.term.localeCompare(b.entrada.term, 'pt-BR') || a.entrada.slug.localeCompare(b.entrada.slug, 'pt-BR'));
    const limite = 100;
    summary.textContent = `${encontrados.length.toLocaleString('pt-BR')} resultado(s).` + (encontrados.length > limite ? ` Exibindo os primeiros ${limite}; refine a busca para ver outros.` : '');
    for (const {entrada} of encontrados.slice(0, limite)) {
      const article = document.createElement('article');
      article.className = 'entry';
      const titulo = document.createElement('h2');
      titulo.textContent = entrada.term;
      article.append(titulo);
      const slug = document.createElement('p');
      slug.className = 'search-match';
      slug.textContent = `Identificador: ${entrada.slug} · Estado: ${entrada.status === 'validado' ? 'validado' : entrada.status === 'em_traducao' ? 'em tradução' : 'aguarda revisão'}`;
      article.append(slug);
      for (const grupo of entrada.grupos) {
        const p = document.createElement('p');
        p.className = 'translations';
        const classe = document.createElement('strong');
        classe.textContent = grupo.classe + ': ';
        p.append(classe, document.createTextNode(grupo.traducoes.join('; ')));
        article.append(p);
      }
      results.append(article);
    }
  }
  query.addEventListener('input', buscar);
  document.querySelectorAll('input[name="direction"]').forEach(radio => radio.addEventListener('change', buscar));
  document.querySelector('#clear').addEventListener('click', () => { query.value = ''; buscar(); query.focus(); });
  buscar();
}
