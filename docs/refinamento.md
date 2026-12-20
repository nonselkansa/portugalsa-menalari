# Refinamento posterior das traduções

O usuário declarou concluída a primeira versão do projeto e definiu a melhoria da qualidade linguística como trabalho contínuo. O usuário e o assistente podem examinar os verbetes suspeitos juntos. Nenhuma proposta deve ser marcada como validada sem confirmação do usuário.

O ponto de partida é [comparacao-espanhol.csv](../dados/comparacao-espanhol.csv): a triagem inicial registrou 3.346 candidatos em 2.298 verbetes. O CSV mantém indícios da comparação inicial, não uma lista de erros confirmados: pode conter sinônimos legítimos, resultados incorretos da tradução automática e casos já alterados. Há 54 verbetes com correções pontuais sinalizadas; isso não significa que todos os candidatos desses verbetes foram resolvidos.

Para cada caso, consultar o slug e a proposta em [traducoes.json](../dados/traducoes.json), confrontar as fontes inglesa e espanhola originais quando disponíveis, decidir com o usuário se há erro e registrar a decisão. A fonte espanhola não está disponível para 589 verbetes. A triagem textual não cobre todas as possíveis divergências, portanto ausência no CSV não garante que uma tradução esteja correta.

O CSV tem uma coluna `decisao` para registrar o resultado de cada candidato; os campos vazios indicam que ainda não houve decisão. A situação de correção pontual já registrada não substitui essa decisão individual.

Para conferir os candidatos da triagem histórica, execute `python3 scripts/verificar_triagem_espanhol.py`. O script usa a fonte oficial versionada e [insumos-triagem-espanhol.json](../dados/insumos-triagem-espanhol.json), com traduções automáticas intermediárias e propostas usadas na comparação. As propostas foram reconstruídas a partir dos arquivos temporários da sessão e do estado corrente; o teste reproduziu os 3.346 candidatos na mesma ordem. Isso confirma o resultado da triagem, não a qualidade das traduções nem uma reconstrução independente do estado histórico completo. A execução é local e não consulta o Google Tradutor.

A fase termina quando os candidatos registrados tiverem decisão documentada, as correções combinadas tiverem sido aplicadas e verificadas e as demais questões que o usuário quiser examinar tiverem sido tratadas. A revisão linguística e a validação continuam sendo decisões do usuário.
