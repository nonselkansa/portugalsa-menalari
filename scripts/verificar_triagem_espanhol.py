"""Reproduz os candidatos da triagem histórica sem acessar serviços externos."""
import csv
import hashlib
import html
import json
import re
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
fonte_bytes = (RAIZ / 'fontes/oficial/standard.json').read_bytes()
fonte = json.loads(fonte_bytes)
insumos = json.loads((RAIZ / 'dados/insumos-triagem-espanhol.json').read_text(encoding='utf-8'))
if hashlib.sha256(fonte_bytes).hexdigest() != insumos['fonte_standard_sha256']:
    raise SystemExit('A fonte não corresponde à usada na triagem.')

stop = set('para como pelo pela pela um uma uma dos das que seu sua mais menos entre sobre alguem algo pessoa pessoas coisa coisas marca marcador modo algo qual uma qualquer pode usado uso ser esta este isto esse essa de da do em na no se a o e ou com por ao as os'.split())


def limpar(texto):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]*>', '', texto))).strip()


def palavras(texto):
    texto = ''.join(c for c in unicodedata.normalize('NFKD', texto.lower()) if not unicodedata.combining(c))
    return {p[:5] for p in re.findall('[a-z]+', texto) if len(p) > 2 and p not in stop}


candidatos = []
for slug, verbete in fonte.items():
    termos = insumos['propostas_na_triagem'][slug]
    tokens = set().union(*(palavras(t) for t in termos))
    for classe, traducoes in (verbete['trans_v2'].get('spa') or {}).items():
        for traducao in traducoes:
            original = limpar(traducao)
            if not original:
                continue
            portugues = insumos['traducoes_automaticas_espanhol'][original]
            termos_espanhol = palavras(portugues)
            if termos_espanhol and not (termos_espanhol & tokens):
                candidatos.append((slug, classe, original, portugues))

with (RAIZ / 'dados/comparacao-espanhol.csv').open(encoding='utf-8', newline='') as arquivo:
    registros = list(csv.DictReader(arquivo))
existentes = [(r['slug'], r['classe_espanhol'], r['sentido_espanhol'], r['traducao_automatica_espanhol_para_portugues']) for r in registros]
if candidatos != existentes:
    raise SystemExit('Os candidatos não correspondem aos insumos históricos.')
print(f'Triagem reproduzida: {len(candidatos)} candidatos em {len({c[0] for c in candidatos})} verbetes.')
