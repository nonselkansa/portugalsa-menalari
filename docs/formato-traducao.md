# Formato de trabalho para a tradução

O arquivo de trabalho é [`dados/traducoes.json`](../dados/traducoes.json), em UTF-8. Ele guarda somente as traduções e metadados de revisão, separados das fontes oficiais. A chave de cada verbete é o **slug exato do JSON standard**, não a palavra exibida nem o número de linha do CSV. O código `por` é uma escolha compatível com a convenção de três letras documentada pelo projeto, ainda não confirmada como formato de importação oficial.

A raiz contém `versao_formato`, `idioma`, `variante_padrao`, `fonte_standard_sha256` e `verbetes`. Cada verbete presente terá os seguintes campos:

- `term`: grafia exibida na versão de origem; serve para conferência, não para identificar o verbete.
- `grupos`: lista ordenada de objetos com `classe` e `traducoes`. `classe` é um rótulo gramatical em português; `traducoes` é uma lista ordenada de strings, preservando sentidos, esclarecimentos e variantes relevantes. As convenções exatas de abreviação ainda serão definidas com exemplos reais.
- `status`: `em_traducao`, `para_revisao` ou `validado`. Somente o usuário pode confirmar o último estado.
- `fontes`: lista de referências específicas utilizadas na tradução e na verificação, com localização suficiente para reencontrá-las.
- `duvidas`: lista de dúvidas ou decisões pendentes. Um verbete validado não deve ter dúvidas pendentes.
- `revisao`: objeto com `responsavel` e `data` em formato AAAA-MM-DD; usar `null` enquanto não houver revisão confirmada.

Exemplo **ilustrativo e fictício**, não é um verbete traduzido:

```json
{
  "slug-exemplo": {
    "term": "termo-exemplo",
    "grupos": [
      {"classe": "subst.", "traducoes": ["tradução proposta", "outra tradução"]}
    ],
    "status": "para_revisao",
    "fontes": ["referência consultada e localização"],
    "duvidas": ["questão a esclarecer"],
    "revisao": null
  }
}
```

Ausência em `verbetes` significa **não iniciado**, não uma tradução vazia. Não marcar como validada uma tradução automática ou não revisada. Usar português brasileiro e registrar variantes pertinentes; não presumir que um termo tenha os mesmos sentidos em todos os idiomas. A lista local das 500 palavras é apoio a conferir, não autoridade automática.

## Conversão e atualização

O formato é intermediário, não afirma ser aceito pela planilha oficial. Os grupos da API em `trans` são listas de listas de strings, e o retrato atual também inclui `trans_v2`; rótulos e representação precisam ser definidos e testados antes de gerar qualquer exportação. Não gerar `trans.por` e `trans_v2.por` de forma divergente nem sobrescrever os dados oficiais. Uma futura exportação para planilha deverá considerar as duas linhas de `kokoyow` e os demais casos de desambiguação.

O hash na raiz vincula o trabalho ao JSON de origem. Ao atualizar as fontes, comparar verbetes e sentidos, detectar inclusões, exclusões e mudanças antes de migrar traduções; linhas de CSV podem mudar de posição.

Execute `python3 scripts/verificar_traducoes.py` para verificar a estrutura dos campos, chaves JSON repetidas, o hash, a correspondência dos slugs e termos, os estados de revisão e a quantidade de verbetes ainda não iniciados. A ausência de um verbete é informada como cobertura, não tratada como erro. O script não verifica a qualidade linguística, a adequação das classes e sentidos à fonte ou a confirmação da revisão pelo usuário; a validação técnica e a revisão linguística são tarefas distintas.
