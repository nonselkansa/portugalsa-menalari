#!/usr/bin/env python3
"""Gera os dados locais do site a partir das traduções verificadas."""
import json
from pathlib import Path
import subprocess
import sys

raiz = Path(__file__).resolve().parent.parent
saida = raiz / 'site/dados.js'
# Uma falha na validação não pode deixar uma versão anterior em uso.
saida.unlink(missing_ok=True)
subprocess.run([sys.executable, str(raiz / 'scripts/verificar_traducoes.py')], cwd=raiz, check=True)
with (raiz / 'dados/traducoes.json').open(encoding='utf-8') as arquivo:
    dados = json.load(arquivo)
verbetes = [
    {'slug': slug, 'term': entrada['term'], 'grupos': entrada['grupos'], 'status': entrada['status']}
    for slug, entrada in dados['verbetes'].items()
]
conteudo = json.dumps(verbetes, ensure_ascii=True, separators=(',', ':')).replace('<', '\\u003c')
saida.write_text('window.VERBETES = ' + conteudo + ';\n', encoding='utf-8')
print(f'Site: {len(verbetes)} verbetes em site/dados.js')
