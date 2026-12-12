#!/usr/bin/env python3
"""CS8-final - différentiel exact des sources par rapport aux références, et rattachement aux arbitrages.

Pour chaque fichier de Volume_I : texte de référence (FR 461e28e, EN 84dd55a) + corrections déclarées dans
cs8f_corrections.py = texte actuel, octet pour octet ; aucun autre fichier modifié, ajouté ou supprimé, hors les trois
figures françaises accentuées. Contrôles sur le texte corrigé : renvois, labels, citations, balises de statut, nombres et
formules inchangés. Écrit sorties/cs8f_corrections.csv.
Usage (racine du dépôt) : python3 -I cs8f_differentiel.py [COMMIT]   (par défaut : arbre de travail)
"""
import csv
import os
import re
import subprocess
import sys
from collections import Counter

ICI = os.path.dirname(os.path.abspath(__file__))
esp = {'__name__': 'corrections'}
exec(compile(open(os.path.join(ICI, 'cs8f_corrections.py'), encoding='utf-8').read(), 'cs8f_corrections.py', 'exec'), esp)
P = esp['P']
FR, EN = '461e28ebba4650189c84779e7cfc005a7ea3b94f', subprocess.check_output(['git', 'rev-parse', '84dd55a']).decode().strip()
CIBLE = sys.argv[1] if len(sys.argv) > 1 else None
git = lambda *a: subprocess.check_output(['git', *a])  # noqa: E731
ref = lambda f: EN if f.startswith('Volume_I/_EN_/') else FR  # noqa: E731


def arbre(c, en):
    r = {}
    for l in git('ls-tree', '-r', c, 'Volume_I').decode().splitlines():
        m, f = l.split('\t')
        if f.startswith('Volume_I/_EN_/') == en:
            r[f] = m.split()[2]
    return r


def actuel(f):
    return git('show', CIBLE + ':' + f) if CIBLE else open(f, 'rb').read()


avant = {**arbre(FR, False), **arbre(EN, True)}
if CIBLE:
    apres = {**arbre(CIBLE, False), **arbre(CIBLE, True)}
else:
    fs = git('ls-files', '-co', '--exclude-standard', 'Volume_I').decode().split('\n')[:-1]
    apres = dict(zip(fs, subprocess.run(['git', 'hash-object', '--stdin-paths'], input='\n'.join(fs).encode(), capture_output=True).stdout.decode().split()))
mod = {f for f in avant if f in apres and avant[f] != apres[f]}
ajout, suppr = set(apres) - set(avant), set(avant) - set(apres)
ok = not suppr and ajout == {'Volume_I/fig/scientifiques/fr/figure_%s.png' % n for n in
                             ('frontiere_reponse', 'raccord_frontiere', 'separabilite_budgets')} and mod == {p[0] for p in P}
print('fichiers modifiés : %d ; ajoutés : %s ; supprimés : %s' % (len(mod), sorted(ajout), sorted(suppr)))
lignes, n = [], Counter()
for f in sorted(mod):
    t0 = git('show', ref(f) + ':' + f).decode()
    t = t0
    for g, ar, a, b in P:
        if g == f:
            ok &= t.count(a) == 1
            n[ar, 'EN' if '_EN_' in f else 'FR'] += 1
            # ligne dans la référence : celle du texte avant correction
            lig = t0[:t0.index(a)].count('\n') + 1 if a in t0 else ''
            lignes.append({'id': 'CS8F-%03d' % (len(lignes) + 1), 'arbitrage': ar, 'langue': 'EN' if '_EN_' in f else 'FR', 'fichier': f,
                           'ligne_reference': lig, 'ancien': a, 'nouveau': b})
            t = t.replace(a, b)
    e = t.encode() == actuel(f)
    ok &= e
    print('%-44s référence + corrections = texte actuel : %s' % (f, e))
    if not f.endswith('main.tex'):
        for nom, m in (('labels', r'\\(?:label|resultstep)\{[^}]*\}'), ('renvois', r'\\(?:eq)?ref\{[^}]*\}'), ('citations', r'\\cite\{[^}]*\}'),
                       ('statuts', r'\[\}?[A-Z-]{3,}\{?\]'), ('nombres', r'\d+(?:[.,{}]*\d+)*'), ('formules', r'\\\(.*?\\\)|\\\[.*?\\\]|\$[^$]+\$')):
            c = lambda x: Counter(re.findall(m, re.sub(r'\\text\{[^}]*\}|\{fig/[^}]*\}', '', x), re.S))  # noqa: E731
            if c(t0) != c(t):
                ok = False
                print('   ÉCART', nom, (c(t0) - c(t)), (c(t) - c(t0)))
print('corrections par arbitrage :', dict(sorted(n.items())), '; total', len(lignes))
with open(os.path.join(ICI, '..', 'sorties', 'cs8f_corrections.csv'), 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(lignes[0]), quoting=csv.QUOTE_ALL, lineterminator='\n')
    w.writeheader()
    w.writerows(lignes)
print('BILAN :', 'conforme' if ok else 'NON CONFORME')
