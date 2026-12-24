# Instruções do projeto

## Objetivo e princípios

- Produzir um dicionário completo Globasa–português brasileiro, de alta qualidade, útil tanto para consulta quanto para uma possível contribuição ao Menalari oficial.
- Priorizar simplicidade, eficiência e eficácia. Use a solução mais simples que satisfaça o problema; não escreva 1.000 linhas quando 100 resolvem bem.
- Evitar abstrações, dependências, arquivos e testes desnecessários. Fazer verificações proporcionais à mudança e investigar falhas.
- Definir um fim claro para cada sprint e para o projeto: concluir o escopo combinado sem prolongar o trabalho com ajustes, verificações ou funcionalidades que não sejam necessários.
- Preservar alterações do usuário. Não publicar, enviar mensagens ou alterar serviços externos sem instrução explícita.
- Responder ao usuário em português brasileiro; explicar resultados, limitações e decisões relevantes com clareza.

## Revisão das dúvidas com Luna

- Leia primeiro apenas “Entrada atual” e “Retomada” de `docs/revisao-duvidas.md`. Consulte decisões pelo slug com busca direcionada. Evite carregar o histórico inteiro ou `docs/estado.md` para estes comandos.
- `#duvida`: retome a entrada pendente ou encontre a próxima dúvida na ordem abaixo. Confira somente o verbete e as referências pertinentes. Explique brevemente o problema e sugira uma solução; pesquise fora do projeto quando necessário para confirmar fatos incertos. Registre a entrada atual e aguarde a decisão.
- `#resolvido`: aplique a decisão explícita à dúvida atual, respeitando o bloqueio de gravação do revisor. Confira a alteração e registre slug, origem, dúvida, decisão, fontes e data em `docs/revisao-duvidas.md`. Registre também decisões de manter o texto. Se houver ambiguidade, pergunte. Não valide o verbete inteiro por consequência.
- Com ambos os comandos, registre a decisão e apresente a próxima dúvida na mesma rodada.
- Ordem da fila, sempre na ordem dos arquivos: `dados/execucao-auditoria.csv` com Execução=Consultar, `dados/segunda-auditoria.csv` com Recomendação=Consultar, `dados/execucao-segunda-auditoria.csv` com Execução=Consultar, depois dúvidas do JSON. Use leitura programática e o ponto de retomada por slug e origem. Confira decisões anteriores e pule somente a mesma dúvida já decidida, inclusive entre fontes. Se houver inconsistência, esclareça antes de avançar.
- Atualize entrada atual, decisões e retomada no registro. Preserve auditorias e retratos oficiais. Não grave a base junto com outro gravador. Faça conferências proporcionais à alteração, evitando verificações integrais repetidas sem necessidade.

## Comandos de microsprint

- `#next`: ler este arquivo, `docs/estado.md`, `docs/plano.md` e os demais documentos pertinentes; verificar o estado do Git e as alterações existentes. Analisar o que foi feito na microsprint anterior e propor uma microsprint pequena, com objetivo, escopo e critérios de conclusão. Apresentá-la ao usuário para aprovação e parar antes de implementar.
- `#approved`: implementar a microsprint apresentada e aprovada. Fazer as verificações apropriadas e atualizar o estado e a documentação. Se a aprovação for ambígua ou não houver proposta identificável, pedir esclarecimento antes de implementar.
- `#review`: revisar criticamente tudo o que foi feito na microsprint, incluindo código, dados, testes e documentação. Comparar com o plano aprovado, verificar consequências e registrar problemas concretos, suas localizações e gravidade. Manter a documentação de estado atualizada e informar ao usuário os achados; não marcar problemas como resolvidos sem verificação.
- `#correct`: corrigir os problemas encontrados na revisão e quaisquer outros necessários para a microsprint. Executar as verificações relevantes, atualizar a documentação e deixar o trabalho pronto para uma nova `#review`. Explicar eventuais pendências.
- `#commit`: inspecionar o estado e o diff, preservar o trabalho do usuário e criar um commit com mensagem descritiva das alterações da microsprint. Não incluir arquivos ignorados, segredos ou alterações alheias não relacionadas. Se não houver alterações para commit, informar. Não fazer push sem pedido explícito.

Uma instrução explícita posterior do usuário prevalece sobre o fluxo acima. Não iniciar uma nova microsprint automaticamente após `#review`, `#correct` ou `#commit`.

## Continuidade entre sessões

- Manter `docs/estado.md` conciso e atual: última microsprint, trabalho concluído, decisões, pendências, resultado das verificações e próximo passo recomendado. Atualizar o plano quando necessário.
- Registrar a proposta aprovada e seu estado em `docs/estado.md`, para que uma nova sessão possa continuar sem depender do histórico da conversa.
- Na revisão e no commit, conferir se o estado documentado corresponde aos arquivos e ao Git. Diferenciar trabalho concluído, pendente e apenas proposto.
- Não afirmar que dados foram revisados ou validados sem confirmação do usuário. Registrar fontes, dúvidas e revisões de cada lote.

## Dados e fontes

- Não editar diretamente os retratos oficiais em `fontes/oficial/`. Preservar o hash da fonte e a correspondência com o slug do JSON; números de linha do CSV podem mudar.
- Seguir `docs/formato-traducao.md` e `docs/mapeamento.md`; não confundir homônimos, sentidos, classes gramaticais ou registros duplicados. Investigar divergências em vez de descartá-las.
- Usar as listas de 500 palavras como apoio sujeito a conferência; trabalhar em lotes pequenos e encaminhá-los ao usuário para revisão.
- O usuário considera que CSV, JSON e planilha seguem a licença de Globasa informada na página oficial. Registrar a atribuição e a origem dos dados; não tratar essa interpretação como confirmação independente do projeto oficial.
- Manter claro o que é dado original, tradução proposta, tradução validada e dado gerado. Não presumir que o formato de trabalho já é aceito pela planilha oficial.
