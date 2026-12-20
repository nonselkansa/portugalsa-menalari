# Fontes de trabalho

Arquivos obtidos em 20 de dezembro de 2026; a data indica o download, não necessariamente a última atualização da origem. São retratos das fontes, que podem mudar independentemente. Não editar os originais; trabalhar em arquivos separados e registrar a versão usada.

| Arquivo local | Origem | SHA-256 |
| --- | --- | --- |
| [word-list.csv](../fontes/oficial/word-list.csv) | [CSV oficial](https://cdn.globasa.net/api2/word-list.csv) | `c958437f8be35725d78eaabe87a03ab7097774963024e7b381bc429e97a64753` |
| [standard.json](../fontes/oficial/standard.json) | [JSON oficial](https://cdn.globasa.net/api2/standard.json) | `3bd4c9ae04a5f57dab718e6ff58b037c5eb798c8cd7381fbee1b477d83d6485a` |

O CSV foi lido como UTF-8, possui 23 colunas e 10.149 linhas de dados com 23 campos cada. Há colunas de tradução para inglês, esperanto, espanhol, alemão, francês, russo, chinês, hindi e árabe; não há uma para português. O JSON é um objeto com 10.128 verbetes, indexados por chave, e inclui `term`, `word class`, `category`, `trans`, `trans_v2` e `etymology` nos dados inspecionados. Não foi encontrada a chave `por` em `trans`. A diferença entre as contagens e os casos especiais foram investigados em [mapeamento.md](mapeamento.md).

[Documentação oficial da API](https://github.com/Globasa-Team/globasa-docs/blob/main/api.md) · [Formato standard](https://github.com/Globasa-Team/globasa-docs/blob/main/api2-standard.md) · [Guia da planilha](https://github.com/Globasa-Team/globasa-docs/blob/main/user_world_list_editor.md)

O usuário autorizou usar como apoio duas listas de 500 palavras. As cópias locais ficam em `fontes/500-palavras-globasa.md` e `fontes/500-palavras-globasa-portugues.md`; elas não fazem parte do repositório porque sua procedência ainda não foi verificada. Para recuperá-las nesta máquina, copie os arquivos de mesmo nome de `~/Downloads/` para `fontes/`. Em outra máquina, será necessário obter as cópias originais com o responsável pelo projeto. Sua qualidade ainda deve ser conferida; não substituem as fontes oficiais nem a revisão humana.

A [página oficial de licença](https://www.globasa.net/eng/max/izindoku) informa que o autor principal renunciou, na medida permitida por lei, aos direitos sobre o projeto Globasa e seu site; o rodapé menciona também o conteúdo do site. Ela não identifica expressamente o CSV da API, o JSON nem as listas locais de apoio. O usuário considera que o CSV, o JSON e a planilha seguem essa mesma licença; isso ainda não foi confirmado de forma independente para cada arquivo. O CSV e o JSON oficiais podem ser versionados conforme a orientação do usuário; as condições e a proveniência das listas locais de apoio são distintas e ainda não foram confirmadas. Ainda não há tradução validada neste projeto.

Para reproduzir o mapeamento após clonar o repositório, execute `python3 scripts/mapear_fontes.py`. O script usa os dois retratos oficiais versionados e gera `dados/mapeamento-fontes.json` localmente. As listas de apoio não são necessárias para executá-lo.
