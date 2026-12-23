# Segunda auditoria dos verbetes mantidos

O [CSV da segunda passagem](../dados/segunda-auditoria.csv) cobre os 6.106 verbetes e 7.300 grupos que receberam “Manter” na [auditoria integral](auditoria-integral.md). Foram sinalizados 527 verbetes. O CSV preserva o diagnóstico anterior à execução descrita abaixo.

| Ordem na primeira auditoria | Verbetes | Corrigir | Melhorar | Consultar | Sem ajuste identificado | Sem espanhol |
|---|---:|---:|---:|---:|---:|---:|
| 1–2.026 | 1.285 | 8 | 102 | 17 | 1.158 | 56 |
| 2.027–4.052 | 1.203 | 22 | 127 | 17 | 1.037 | 68 |
| 4.053–6.078 | 1.205 | 19 | 73 | 5 | 1.108 | 91 |
| 6.079–8.103 | 1.222 | 22 | 46 | 1 | 1.153 | 94 |
| 8.104–10.128 | 1.191 | 20 | 41 | 7 | 1.123 | 86 |
| **Total** | **6.106** | **91** | **389** | **47** | **5.579** | **395** |

A última coluna é um recorte do total. Dos 395 sem espanhol, 7 têm proposta de correção, 21 de melhoria e 3 ficaram para consulta.

## Como interpretar os resultados

- **Corrigir** indica provável erro de classe, sentido ou construção. Em `cibo`, o substantivo inglês *fat* virou “gordo”. O esperanto *graso* e o espanhol *grasa* sustentam “gordura”. Em `xornavi`, o verbo intransitivo *ekveli* corresponde a “zarpar”. A proposta preserva “embarcar” e “zarpar” e retira “enviar”.
- **Melhorar** indica uma alternativa de busca, distinção de sentidos ou ajuste editorial. Em `tigagon` e `tigagontul`, o português “triângulo” serve aos dois. Acrescentar “geometria” e “instrumento musical” permite escolher o verbete.
- **Consultar** reserva decisões em aberto. Em `pasya`, a tradução “acabar” pressupõe uma leitura de *be through* que o esperanto e o espanhol não deixam clara.
- **Sem ajuste identificado** registra o limite da triagem por IA. Todos os verbetes continuam aguardando revisão do usuário.

## Método e limites

A seleção reproduz a decisão “Manter” do [CSV original](../dados/auditoria-integral.csv). Cada linha foi vinculada pelo slug ao português atual e às glosas de inglês, esperanto e espanhol do [Menalari oficial](fontes.md). Foram conferidos os grupos portugueses e as referências disponíveis contra os arquivos locais. Inglês e esperanto aparecem nos 6.106 verbetes e espanhol em 5.711. A presença de uma língua no verbete não garante que ela cubra todas as acepções.

A leitura em lotes usou listas compactas de glosas, incluindo trechos com apenas o português e a classe abreviada. Parte dos cognatos simples foi tratada por semelhança ortográfica. Foram procurados verbos fora do infinitivo, conflitos de classe, fragmentos de instruções em inglês, repetições e sentidos ambíguos. A coluna de contraste gramatical foi reaproveitada da primeira passagem. As terminações e os rótulos do esperanto ajudam a reconhecer funções gramaticais, mas os grupos podem diferir entre línguas. A comparação semântica detalhada das alternativas foi seletiva. Ainda podem existir falsos positivos e erros não detectados.

## Execução após autorização

O usuário autorizou as 91 correções e 389 melhorias condicionadas à conferência individual com inglês, esperanto e espanhol. A leitura por IA comparou as glosas de cada candidato por slug, incluindo os sentidos dos grupos alterados. As propostas iniciais foram ajustadas conforme as referências. O [registro de execução](../dados/execucao-segunda-auditoria.csv) preserva as três referências disponíveis, a proposta inicial, o português anterior, o resultado e os motivos das reservas.

| Ordem original | Correções aplicadas | Melhorias aplicadas | Consultas novas |
|---|---:|---:|---:|
| 1–2.026 | 8 | 98 | 4 |
| 2.027–4.052 | 21 | 115 | 13 |
| 4.053–6.078 | 16 | 68 | 8 |
| 6.079–8.103 | 20 | 43 | 5 |
| 8.104–10.128 | 18 | 36 | 7 |
| **Total** | **83** | **360** | **37** |

Foram alterados 443 verbetes em 467 grupos. Em `minimum_te`, o rótulo inglês foi traduzido como “locução nominal”. Em `jotay`, o verbo de ligação passou a “estar” conforme *farti* e *estar*. Em `pesadahun`, *banknoto* e *billete* esclareceram o sentido de *bill* como “cédula”.

Permanecem sem alteração 8 correções e 29 melhorias. Em 28 casos falta espanhol e em 7 falta o grupo adverbial em espanhol. Em `side`, é preciso distinguir o estado de estar sentado do movimento de sentar-se. Em `xorfe_na`, falta decidir como indicar em português a construção temporal com infinitivo.

## Uso na revisão individual

Usar [traducoes.json](../dados/traducoes.json) para o português atual dos 10.128 verbetes. Associar os registros pelo campo `Slug`. Para os 480 candidatos, o resultado da segunda execução tem precedência sobre a recomendação da segunda auditoria. Todos continuam em `para_revisao`.

Há 405 consultas distintas. Para localizá-las, filtrar “Consultar” nas seguintes colunas.

| Arquivo | Coluna | Consultas |
|---|---|---:|
| [Primeira execução](../dados/execucao-auditoria.csv) | Execução | 321 |
| [Segunda auditoria](../dados/segunda-auditoria.csv) | Recomendação | 47 |
| [Segunda execução](../dados/execucao-segunda-auditoria.csv) | Execução | 37 |

Conferidos os slugs, as referências e a preservação das consultas. Ao reverter em memória os 443 verbetes a partir do registro, o SHA-256 coincidiu com o da base anterior. Passaram os verificadores de tradução e triagem, a geração local e 16 testes da busca em JavaScript com DOM simulado.

### SHA-256

- Traduções após a execução — `6f82e3ddca245d1573975722414c687b099b0a63b2cafeeb6162e1a2371fd8c5`
- Traduções antes da execução — `669b3f65b212bc408a1fd59a2990f59691251ca4bf399290953d66ccd3bee5ec`
- `fontes/oficial/standard.json` — `3bd4c9ae04a5f57dab718e6ff58b037c5eb798c8cd7381fbee1b477d83d6485a`
