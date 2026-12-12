#!/usr/bin/env python3
"""CS8-final (AR-16) - actualise JOURNAL_FR.csv et JOURNAL_EN.csv.

FR : etat_EN « à faire » -> commit anglais qui a intégré la modification, seulement si chaque identifiant a au moins une ligne
     dans JOURNAL_EN ; registre notationnel commun -> « sans objet ». EN : etat_integration -> commit d'intégration.
     Puis une ligne par correction CS8-final (sorties/cs8f_corrections.csv). Tous les autres champs des lignes
     existantes sont inchangés (vérifié).
Usage (racine) : python3 -I cs8f_journaux.py COMMIT_SOURCES
"""
import csv
import re
import sys
from collections import Counter

C = sys.argv[1][:7]
JF, JE = 'audits/CS/JOURNAL_FR.csv', 'audits/CS/JOURNAL_EN.csv'
lire = lambda p: list(csv.DictReader(open(p, encoding='utf-8', newline='')))  # noqa: E731
F, E = [r for r in lire(JF) if not r['id_mod'].startswith('CS8F')], [r for r in lire(JE) if r['sous_jalon'] != 'CS8-final']
F0, E0 = [dict(r) for r in F], [dict(r) for r in E]
COMMIT = {'CS7a': '2f094d0', 'CS7b': '1d781d2', 'CS7c': '84dd55a'}
jalons = {}
for r in E:
    for t in re.split(r'[;,+\s]+', r['origine']):
        jalons.setdefault(t, set()).add(r['sous_jalon'])
    if r['etat_integration'].startswith('intégré ('):
        r['etat_integration'] = 'intégré (%s, commit %s)' % (r['sous_jalon'], COMMIT[r['sous_jalon']])
for r in F:
    if r['etat_EN'] != 'à faire':
        continue
    if r['fichier_FR'] == 'notations/registry.yaml':
        r['etat_EN'] = 'sans objet (registre commun aux deux langues)'
        continue
    js = [jalons.get(i, set()) for i in re.split(r'\s*\+\s*', r['id_mod'])]
    if not all(js):
        sys.exit('sans ligne anglaise : ' + r['id_mod'])
    r['etat_EN'] = 'traité (%s)' % ' ; '.join('%s, commit %s' % (j, COMMIT[j]) for j in sorted(set().union(*js)))
for a, b, k in ((F0, F, 'etat_EN'), (E0, E, 'etat_integration')):
    assert all({x: v for x, v in p.items() if x != k} == {x: v for x, v in q.items() if x != k} for p, q in zip(a, b))
nf, ne = len(F), len(E)
DEC = {'AR-01': 'A-CS-58', 'AR-04': 'A-CS-59', **{'AR-%02d' % i: 'A-CS-60' for i in (2, 3, 5, 6, 7, 8, 9)},
       **{'AR-%02d' % i: 'A-CS-61' for i in range(10, 15)}}
cor = lire('audits/CS/CS8/CS8-final/sorties/cs8f_corrections.csv')
for c in cor:
    commun = c['arbitrage'] in ('AR-02', 'AR-04', 'AR-07', 'AR-08', 'AR-09')
    if c['langue'] == 'FR':
        r = dict.fromkeys(F[0], '')
        r.update(id_mod=c['id'], fichier_FR=c['fichier'], lignes_avant=c['ligne_reference'], nature='CS8-final (%s, %s)' % (c['arbitrage'], DEC[c['arbitrage']]),
                 texte_avant=c['ancien'], texte_apres=c['nouveau'], objet_math='inchangé',
                 traduction_requise='correction parallèle en anglais' if commun else 'aucune (propre au français)', commit_FR=C,
                 etat_EN='traité (CS8-final, commit %s)' % C if commun else 'sans objet')
        F.append(r)
    else:
        r = dict.fromkeys(E[0], '')
        r.update(id_EN=c['id'], sous_jalon='CS8-final', origine='%s ; %s' % (c['arbitrage'], DEC[c['arbitrage']]),
                 reference_FR='%s:%s' % (C, c['fichier'].replace('_EN_/', '')), fichier_EN=c['fichier'], texte_avant=c['ancien'], texte_apres=c['nouveau'],
                 nature='CS8-final (terminologique, linguistique ou éditoriale)', mode='script cs8f_corrections.py (depuis iws-volI-en-cs7c)',
                 controle='occurrence unique ; formules, renvois, statuts et nombres inchangés (cs8f_differentiel.py)',
                 etat_integration='intégré (CS8-final, commit %s)' % C, revision_EN_reference='iws-volI-en-cs7c', lignes_EN_reference=c['ligne_reference'])
        E.append(r)
for p, L in ((JF, F), (JE, E)):
    with open(p, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(L[0]), quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(L)
print('JOURNAL_FR : %d lignes existantes (seul etat_EN change), %d ajoutées ; %s' % (nf, len(F) - nf, dict(Counter(r['etat_EN'] for r in F))))
print('JOURNAL_EN : %d lignes existantes (seul etat_integration change), %d ajoutées ; %s' % (ne, len(E) - ne, dict(Counter(r['etat_integration'] for r in E))))
