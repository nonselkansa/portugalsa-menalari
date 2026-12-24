# portugalsali-menalari

Dicionário Globasa–português brasileiro para consulta e preparação de traduções que possam ser avaliadas e eventualmente incorporadas pelo projeto oficial de Globasa.

O foco é a qualidade, a rastreabilidade e a utilidade dos dados. As traduções são propostas, em grande parte automáticas, e aguardam revisão linguística pelo usuário; podem conter erros.

- [Plano de trabalho](docs/plano.md)
- [Estado do projeto e decisões em aberto](docs/estado.md)
- [Fontes baixadas e proveniência](docs/fontes.md)
- [Mapeamento entre as fontes](docs/mapeamento.md)
- [Formato de trabalho da tradução](docs/formato-traducao.md)

## Consulta offline

Com Python 3 instalado, execute na raiz do projeto:

```sh
python3 scripts/gerar_site.py
```

O comando verifica as traduções e gera `site/dados.js`, arquivo local ignorado pelo Git. Abra `site/index.html` em um navegador com JavaScript habilitado. A consulta funciona sem internet; links para fontes externas exigem conexão. Após alterar as traduções, execute novamente o comando para atualizar os dados exibidos. Se a verificação falhar, os dados gerados anteriormente serão removidos e será necessário corrigir o erro e gerar novamente. A busca aceita Globasa e português, ignora acentos e encontra palavras ou seus prefixos no início de cada palavra. Correspondências completas precedem prefixos; são exibidos até 100 resultados por consulta.

O usuário conferiu no Firefox a busca nas duas direções, com e sem acentos, a navegação por teclado, a apresentação em telas menores e a consulta sem rede. Depois desses testes, a busca foi ajustada para reduzir resultados por trechos no meio de palavras; consultas nas duas direções foram conferidas no site publicado, conforme o [estado do projeto](docs/estado.md).

## Recursos de estudo

O site inclui 20 lições e uma gramática concisa traduzidas para português brasileiro, além do texto da gramática em inglês. Os arquivos Markdown usados estão em `site/recursos/`, junto às páginas HTML geradas com Pandoc 3.14. Para regenerá-las em Bash após alterar os Markdown:

```sh
nav='<nav lang="pt-BR" aria-label="Navegação"><a href="../index.html">Dicionário</a> · <a href="index.html">Recursos</a></nav>'
pandoc site/recursos/licoes.md -s -M lang=pt-BR -M 'pagetitle=Globasa — Lições para Iniciantes' --css=recursos.css -B <(printf '%s\n' "$nav") -o site/recursos/licoes.html
pandoc site/recursos/gramatica.md -s -M lang=en -M 'pagetitle=Concise Reference Grammar' --css=recursos.css -B <(printf '%s\n' "$nav") --toc --toc-depth=2 -o site/recursos/gramatica.html
pandoc site/recursos/gramatica-pt.md -s -M lang=pt-BR -M 'pagetitle=Gramática concisa de referência' --css=recursos.css -B <(printf '%s\n' "$nav") --toc --toc-depth=2 -o site/recursos/gramatica-pt.html
```

As lições e a gramática são traduções do material da comunidade Globasa e aguardam avaliação especializada. A origem de cada material está indicada na respectiva página.

## Publicação

O dicionário pode ser consultado em [portugalsali-menalari](https://nonselkansa.github.io/portugalsali-menalari/).

O fluxo `.github/workflows/site.yml` gera os dados a partir das traduções versionadas e publica a pasta `site` no GitHub Pages a cada atualização da branch `main`. A verificação técnica precisa passar antes da publicação. O arquivo gerado `site/dados.js` continua ignorado pelo Git.
