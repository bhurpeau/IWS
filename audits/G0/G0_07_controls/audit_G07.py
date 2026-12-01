#!/usr/bin/env python3
"""G0.7 — audit transversal (lecture seule). PyYAML requis (environnement .venv-g0).

Contrôles :
  1. fiches L1–L6 : nombre de sites par lot et par catégorie, décisions couvertes ;
  2. catalogue des 65 collisions (notations/collisions.yaml) : chacune des collisions « à appliquer en G0.7 »
     doit avoir au moins une de ses décisions dans les sites d'un lot ; recensement des collisions
     documentaires (conservations, dérogations) et des difficultés documentées non résolues ;
  3. emploi des macros sémantiques G0.6 dans l'état courant ;
  4. intégrité des figures : empreintes SHA-256 égales à celles du manifeste G0.0 et fichiers inchangés depuis
     g0-baseline.
Usage (depuis la racine) : .venv-g0/bin/python -I audits/G0/G0_07_controls/audit_G07.py   (code 0 : conforme)
"""
import collections
import glob
import hashlib
import json
import re
import subprocess
import sys

import yaml

LOTS = ['L1', 'L2', 'L3', 'L4', 'L5', 'L6']


def main():
    err = []
    # 1. fiches
    dec_lots = collections.defaultdict(set)
    total = 0
    print('== fiches')
    for lot in LOTS:
        f = yaml.safe_load(open('notations/G07/lot_%s.yaml' % lot, encoding='utf-8'))
        sites = f['sites']
        total += len(sites)
        cats = collections.Counter(s['type'] for s in sites)
        for s in sites:
            for d in s['decisions']:
                dec_lots[d].add(lot)
        print('%s  base %s  %4d sites  %s' % (lot, f['meta']['base'], len(sites), dict(cats)))
    print('total %d sites' % total)
    # 2. collisions
    print('== collisions')
    cols = yaml.safe_load(open('notations/collisions.yaml', encoding='utf-8'))['collisions']
    a_appliquer, documentaires, difficultes = [], [], []
    for c in cols:
        e = c['etat_G05e']
        if e['intervention'].startswith('à appliquer en G0.7'):
            decs = re.findall(r'[A-Z][A-Za-z0-9.-]*(?:-[A-Z0-9]+)*', e['intervention'].split('(', 1)[1])
            lots = sorted({l for d in decs for l in dec_lots.get(d, ())})
            a_appliquer.append((c['id'], decs, lots))
            if not lots:
                err.append('%s : aucune décision appliquée (%s)' % (c['id'], decs))
        else:
            documentaires.append((c['id'], c.get('decision_G05', '')))
        if str(e['difficulte_scientifique']) != 'aucune':
            difficultes.append((c['id'], str(e['difficulte_scientifique'])))
    print('%d collisions ; %d à appliquer en G0.7 ; %d documentaires ; %d difficultés documentées'
          % (len(cols), len(a_appliquer), len(documentaires), len(difficultes)))
    for cid, decs, lots in a_appliquer:
        print('  %-15s %-28s → %s' % (cid, ', '.join(decs), ', '.join(lots) or 'AUCUN LOT'))
    derog = [cid for cid, d in documentaires if re.search(r'dérogation', str(d), re.I)]
    print('documentaires dont la décision mentionne une dérogation : %d %s' % (len(derog), derog))
    for cid, d in difficultes:
        print('  difficulté %-15s %s' % (cid, d[:110]))
    # 3. macros
    print('== macros G0.6 (état courant, volume I)')
    sty = open('Volume_I/iws-notations.sty', encoding='utf-8').read()
    noms = re.findall(r'\\newcommand\{\\(IWS[A-Za-z]+)\}', sty)
    texte = ''.join(open(f, encoding='utf-8').read() for f in glob.glob('Volume_I/*.tex') + glob.glob('Volume_I/Annexes/*.tex'))
    for n in noms:
        print('  \\%-12s %4d' % (n, len(re.findall(r'\\%s(?![a-zA-Z])' % n, texte))))
    # 4. figures
    print('== figures')
    ref = {}
    for v in ('volI', 'volII'):
        m = json.load(open('audits/G0/G0_00_controls/manifest_%s.json' % v, encoding='utf-8'))
        racine = 'Volume_I/' if v == 'volI' else 'Volume_II/fig/'
        for fig in m.get('graphics', []):
            p, h = fig.get('resolved'), fig.get('sha256')
            if p and h:
                ref[racine + p.split('/')[-1] if v == 'volII' else racine + p] = h
    figs = sorted(glob.glob('Volume_I/fig/scientifiques/*') + glob.glob('Volume_I/fig/planche_*.pdf') + glob.glob('Volume_II/fig/*.png'))
    for f in figs:
        h = hashlib.sha256(open(f, 'rb').read()).hexdigest()
        r = ref.get(f)
        etat = 'OK' if r == h else ('absent du manifeste' if r is None else 'ÉCART')
        print('  %-62s %s' % (f, etat))
        if etat != 'OK':
            err.append('%s : empreinte %s' % (f, etat))
    d = subprocess.run(['git', 'diff', '--name-only', 'g0-baseline', '--', 'Volume_I/fig', 'Volume_II/fig'],
                       capture_output=True, text=True).stdout.split()
    print('  fichiers de figures modifiés depuis g0-baseline : %d' % len(d))
    if d:
        err.append('figures modifiées : %s' % d)
    print('résultat : %s' % ('conforme' if not err else '%d écart(s) : %s' % (len(err), err)))
    return 1 if err else 0


if __name__ == '__main__':
    sys.exit(main())
