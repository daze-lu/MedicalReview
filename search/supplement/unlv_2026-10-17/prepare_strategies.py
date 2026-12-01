"""Translate the existing v3 vocabulary without executing or overwriting old searches."""
from pathlib import Path
import hashlib
import json
import runpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
base = runpy.run_path(str(ROOT / 'search/formal/build_strategies.py'))
facets = base['FACETS']

def terms(items, cochrane=False):
    out = []
    for kind, term in items:
        # Hyphen/space alternatives in the original vocabulary remain explicit.
        if cochrane and kind == 'phrase' and '*' in term:
            value = '(' + ' NEXT '.join(term.replace('-', ' ').split()) + ')'
        else:
            value = f'"{term}"' if kind == 'phrase' else term
        if value not in out:
            out.append(value)
    return '(' + ' OR '.join(out) + ')'

A, B, C = [terms(facets[k]) for k in ('A_multiagent','B_llm','C_medexam')]
AC, CC = terms(base['A_CORE']), terms(base['C_CORE'])
CA, CB, COCHRANE_C = [terms(facets[k], cochrane=True) for k in ('A_multiagent','B_llm','C_medexam')]
CAC, CCC = terms(base['A_CORE'], cochrane=True), terms(base['C_CORE'], cochrane=True)
specs = {
    'scopus': {
        'field': 'TITLE-ABS-KEY: title, abstract, keywords',
        'main': f'TITLE-ABS-KEY{A} AND TITLE-ABS-KEY{B} AND TITLE-ABS-KEY{C} AND PUBYEAR > 2021',
        'supplement': f'TITLE-ABS-KEY{AC} AND TITLE-ABS-KEY{CC} AND PUBYEAR > 2021',
        'date_note': 'PUBYEAR > 2021; retain currently indexed future-labelled publication years; first public release checked during screening.',
    },
    'wos': {
        'field': 'TS: title, abstract, author keywords and Keywords Plus; broader than title/abstract alone',
        'main': f'TS={A} AND TS={B} AND TS={C} AND PY=(2022-2027)',
        'supplement': f'TS={AC} AND TS={CC} AND PY=(2022-2027)',
        'date_note': 'PY includes early access and final year. 2027 retains next-year-labelled articles already indexed at search time.',
    },
    'embase': {
        'field': ':ti,ab,kw plus verified Emtree large language model/exp in B; switch automatic mapping off. All source collections left unrestricted.',
        'main': f"{A}:ti,ab,kw AND ({B}:ti,ab,kw OR 'large language model'/exp) AND {C}:ti,ab,kw AND [2022-2027]/py",
        'supplement': f'{AC}:ti,ab,kw AND {CC}:ti,ab,kw AND [2022-2027]/py',
        'date_note': 'Year syntax pending live validation; 2022-2027 retains currently indexed future-labelled records. Emtree term verified live: /emtree?id=54416&term=large+language+model on 2026-10-17.',
    },
    'cochrane': {
        'field': ':ti,ab,kw; Cochrane Library collections reported separately',
        'main': f'({CA}:ti,ab,kw AND {CB}:ti,ab,kw AND {COCHRANE_C}:ti,ab,kw)',
        'supplement': f'({CAC}:ti,ab,kw AND {CCC}:ti,ab,kw)',
        'date_note': 'Run without a date limit and export all collections/record types; locally retain original publication year >=2022 or unknown. Cochrane Library publication date is not original publication year. No English/OA/human filter.',
    },
}
for name, spec in specs.items():
    spec.update(status='candidate_not_executed', vocabulary='v3 / A-006', language_filter='none', document_type_filter='none')
    text = (f'# {name} — UNLV supplement 2026-10-17\n# Status: candidate, NOT executed\n'
            f'# Fields: {spec["field"]}\n# Dates: {spec["date_note"]}\n'
            '# No language, document type, human, free-full-text or open-access filter.\n'
            f'QUERY_MAIN:\n{spec["main"]}\nQUERY_SUPPL:\n{spec["supplement"]}\n')
    path = HERE / 'strategies' / f'{name}_candidate_v3.txt'
    path.write_text(text)
    spec['strategy_path'] = str(path.relative_to(ROOT))
    spec['sha256'] = hashlib.sha256(text.encode()).hexdigest()
(HERE / 'strategies/candidates.json').write_text(json.dumps(specs, ensure_ascii=False, indent=2)+'\n')
print('Prepared 4 candidate translations; no search executed.')
