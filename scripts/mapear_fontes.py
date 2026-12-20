#!/usr/bin/env python3
"""Relaciona o retrato CSV ao JSON, preservando ambiguidades e linhas duplicadas."""
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / 'fontes/oficial/word-list.csv'
JSON = ROOT / 'fontes/oficial/standard.json'
OUTPUT = ROOT / 'dados/mapeamento-fontes.json'


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    with CSV.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    with JSON.open(encoding='utf-8') as f:
        entries = json.load(f)
    by_term = defaultdict(list)
    for slug, entry in entries.items():
        by_term[entry['term']].append(slug)
    matches = {slug: [] for slug in entries}
    unresolved = []
    empty = []
    for number, row in enumerate(rows, start=2):
        term = row['Word'].strip()
        if not term:
            empty.append(number)
            continue
        candidates = by_term.get(term, [])
        if len(candidates) > 1:
            modifier = row['slug_mod'].strip()
            # Somente resolve quando o sufixo ou sua ausência identifica um único slug.
            candidates = [s for s in candidates if (s.endswith('_' + modifier) if modifier else s == term.lower().replace(' ', '_'))]
        if len(candidates) != 1:
            unresolved.append({'linha_csv': number, 'word': row['Word'], 'slug_mod': row['slug_mod'], 'candidatos': by_term.get(term, [])})
            continue
        matches[candidates[0]].append(number)
    missing = [slug for slug, nums in matches.items() if not nums]
    result = {
        'versao_formato': 1,
        'fontes_sha256': {'word-list.csv': sha256(CSV), 'standard.json': sha256(JSON)},
        'linhas_csv_sem_word': empty,
        'linhas_csv_nao_resolvidas': unresolved,
        'slugs_sem_linha_csv': missing,
        'verbetes': {slug: {'term': entries[slug]['term'], 'linhas_csv': nums} for slug, nums in matches.items()},
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{len(rows)} linhas CSV; {len(entries)} slugs; {len(empty)} linhas sem Word; {len(unresolved)} linhas não resolvidas; {len(missing)} slugs sem linha')
    print('Slugs com múltiplas linhas:', {slug: nums for slug, nums in matches.items() if len(nums) > 1})
    if unresolved or missing:
        raise SystemExit('Há correspondências pendentes: inspecione o mapeamento antes de utilizar.')


if __name__ == '__main__':
    main()
