# Estado do projeto

Atualizado em 20 de dezembro de 2026.

## Objetivo

Construir um dicionário simples de Globasa em português e, sobretudo, produzir dados de alta qualidade que possam ser avaliados por responsáveis pelo dicionário oficial. A eventual incorporação depende da avaliação e das exigências do projeto oficial.

## O que foi encontrado

- A pasta deste projeto começou vazia de arquivos de trabalho.
- Em Downloads há `menalari-20261220T175821Z-1-001.zip`, um dicionário offline Globasa–inglês anterior. Ele contém HTML, CSS, JavaScript, dados e índice de busca; seu README aponta para `https://cdn.globasa.net/api2/standard.json`.
- A cópia de dados no arquivo informa atualização em 1º de outubro de 2026. Ela inclui campos `trans` e `trans_v2` para várias línguas. A aplicação anterior usa `trans.eng` e um índice de busca em inglês; portanto, uma tradução exige também adaptar a busca e determinar como manter os formatos coerentes.
- Há dois arquivos de 500 palavras de Globasa em Downloads. Seu uso como apoio foi autorizado; sua qualidade ainda precisa ser avaliada.
- A [documentação da API](https://github.com/Globasa-Team/globasa-docs/blob/main/api.md) descreve um CSV bruto exportado da planilha e arquivos processados. O [formato standard](https://github.com/Globasa-Team/globasa-docs/blob/main/api2-standard.md) organiza verbetes por slug e traduções por código de idioma em grupos. O [guia de edição](https://github.com/Globasa-Team/globasa-docs/blob/main/user_world_list_editor.md) diz que a planilha alimenta o dicionário e que seus cabeçalhos não devem ser alterados. A documentação pode estar desatualizada; é preciso conferir os arquivos reais.
- Em 20 de dezembro de 2026, foram baixados o CSV e o JSON oficiais. O CSV tem 10.149 linhas de dados e 23 colunas; não há coluna de tradução em português. O JSON tem 10.128 verbetes e não contém `por` em `trans`. A diferença entre as contagens foi investigada: há 20 linhas sem palavra e duas linhas para `kokoyow`, que corresponde a um slug. Ver [mapeamento](mapeamento.md).
- A [página oficial de licença](https://www.globasa.net/eng/max/izindoku) declara renúncia de direitos sobre o projeto e o site. O usuário considera que a mesma licença vale para o CSV, o JSON e a planilha; essa interpretação não foi confirmada independentemente para cada arquivo. O formato de importação permanece a confirmar.
- O Git 2.56.0 está instalado e o repositório foi inicializado. [Mapeamento](mapeamento.md) e [formato de tradução](formato-traducao.md) preparados; ainda não há tradução validada.

## Decisões tomadas

- Usar português brasileiro como padrão, registrando variantes de outros países quando forem úteis.
- O usuário aprovou cinco lotes de propostas e fará a revisão linguística posteriormente; somente ele poderá marcar verbetes como validados.
- Usar os arquivos de 500 palavras como apoio, conferindo sua qualidade.
- Seguir a estrutura documentada pela API quando adequada; se necessário, propor um formato claro e fácil de transformar por ferramentas e IA. Preservar a identificação do verbete para facilitar a integração.
- Um contato do projeto informou que as traduções são mantidas em Google Sheets e que poderá conceder acesso à planilha após avaliar uma amostra. O objetivo do usuário é concluir o dicionário inteiro antes de apresentar o produto; integração automática não está garantida.

## Questões em aberto

- Confirmar o formato de importação de português na planilha oficial e a proveniência das listas de apoio quando necessário.
- Consolidar os critérios editoriais conforme necessário e acompanhar as divergências sem confundir traduções propostas com validadas.

## Próxima sessão

Propor a próxima microsprint com `#next`. O refinamento com o usuário ficou para depois da conclusão, em [refinamento.md](refinamento.md). Comparar a versão anterior quando for estudar o reaproveitamento do site.

## Continuidade e fluxo

- Microsprint de avaliação do site anterior aprovada e concluída em 20 de dezembro de 2026: foi examinado o pacote local `~/Downloads/menalari-20261220T175821Z-1-001.zip`, sem alterá-lo. Ele contém uma página estática que abre offline, CSS responsivo com tema escuro, JavaScript de busca e arquivos de dados carregados como scripts. Há controles de direção, rótulos de busca e região de resultados anunciada a leitores de tela. A avaliação foi por leitura dos arquivos, sem teste no navegador.
- O aplicativo anterior usa `trans.eng` e um índice oficial de busca **em inglês**; o atual `dados/traducoes.json` tem grupos de classes e traduções em português, identificados por slug e vinculados pelo hash ao retrato `standard.json`. Recomenda-se adaptar a interface e o CSS anteriores, gerar dados estáticos próprios a partir das propostas e buscar diretamente nos termos e nas traduções em português, preservando grupos e slugs. Normalizar acentos e priorizar correspondências exatas, prefixos e trechos; conferir os resultados e a acessibilidade no navegador. A busca aproximada do aplicativo anterior é opcional e não é necessária para a primeira versão.
- O atualizador PowerShell anterior baixa o standard e o índice inglês mais recentes: não deve ser reaproveitado para atualizar automaticamente a versão em português, pois mudaria a fonte sem reconciliar as traduções. A página deverá identificar claramente as traduções como propostas não validadas e registrar a procedência. A forma de empacotar os dados para abertura offline, o desempenho e o ambiente de publicação ainda precisam ser verificados na implementação; a compatibilidade com a planilha oficial continua não confirmada.
- Próximo passo recomendado: propor uma microsprint de implementação do site mínimo, com geração local dos dados, busca bidirecional e verificações proporcionais. Esta avaliação não implementou o site nem revisou linguisticamente as traduções.
- `#review` da avaliação em 20 de dezembro de 2026: o escopo e as conclusões foram conferidos com os arquivos do pacote e com o formato das traduções; nenhum problema adicional identificado. A integridade do ZIP, a verificação técnica dos 10.128 verbetes e `git diff --check` passaram. Não houve teste no navegador nem revisão linguística. Próximo comando recomendado: `#commit`, se o usuário quiser registrar a avaliação.
- Microsprint de validação técnica aprovada e implementada em 20 de dezembro de 2026: `scripts/verificar_traducoes.py` verifica estrutura, hash da fonte, slugs, termos, preenchimento e coerência dos estados de revisão; informa também a cobertura. A execução identificou 10.128 propostas `para_revisao`, nenhum verbete não iniciado e nenhum erro técnico. Cópias temporárias com hash, slug, grupo e revisão inválidos foram rejeitadas. A verificação não avalia qualidade linguística nem confirma a autoria da revisão.
- `#review` da validação técnica em 20 de dezembro de 2026: **médio, corrigido e verificado** — o carregamento JSON aceitava chaves repetidas silenciosamente; em cópia temporária, um slug duplicado passou pela verificação e apenas a última ocorrência foi considerada. A conferência independente não encontrou chaves repetidas nos arquivos atuais de traduções e fonte.
- `#correct` em 20 de dezembro de 2026: o carregamento passou a rejeitar chaves repetidas nos dois arquivos. Cópias temporárias com slug duplicado, campo aninhado duplicado e campo duplicado na fonte foram rejeitadas; a execução com os dados atuais e `git diff --check` passaram.
- Nova `#review` em 20 de dezembro de 2026: a correção foi reexaminada e os três casos de chaves duplicadas foram novamente rejeitados. O verificador passou nos 10.128 verbetes atuais e `git diff --check` passou; nenhum problema adicional identificado.
- Em 20 de dezembro de 2026, o usuário aprovou iniciar a tradução integral em cinco lotes, com revisão linguística minuciosa posterior por ele. A ordem é a das chaves do retrato standard: lote 1, posições 1–2.026 (`-bol` a `dongwigine`); lote 2, 2.027–4.052 (`dongwipul` a `insan`); lote 3, 4.053–6.078 (`insandukugi` a `meliyen`); lote 4, 6.079–8.103 (`melodi` a `salsa`); lote 5, 8.104–10.128 (`saluba` a `zyaratuyen`).
- Lote 1 completo em propostas: 2.026 verbetes de `-bol` a `dongwigine`. Os primeiros 100 foram traduzidos manualmente; os 1.926 seguintes, com Google Tradutor a partir de `trans_v2.eng`, em 20 de dezembro de 2026. Todos aguardam revisão do usuário; nenhum foi validado. A tradução automática pode conter erros de sentido, classe ou contexto.
- Verificação técnica concluída: JSON, hash da fonte, ordem e identidade dos 2.026 slugs e termos, status e preenchimento; nos 1.926 automáticos, quantidades de grupos e traduções conferidas com a fonte. Isso não verifica a qualidade linguística.
- Lote 2 completo em propostas: 2.026 verbetes de `dongwipul` a `insan`, traduzidos pelo Google Tradutor a partir de `trans_v2.eng`, em 20 de dezembro de 2026. A tradução automática pode conter erros de sentido, classe ou contexto; todos aguardam revisão do usuário.
- Verificação técnica do lote 2 concluída: hash, ordem e identidade dos slugs e termos, status, fontes, preenchimento e quantidades de grupos e traduções em relação à fonte. Isso não verifica a qualidade linguística.
- Lote 3 completo em propostas: 2.026 verbetes de `insandukugi` a `meliyen`, traduzidos pelo Google Tradutor a partir de `trans_v2.eng`, em 20 de dezembro de 2026. Em `makaroni`, o campo inglês apresenta erro de separação de classe e significado; a proposta foi feita a partir de `macaroni` e conferida com o espanhol `macarrones`, registrando a divergência. Todos aguardam revisão do usuário; a tradução automática pode conter erros.
- Verificação técnica do lote 3 concluída: hash, ordem, slugs, termos, status, fontes, preenchimento e quantidades de grupos e traduções em relação à fonte, com a exceção `makaroni` verificada separadamente. A qualidade linguística não foi avaliada.
- Lote 4 completo em propostas: 2.025 verbetes de `melodi` a `salsa`, traduzidos pelo Google Tradutor a partir de `trans_v2.eng`, em 20 de dezembro de 2026. Em `posjawgu`, a fonte inglesa combina classes e sentidos; a proposta foi ajustada usando também o espanhol. Os rótulos incomuns `v.trr` em `parexangi` e `v.ntr` em `rixoru` e `rujotaycu` foram interpretados como transitivo e intransitivo, respectivamente, e anotados. Todos aguardam revisão do usuário; a tradução automática pode conter erros.
- Verificação técnica do lote 4 concluída: hash, ordem, slugs, termos, status, fontes, preenchimento e quantidades de grupos e traduções em relação à fonte, com `posjawgu` verificado separadamente e rótulos incomuns registrados. A qualidade linguística não foi avaliada.
- Lote 5 completo em propostas: 2.025 verbetes de `saluba` a `zyaratuyen`, traduzidos pelo Google Tradutor a partir de `trans_v2.eng`, em 20 de dezembro de 2026. Em `solpulgi`, o rótulo `b.oj` da fonte para formas verbais foi interpretado como verbo transitivo e anotado. Todos aguardam revisão do usuário; a tradução automática pode conter erros.
- Verificação técnica do lote 5 concluída: hash, ordem, slugs, termos, status, fontes, preenchimento e quantidades de grupos e traduções em relação à fonte. A qualidade linguística não foi avaliada.
- Os cinco lotes totalizam 10.128 propostas. A comparação inicial com o espanhol permanece **incompleta**: há tradução espanhola em 9.539 verbetes e ela falta em 589. Em 20 de dezembro de 2026, os significados espanhóis foram traduzidos automaticamente pelo Google Tradutor e comparados por sobreposição textual com as propostas em português, sem distinguir classes na comparação. Foram registrados 3.346 candidatos em 2.298 verbetes em `dados/comparacao-espanhol.csv`; são indícios, não divergências confirmadas, pois há sinônimos e erros da tradução automática. O método também não detecta todas as divergências. Foram corrigidos 17 verbetes após conferência pontual de inglês e espanhol e cinco rótulos gramaticais `definitivo` para `definido`; as propostas permanecem sem validação do usuário. A comparação não constitui revisão linguística completa. Próximo passo: examinar os candidatos e demais casos necessários antes de considerar concluída a verificação com espanhol; a validação linguística final será do usuário.
- Continuação da verificação: mais 54 verbetes receberam correções pontuais após consulta ao inglês e ao espanhol. O CSV identifica esses verbetes como parcialmente corrigidos, sem afirmar que todos os seus candidatos foram resolvidos; os demais permanecem pendentes. O conteúdo do CSV reflete a triagem inicial, e pode incluir falsos positivos e candidatos já alterados. A verificação integral ainda não foi concluída.
- Critérios iniciais: português brasileiro, classes explícitas, preservação dos sentidos identificáveis na fonte e registro das dúvidas; não presumir equivalência literal de afixos entre idiomas. Estes critérios podem ser ajustados quando necessário ao traduzir.

## Revisão das traduções e da triagem

- Em 20 de dezembro de 2026, a revisão confirmou 10.128 slugs na ordem da fonte, hash correspondente, todos com status `para_revisao` e sem revisão confirmada. O CSV tem 3.346 registros em 2.298 verbetes; `git diff --check` passou.
- **Médio — classes gramaticais incorretas, corrigido:** os 22 grupos com `animar` foram ajustados para `animado` ou `objeto direto animado`. A verificação confirmou as 22 correções e nenhum rótulo restante com `animar`.
- **Médio — triagem não reproduzível, corrigido quanto aos candidatos:** foram preservados os insumos recuperados e reconstruídos da sessão e um script local. A execução reproduziu os 3.346 candidatos na mesma ordem, sem acesso ao serviço externo. Não é prova independente da exatidão do estado histórico completo nem da qualidade linguística.
- **Baixo — controle de andamento incompleto, corrigido quanto ao registro:** o CSV passou a ter uma coluna de decisão por candidato, inicialmente vazia. As 89 situações de correção pontual foram preservadas; decisões individuais serão registradas no refinamento posterior.
- A investigação de todos os candidatos em espanhol foi adiada por decisão do usuário para a fase posterior descrita em [refinamento.md](refinamento.md); não foi concluída nem é considerada validação linguística.
- `#correct` verificado em 20 de dezembro de 2026: hash, ordem, slugs, estados, as 22 classes, 3.346 linhas e decisões individuais conferidos; reprodução da triagem e `git diff --check` passaram. Próximo comando recomendado: `#review` das correções.
- Nova `#review` em 20 de dezembro de 2026: nenhum problema adicional identificado nas correções. Conferidos os 22 rótulos, os 10.128 slugs e estados, o hash da fonte, as 3.346 linhas da triagem, os campos de decisão vazios e as 89 situações de correção pontual; os candidatos não têm identificadores repetidos. A reprodução local e `git diff --check` passaram. A revisão linguística e o exame dos candidatos continuam adiados para a fase de refinamento. Próximo comando recomendado: `#commit`, se o usuário quiser registrar estas alterações.

- `AGENTS.md` define os comandos `#next`, `#approved`, `#review`, `#correct` e `#commit`. A próxima microsprint só deve ser implementada após proposta e aprovação.
- A microsprint anterior investigou as fontes, preparou o mapeamento e definiu um formato inicial de tradução; não produziu traduções. Em seguida, a microsprint de instruções criou `AGENTS.md` e atualizou a documentação do fluxo entre sessões.
- A proposta seguinte foi alterada e aprovada pelo usuário: traduzir o primeiro dos cinco lotes, deixando a revisão linguística para depois.

## Revisão da microsprint de instruções

- Em 20 de dezembro de 2026, foram revisados `AGENTS.md`, documentação, estado do Git e verificação básica dos dados. `AGENTS.md` tem 34 linhas; o mapeamento foi regenerado sem pendências e o JSON de traduções é sintaticamente válido.
- Achado médio corrigido: as fontes oficiais deixaram de ser ignoradas, conforme a orientação do usuário sobre a licença. As listas de apoio continuam locais e ignoradas; [fontes.md](fontes.md) explica como obtê-las e como reproduzir o mapeamento.
- Achado baixo corrigido: a descrição das contagens e a continuidade agora refletem a investigação concluída e a microsprint de instruções.
- A base foi registrada no commit `da0d265`.
- Nova `#review` concluída em 20 de dezembro de 2026: nenhum problema adicional identificado nas correções. Fontes oficiais incluíveis no Git; listas de apoio e mapeamento gerado permanecem ignorados. Script executado sem correspondências pendentes, hashes conferidos e JSON de traduções validado sintaticamente.
- A recomendação anterior de `#commit` foi cumprida; a tradução está em andamento conforme a aprovação posterior.
