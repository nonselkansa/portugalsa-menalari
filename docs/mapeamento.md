# Relação entre o CSV e o JSON

Análise dos retratos identificados em [fontes.md](fontes.md). Para reproduzir: `python3 scripts/mapear_fontes.py`. O script usa apenas a biblioteca padrão de Python e grava `dados/mapeamento-fontes.json`, que contém os hashes das fontes, os slugs e as linhas de CSV (numeradas a partir de 1, incluindo cabeçalho). O arquivo gerado fica local e pode ser recriado.

- O CSV possui 10.149 linhas de dados. As últimas 20 não têm `Word`: contêm `FALSE` em `FaselariEktor` e os outros campos vazios. Restam 10.129 linhas com palavra.
- Após remover espaços no início e no fim de `Word`, as 10.129 linhas têm correspondência em `term` no JSON; os 10.128 slugs têm ao menos uma linha correspondente. Há 41 linhas cuja grafia contém espaços adicionais nas extremidades.
- Há duas linhas para `kokoyow`, nas posições 1944 e 10036, e somente um slug no JSON. As linhas não são idênticas: a segunda tem menos campos preenchidos e `FaselariEktor` diferente. Não mesclá-las nem descartá-las sem conferir o processo oficial.
- Dois termos têm mais de um slug: `devtest` → `devtest_1` e `devtest_2`; `sari` → `sari` e `sari_labas`. O campo `slug_mod` permite distingui-los neste retrato. O script verifica a correspondência pelo termo e, em caso de ambiguidade, pelo modificador; informa e interrompe se houver casos sem resolução. Isso é uma regra de reconciliação deste retrato, não uma afirmação de que reproduz todas as regras do gerador oficial.
- Em 1.398 verbetes, o slug difere de `term`: por exemplo, diferenças de maiúsculas ou espaços convertidos em sublinhados. Nunca inventar o slug por normalização da palavra.

Os 20 registros sem palavra explicam a maior parte da diferença de 21 entre as contagens; a linha adicional é a segunda ocorrência de `kokoyow`. A coincidência das contagens não garante que o CSV e o JSON sejam exportações exatamente simultâneas ou que todos os campos sejam idênticos. Conservar os hashes, os casos excepcionais e os dados originais; conferir novamente após atualização.
