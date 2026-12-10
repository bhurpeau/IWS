#!/usr/bin/env python3
"""CS7b — rattachement des 259 entrées de JOURNAL_FR.csv aux hunks FR v1.0 → 461e28e (cs7b_analyse.py).

Pour chaque entrée (éclatée selon « + » de id_mod) : les lignes_apres, relatives à commit_FR, sont transportées
dans le français 461e28e par alignement difflib des lignes ; on retient aussi les lignes de 461e28e égales
(après normalisation typographique) à une ligne significative de texte_apres. Les hunks dont la plage
461e28e rencontre ces lignes sont rattachés à l'entrée. Le statut proposé est ensuite revu à la main
(colonne statut de la table finale, cs7b_table.py).
Usage : python3 -I audits/CS/CS7/CS7b/scripts/cs7b_journal.py   (racine du dépôt)
"""
import csv
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cs7b_analyse as A  # noqa: E402

CACHE = {}


def src(rev, f):
    if (rev, f) not in CACHE:
        CACHE[(rev, f)] = A.show(rev, f)
    return CACHE[(rev, f)]


def transport(rev, f, a, b):
    """Plage [a, b] (1-indexée, inclusive) de rev:f → plage 0-indexée [x, y) de 461e28e:f."""
    s, t = src(rev, f), src(A.CS6, f)
    m = {}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, s, t, autojunk=False).get_opcodes():
        for i in range(i1, i2):
            m[i] = (j1 + (i - i1)) if tag == 'equal' else (j1, j2)
    xs = []
    for i in range(a - 1, b):
        v = m.get(i)
        if v is None:
            continue
        xs += [v, v + 1] if isinstance(v, int) else [v[0], v[1]]
    return (min(xs), max(xs)) if xs else None


def main():
    hunks = {}
    for f in A.FICHIERS:
        hunks[f] = A.hunks(f)[0]
    rows = list(csv.DictReader(open('audits/CS/JOURNAL_FR.csv', encoding='utf-8')))
    out = []
    for r in rows:
        f = r['fichier_FR'].replace('Volume_I/', '', 1)
        rev = r['commit_FR'] or A.CS6
        res = {'id_mod': r['id_mod'], 'fichier': f, 'lignes_CS6': '', 'hunks_traduction': '',
               'hunks_typographie': '', 'texte_retrouve': ''}
        if f in hunks:
            zones = []
            for seg in r['lignes_apres'].split(';'):
                seg = seg.strip()
                if not re.fullmatch(r'\d+(-\d+)?', seg):
                    continue
                a, b = (int(x) for x in seg.split('-')) if '-' in seg else (int(seg),) * 2
                sp = transport(rev, 'Volume_I/' + f, a, max(a, b))
                if sp:
                    zones.append(sp)
            if zones:
                res['lignes_CS6'] = '; '.join('%d-%d' % (x + 1, y) for x, y in zones)
            cs6 = src(A.CS6, 'Volume_I/' + f)
            norm = {}
            for k, l in enumerate(cs6):
                norm.setdefault(A.typo(l).replace('Appendice', 'Annexe'), []).append(k)
            lig = [A.typo(l).replace('Appendice', 'Annexe') for l in r['texte_apres'].split('\n')]
            sig = [l for l in lig if len(l) >= 20]
            trouves = [k for l in sig for k in norm.get(l, [])]
            res['texte_retrouve'] = '%d/%d' % (sum(1 for l in sig if l in norm), len(sig))
            for k in trouves:
                zones.append((k, k + 1))
            tr, ty = [], []
            for h in hunks[f]:
                lo, hi = h['j1'], max(h['j2'], h['j1'] + 1)
                if any(lo < z2 and z1 < hi for z1, z2 in zones):
                    (tr if h['classe'] == 'traduction' else ty).append(h['id'])
            res['hunks_traduction'] = ' '.join(tr)
            res['hunks_typographie'] = ' '.join(ty)
        out.append(res)
    with open(os.path.join(A.ICI, 'sorties', 'cs7b_journal_hunks.csv'), 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]), quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(out)
    tous = {h['id'] for f in hunks for h in hunks[f] if h['classe'] == 'traduction'}
    vus = {x for o in out for x in o['hunks_traduction'].split()}
    print('entrées', len(out), '; sans hunk de traduction', sum(not o['hunks_traduction'] for o in out),
          '; hunks de traduction non rattachés', len(tous - vus))
    print(sorted(tous - vus))


if __name__ == '__main__':
    main()
