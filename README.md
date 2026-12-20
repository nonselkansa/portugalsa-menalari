# Menalari em português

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

## Publicação

O dicionário pode ser consultado em [Menalari em português](https://nonselkansa.github.io/portugalsa-menalari/).

O fluxo `.github/workflows/site.yml` gera os dados a partir das traduções versionadas e publica a pasta `site` no GitHub Pages a cada atualização da branch `main`. A verificação técnica precisa passar antes da publicação. O arquivo gerado `site/dados.js` continua ignorado pelo Git.
