# Auditoria integral do Menalari em português

O [quadro de decisões](../dados/auditoria-integral.csv) reúne 10.128 verbetes, 13.161 grupos e 20.490 alternativas antes da execução. O piloto está incluído uma única vez. Há recomendações de alteração em **3.934 verbetes**. O quadro e a tabela a seguir preservam a auditoria original. A execução posterior está registrada abaixo.

| Lote da base | Corrigir | Melhorar | Consultar | Manter | Total |
|---|---:|---:|---:|---:|---:|
| 1 · `-bol` a `dongwigine` | 356 | 364 | 21 | 1.285 | 2.026 |
| 2 · `dongwipul` a `insan` | 427 | 377 | 19 | 1.203 | 2.026 |
| 3 · `insandukugi` a `meliyen` | 440 | 364 | 17 | 1.205 | 2.026 |
| 4 · `melodi` a `salsa` | 466 | 326 | 11 | 1.222 | 2.025 |
| 5 · `saluba` a `zyaratuyen` | 436 | 378 | 20 | 1.191 | 2.025 |
| **Total** | **2.125** | **1.809** | **88** | **6.106** | **10.128** |

## Execução autorizada

O [registro de execução](../dados/execucao-auditoria.csv) contém uma linha para cada candidato e cada consulta original. Filtre **Execução** por **Consultar** para ver as 321 pendências. A coluna **Auditoria** identifica as 88 consultas originais. Entre os demais casos, 185 não têm espanhol no retrato e 48 suscitaram dúvidas durante a conferência. Exemplos incluem a divergência entre vitória e derrota em `xekaste` e a distinção entre pessoa e órgão em `sekretaridom`.

| Lote | Correções aplicadas | Melhorias aplicadas | Sem espanhol | Novas dúvidas | Consultas originais |
|---|---:|---:|---:|---:|---:|
| 1 | 331 | 334 | 40 | 15 | 21 |
| 2 | 401 | 364 | 31 | 8 | 19 |
| 3 | 420 | 342 | 34 | 8 | 17 |
| 4 | 437 | 307 | 43 | 5 | 11 |
| 5 | 407 | 358 | 37 | 12 | 20 |
| Total | 1.996 | 1.705 | 185 | 48 | 88 |

A conferência por IA comparou cada candidato alterado com glosas de inglês, esperanto e espanhol de `trans_v2` no [retrato oficial do Menalari](../fontes/oficial/standard.json), por slug. A leitura em lotes usou glosas compactas, em parte só o primeiro equivalente de cada grupo, com consulta a alternativas adicionais em casos selecionados. O registro traz os grupos completos da auditoria. A conferência não esgotou todas as acepções de cada tradução. As terminações em esperanto ajudaram a distinguir classes. Inglês e espanhol ajudaram a separar sentidos que coincidem em esperanto.

Foram atualizadas as propostas de 3.701 verbetes, incluindo 61 do piloto. Entre os 63 candidatos do piloto, ficaram de fora `kiraykontrata` e `rixoru`, sem espanhol. Foram alteradas traduções em 4.371 grupos. As classes e sua ordem foram preservadas. Em 29 rótulos, a descrição entre parênteses foi corrigida ou esclarecida, incluindo o modo condicional de `ger`, a faixa etária aproximada de `juniyen` e a distinção entre ser e coisa nos possessivos. Repetições foram tratadas dentro da mesma classe e do mesmo grupo. O total passou a 18.850 alternativas em 13.161 grupos. Todos os registros ainda aguardam avaliação do usuário.

A base anterior de traduções tem SHA-256 `bd06828fdc238667a0919356a21c6cbd3d7425756c7877e56e98e5ffb8431e13`. A comparação verificou que só os slugs marcados como aplicados mudaram, que as referências anteriores foram preservadas e que os 10.128 estados, dúvidas e campos de revisão ficaram intactos. A triagem histórica continua reproduzível com seus próprios insumos.

## Como avaliar as propostas

Cada linha tem uma decisão principal por slug. **Corrigir** indica provável erro de sentido, classe, grafia ou símbolo. **Melhorar** inclui clareza, naturalidade, iniciais e repetições. **Consultar** preserva o texto atual até esclarecer a dúvida. **Manter** significa que a primeira passagem não identificou ajuste. Nenhum estado equivale a validação do usuário.

As sugestões são editoriais e podem tratar de apenas um grupo ou sentido. Conservar os demais. No texto atual e nas referências, a barra separa alternativas e o traço vertical separa grupos. Nas notas novas a barra pode separar grupos sucessivos. No [piloto](auditoria-piloto.md) os rótulos estão explícitos. Conferir o JSON antes de aplicar alterações, pois a pontuação das glosas também pode conter esses sinais.

### Três sentidos de esperar

| Slug | Nome proposto | Verbo proposto | Exemplo em português |
|---|---|---|---|
| `intizar` | espera | esperar (por), aguardar | Esperei pelo ônibus. |
| `gitay` | expectativa, antecipação | esperar (ter a expectativa de), antecipar, prever | Eu já esperava esse resultado. |
| `onxala` | esperança | esperar (ter esperança), ter esperança | Espero que você melhore. |

O esperanto distingue *espero* de *esperi* em `onxala`. Para os dois primeiros verbetes repete *atendo* e *atendi*. O inglês distingue *wait* de *expect*. As frases ilustram os sentidos sugeridos. A busca atual do site continua usando as traduções anteriores.

### Casos para conferir primeiro

| Slug | Problema | Recomendação e evidência |
|---|---|---|
| `semorgi` | Uma glosa muda o alvo da ação para outra pessoa. | “Tirar a própria vida” preserva o reflexivo de *mortigi sin*. |
| `globasa` | O próprio idioma aparece como “Globosa”. | Usar Globasa, como no termo original. |
| `upwasa` | “Rápido” nos dois grupos. | *Fasto* e *fasti* indicam “jejum” e “jejuar”. |
| `asalu` | “Querido” seleciona outro sentido de *honey*. | *Mielo* e *miel* indicam “mel”. |
| `inlumindo` | Infinitivos em um adjetivo, inclusive na glosa inglesa. | *Klerigita* e *iluminita* apoiam “esclarecido” e “iluminado”. |
| `myawsa` | “Miau” no único grupo verbal. | Usar “miar” para *miaŭi*. O substantivo *miaŭo* aparece separadamente em esperanto. |
| `xahu` | “Cheque” e “verificar” em xadrez. | Separar “xeque”, “dar xeque” e “xeque!” conforme a função. |

## Alcance e limites

Base local `dc37062`, com [traduções](../dados/traducoes.json) de SHA-256 `bd06828fdc238667a0919356a21c6cbd3d7425756c7877e56e98e5ffb8431e13`. A [fonte de Globasa](../fontes/oficial/standard.json) tem SHA-256 `3bd4c9ae04a5f57dab718e6ff58b037c5eb798c8cd7381fbee1b477d83d6485a`. Ver [procedência](fontes.md) e [mapeamento](mapeamento.md).

1. Foram aproveitadas as 100 decisões do piloto. Os demais verbetes passaram por leitura em lotes com o português e glosas inglesas, em geral abreviadas ao primeiro equivalente e com duplicatas ocultas nessa leitura. Os casos destacados receberam confronto adicional com as referências. A tabela traz todos os grupos das três línguas de apoio em `trans_v2`, sem a marcação de ênfase.
2. O contraste automático por verbete usou o esperanto sempre que disponível, em 10.125 registros. Só faltou nos três registros de teste `devtest`, `devtest_1` e `devtest_2`. O inglês está nos 10.128 e o espanhol em 9.539. A leitura semântica detalhada das três línguas foi seletiva. Nem toda alternativa recebeu a mesma análise do piloto.
3. A coluna de contraste compara famílias de rótulos reconhecidos e mostra exemplos de terminações regulares. N indica substantivo, Vt e Vi indicam verbos transitivos e intransitivos, Adj e Adv indicam adjetivo e advérbio. “Só PT” e “Só EO” indicam diferenças entre esses rótulos. A comparação é parcial, sobretudo em locuções, afixos e campos malformados. Uma discrepância isolada não autoriza mudar a classe nem importar um grupo.
4. Fora do piloto, regras auxiliares assinalaram 1.290 verbetes com repetições exatas no mesmo grupo, 320 com recomendações de inicial minúscula, 122 com grafias científicas e 50 com símbolos a conferir. Esses critérios podem coincidir no mesmo verbete. As grafias científicas seguem o retrato, sem atualização taxonômica independente. Conferir a distinção entre variantes, nomes comuns e nomes próprios antes de substituir.
5. Parte dos fundamentos foi montada automaticamente a partir das classes, das formas e das referências. Há sugestões pontuais e hipóteses que ainda exigem contexto. Uma indicação de infinitivo pode incluir uma expressão legítima, por exemplo uma locução ou uma fórmula de apresentação. Não usar o CSV como arquivo de substituição automática.

Foram conferidos a identidade e a ordem dos slugs, os termos, os grupos portugueses, a presença das fontes e a inclusão dos 100 casos do piloto. O verificador técnico passou. A triagem histórica em espanhol e seus campos de decisão permanecem separados. A próxima decisão cabe ao usuário após avaliar o resultado.
