# Instruções do projeto

## Objetivo e princípios

- Produzir um dicionário completo Globasa–português brasileiro, de alta qualidade, útil tanto para consulta quanto para uma possível contribuição ao Menalari oficial.
- Priorizar simplicidade, eficiência e eficácia. Use a solução mais simples que satisfaça o problema; não escreva 1.000 linhas quando 100 resolvem bem.
- Evitar abstrações, dependências, arquivos e testes desnecessários. Fazer verificações proporcionais à mudança e investigar falhas.
- Definir um fim claro para cada sprint e para o projeto: concluir o escopo combinado sem prolongar o trabalho com ajustes, verificações ou funcionalidades que não sejam necessários.
- Preservar alterações do usuário. Não publicar, enviar mensagens ou alterar serviços externos sem instrução explícita.
- Responder ao usuário em português brasileiro; explicar resultados, limitações e decisões relevantes com clareza.

## Revisão das dúvidas com Luna

- `#duvida`: ler o estado e o registro de decisões, conferir a base atual e apresentar uma entrada com dúvida ainda aberta. Explicar em linguagem simples o problema concreto, as referências pertinentes e, quando possível, uma solução sugerida; distinguir erros de falsos alertas. Aguardar a decisão do usuário. Se já houver uma entrada apresentada e ainda não resolvida, retomá-la.
- `#resolvido`: usar a solução dada pelo usuário para resolver a dúvida da entrada atual. Se a solução ou o alcance forem ambíguos, perguntar antes de alterar. Aplicar a decisão pertinente em `dados/traducoes.json`, conferir a alteração e registrar o slug, a dúvida, a decisão, as fontes consultadas e a data em `docs/revisao-duvidas.md`. Registrar também quando a decisão for manter o texto. Marcar como resolvida apenas a dúvida efetivamente decidida; não presumir que todo o verbete foi validado. Informar o resultado e aguardar o próximo comando.
- Após a entrada atual, percorrer as linhas com `Execução = Consultar` em `dados/execucao-auditoria.csv` desde o começo, na ordem do arquivo. Em seguida, percorrer `dados/segunda-auditoria.csv` com `Recomendação = Consultar`, `dados/execucao-segunda-auditoria.csv` com `Execução = Consultar` e as dúvidas do JSON, na ordem de cada fonte. Identificar a origem e evitar reapresentar a mesma dúvida já resolvida, inclusive quando aparecer em mais de uma fonte. Um verbete pode ter mais de uma dúvida. Conferir os registros anteriores e eventuais decisões existentes antes de apresentá-lo. Se uma fonte ou o estado estiver inconsistente, explicar e pedir esclarecimento em vez de presumir que a fila terminou.
- Manter em `docs/revisao-duvidas.md` a entrada atual, as decisões e o próximo ponto de retomada, identificados por slug e origem, não por número de linha. Criar o arquivo quando necessário. Não considerar resolvida uma entrada apenas por ter sido explicada. O ritmo de cerca de cinco palavras por sessão é uma referência flexível, sem limite obrigatório.
- Não editar a base simultaneamente com o revisor desktop ou outro gravador. Preservar alterações existentes e os registros históricos das auditorias; não alterar retratos oficiais.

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
