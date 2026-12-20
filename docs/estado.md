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
- Preparar lotes pequenos com fontes e dúvidas; o usuário revisará os verbetes antes de serem marcados como validados.
- Usar os arquivos de 500 palavras como apoio, conferindo sua qualidade.
- Seguir a estrutura documentada pela API quando adequada; se necessário, propor um formato claro e fácil de transformar por ferramentas e IA. Preservar a identificação do verbete para facilitar a integração.
- Um contato do projeto informou que as traduções são mantidas em Google Sheets e que poderá conceder acesso à planilha após avaliar uma amostra. O objetivo do usuário é concluir o dicionário inteiro antes de apresentar o produto; integração automática não está garantida.

## Questões em aberto

- Confirmar o formato de importação de português na planilha oficial e a proveniência das listas de apoio quando necessário.
- Definir os critérios editoriais e o tamanho dos lotes de tradução. Acompanhar revisão e eventuais divergências sem confundir traduções propostas com validadas.

## Próxima sessão

Definir critérios editoriais e preparar o primeiro lote de tradução para revisão, visando a tradução integral. Comparar a versão anterior quando for estudar o reaproveitamento do site. Criar validação do formato e revisar os casos em que a fonte oficial mudar.

## Continuidade e fluxo

- `AGENTS.md` define os comandos `#next`, `#approved`, `#review`, `#correct` e `#commit`. A próxima microsprint só deve ser implementada após proposta e aprovação.
- A microsprint anterior investigou as fontes, preparou o mapeamento e definiu um formato inicial de tradução; não produziu traduções. Em seguida, a microsprint de instruções criou `AGENTS.md` e atualizou a documentação do fluxo entre sessões.
- Próximo `#next`: analisar esse resultado e propor uma microsprint de critérios editoriais e primeiro lote, delimitando tamanho e revisão. Não iniciar o lote antes da aprovação.

## Revisão da microsprint de instruções

- Em 20 de dezembro de 2026, foram revisados `AGENTS.md`, documentação, estado do Git e verificação básica dos dados. `AGENTS.md` tem 34 linhas; o mapeamento foi regenerado sem pendências e o JSON de traduções é sintaticamente válido.
- Achado médio corrigido: as fontes oficiais deixaram de ser ignoradas, conforme a orientação do usuário sobre a licença. As listas de apoio continuam locais e ignoradas; [fontes.md](fontes.md) explica como obtê-las e como reproduzir o mapeamento.
- Achado baixo corrigido: a descrição das contagens e a continuidade agora refletem a investigação concluída e a microsprint de instruções.
- O repositório ainda não tem commits; todo o trabalho não ignorado está como arquivo novo. Isso deverá ser considerado no primeiro `#commit`.
- Nova `#review` concluída em 20 de dezembro de 2026: nenhum problema adicional identificado nas correções. Fontes oficiais incluíveis no Git; listas de apoio e mapeamento gerado permanecem ignorados. Script executado sem correspondências pendentes, hashes conferidos e JSON de traduções validado sintaticamente.
- Próximo passo: `#commit` e, em outra sessão, `#next` para propor a próxima microsprint.
