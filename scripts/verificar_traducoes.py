#!/usr/bin/env python3
"""Verifica a estrutura e o vínculo das propostas com o retrato oficial."""
import hashlib
import json
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'fontes/oficial/standard.json'
TRANSLATIONS = ROOT / 'dados/traducoes.json'


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'chave JSON repetida: {key!r}')
        result[key] = value
    return result


def main():
    try:
        source_bytes = SOURCE.read_bytes()
        source = json.loads(source_bytes, object_pairs_hook=unique_object)
        data = json.loads(TRANSLATIONS.read_text(encoding='utf-8'), object_pairs_hook=unique_object)
    except (OSError, ValueError) as exc:
        raise SystemExit(f'Erro ao ler os arquivos: {exc}')

    errors = []

    def check(condition, message):
        if not condition:
            errors.append(message)

    def nonempty(value):
        return isinstance(value, str) and bool(value.strip())

    def text_list(value, label, required=False):
        check(isinstance(value, list) and (not required or bool(value))
              and all(nonempty(item) for item in value),
              f'{label}: esperada lista {"não vazia de" if required else "de"} textos não vazios')

    if not isinstance(data, dict) or not isinstance(source, dict):
        raise SystemExit('Erro: a raiz dos arquivos deve ser um objeto JSON.')
    check(type(data.get('versao_formato')) is int and data['versao_formato'] == 1, 'versao_formato inválida')
    check(data.get('idioma') == 'por', 'idioma inválido')
    check(data.get('variante_padrao') == 'pt-BR', 'variante_padrao inválida')
    check(data.get('fonte_standard_sha256') == hashlib.sha256(source_bytes).hexdigest(), 'hash da fonte não corresponde')
    entries = data.get('verbetes')
    if not isinstance(entries, dict):
        raise SystemExit('Erro: verbetes deve ser um objeto JSON.')
    counts = Counter()
    for slug, entry in entries.items():
        if not isinstance(entry, dict):
            errors.append(f'{slug}: verbete deve ser um objeto')
            continue
        original = source.get(slug)
        check(isinstance(original, dict), f'{slug}: slug ausente na fonte')
        if isinstance(original, dict):
            check(entry.get('term') == original.get('term') and nonempty(entry.get('term')), f'{slug}: term diferente da fonte ou vazio')
        groups = entry.get('grupos')
        if not isinstance(groups, list) or not groups:
            errors.append(f'{slug}: grupos deve ser uma lista não vazia')
        else:
            for i, group in enumerate(groups, 1):
                if not isinstance(group, dict):
                    errors.append(f'{slug}: grupo {i} deve ser um objeto')
                    continue
                check(nonempty(group.get('classe')), f'{slug}: classe ausente no grupo {i}')
                text_list(group.get('traducoes'), f'{slug}: traducoes do grupo {i}', required=True)
        status = entry.get('status')
        check(status in ('em_traducao', 'para_revisao', 'validado'), f'{slug}: status inválido')
        if isinstance(status, str):
            counts[status] += 1
        text_list(entry.get('fontes'), f'{slug}: fontes', required=True)
        text_list(entry.get('duvidas'), f'{slug}: duvidas')
        review = entry.get('revisao')
        check('revisao' in entry, f'{slug}: revisao ausente')
        if status == 'validado':
            check(entry.get('duvidas') == [], f'{slug}: verbete validado tem dúvidas pendentes')
            if not isinstance(review, dict):
                errors.append(f'{slug}: verbete validado exige revisão')
            else:
                check(nonempty(review.get('responsavel')), f'{slug}: responsável pela revisão ausente')
                value = review.get('data')
                try:
                    valid_date = isinstance(value, str) and date.fromisoformat(value).isoformat() == value
                except ValueError:
                    valid_date = False
                check(valid_date, f'{slug}: data da revisão inválida')
        else:
            check(review is None, f'{slug}: revisão não confirmada deve ser null')

    missing = set(source) - set(entries)
    print(f'{len(entries)} verbetes registrados; {len(missing)} não iniciados; estados: {dict(counts)}')
    if errors:
        for error in errors:
            print(f'ERRO: {error}')
        raise SystemExit(f'{len(errors)} erro(s) encontrado(s).')
    print('Verificação técnica concluída sem erros; qualidade linguística não avaliada.')


if __name__ == '__main__':
    main()
