#!/usr/bin/env python3
"""CS7b — changements du français iws-notations-v1.0 → 461e28e (sources de iws-volI-fr-cs6) et leur localisation
dans l'anglais de départ (tag iws-volI-en-cs7a).

Pour chaque fichier : alignement des lignes FR v1.0 / FR CS6 (difflib, lignes brutes) → hunks ; localisation
anglaise par l'alignement des squelettes FR v1.0 / EN CS7a (comparaison_historique.squelette), entre les deux
lignes ancres alignées qui encadrent le hunk. Un hunk est « net » si la plage anglaise a autant de lignes que la
plage FR v1.0.
Usage : python3 -I audits/CS/CS7/CS7b/scripts/cs7b_analyse.py      (racine du dépôt ; écrit travail/ et sorties/)
"""
import csv
import difflib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'CS7_0', 'scripts'))
from comparaison_historique import FICHIERS, squelette  # noqa: E402

V1, CS6, EN = 'iws-notations-v1.0', '461e28e', 'iws-volI-en-cs7a'
ICI = os.path.join('audits', 'CS', 'CS7', 'CS7b')


def show(rev, p):
    return subprocess.run(['git', 'show', '%s:%s' % (rev, p)], capture_output=True, text=True,
                          check=True).stdout.split('\n')


def alignement(a, b):
    m = {}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, squelette(a), squelette(b),
                                                       autojunk=False).get_opcodes():
        if tag == 'equal':
            for i in range(i1, i2):
                m[i] = j1 + (i - i1)
    return m


def typo(s):
    """Texte normalisé pour la typographie : espaces insécables, ~, \\, et blancs confondus."""
    return re.sub(r'\s+', ' ', re.sub(r'~|\\,|\\ |\u00a0|\u202f|\\nobreakspace\{\}', ' ', s)).strip()


def code(f):
    return {'main.tex': 'main', 'IWS_PART_I.tex': 'PI', 'IWS_PART_II.tex': 'PII', 'IWS_PART_III.tex': 'PIII',
            'TABLE_ENONCES.tex': 'T'}.get(f) or f.split('_')[-1][0]


def hunks(f):
    """Liste de dicts : id, fichier, i1, i2 (v1.0, 0-indexé), j1, j2 (cs6), e1, e2 (EN), net."""
    a, b, en = show(V1, 'Volume_I/' + f), show(CS6, 'Volume_I/' + f), show(EN, 'Volume_I/_EN_/' + f)
    m = alignement(a, en)
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal':
            continue
        p = i1 - 1
        while p >= 0 and p not in m:
            p -= 1
        q = i2
        while q < len(a) and q not in m:
            q += 1
        e1 = m[p] + 1 if p >= 0 else 0
        e2 = m[q] if q < len(a) else len(en)
        out.append({'id': 'CS7b-%s-%d' % (code(f), i1 + 1), 'fichier': f, 'i1': i1, 'i2': i2, 'j1': j1, 'j2': j2,
                    'e1': e1, 'e2': e2, 'net': (e2 - e1) == (i2 - i1) and p == i1 - 1 and q == i2,
                    'classe': 'typographie' if typo('\n'.join(a[i1:i2])) == typo('\n'.join(b[j1:j2]))
                    else 'traduction'})
    return out, a, b, en


def main():
    tous = []
    for f in FICHIERS:
        hs, a, b, en = hunks(f)
        tous += hs
        with open(os.path.join(ICI, 'travail', f.replace('Annexes/', '') + '.txt'), 'w', encoding='utf-8') as fh:
            for h in hs:
                if h['classe'] == 'typographie':
                    continue
                fh.write('@@ %s | FR v1.0 %d-%d | FR CS6 %d-%d | EN %d-%d%s\n' % (
                    h['id'], h['i1'] + 1, h['i2'], h['j1'] + 1, h['j2'], h['e1'] + 1, h['e2'],
                    '' if h['net'] else ' | NON NET'))
                fh.write('--- FR v1.0\n' + ''.join(x + '\n' for x in a[h['i1']:h['i2']]))
                fh.write('+++ FR CS6\n' + ''.join(x + '\n' for x in b[h['j1']:h['j2']]))
                fh.write('=== EN CS7a\n' + ''.join(x + '\n' for x in en[h['e1']:h['e2']]) + '\n')
    with open(os.path.join(ICI, 'sorties', 'cs7b_hunks.csv'), 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh, quoting=csv.QUOTE_ALL)
        w.writerow(['id', 'fichier', 'FR_v1.0', 'FR_CS6', 'EN_CS7a', 'net', 'classe'])
        for h in tous:
            w.writerow([h['id'], h['fichier'], '%d-%d' % (h['i1'] + 1, h['i2']), '%d-%d' % (h['j1'] + 1, h['j2']),
                        '%d-%d' % (h['e1'] + 1, h['e2']), h['net'], h['classe']])
    print('hunks : %d (typographie %d, traduction %d) ; non nets : %s' % (
        len(tous), sum(h['classe'] == 'typographie' for h in tous), sum(h['classe'] == 'traduction' for h in tous),
        [h['id'] for h in tous if not h['net']]))
    for f in FICHIERS:
        hs = [h for h in tous if h['fichier'] == f]
        print('  %-26s %3d hunks, lignes FR CS6 à traduire : %d' % (f, len(hs), sum(h['j2'] - h['j1'] for h in hs)))


if __name__ == '__main__':
    main()
