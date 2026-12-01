#!/usr/bin/env python3
"""G0.6 — contrôle lexical des notations remplacées dans les manuscrits (lecture seule).

Lit notations/forbidden_patterns.yaml (généré par render_registry.py). Pour chaque motif : fichiers (glob),
bornes textuelles optionnelles (« entre » : [début, fin], fin absente = fin du fichier), occurrences avec
numéro de ligne. Les commentaires LaTeX sont comptés comme le texte (même convention que les inventaires).
Un motif borne une portée ; il ne prouve pas l'identité de chaque occurrence.

Usage (depuis la racine) :
  .venv-g0/bin/python -I notations/scripts/check_notations.py              occurrences restantes
  .venv-g0/bin/python -I notations/scripts/check_notations.py --inventaire compare aux inventaires « attendu »
  options : --motif ID (un seul motif) ; --detail (liste des occurrences) ;
            --ref COMMIT (lit les manuscrits à ce commit, par git show : inventaire de référence avant un lot G0.7)
Codes de sortie : 0 conforme (aucune occurrence ; ou, avec --inventaire, comptes égaux aux inventaires) ;
1 occurrences restantes ou écart d'inventaire ; 2 erreur de configuration (motif invalide, fichier ou borne absents).
"""
import argparse
import glob
import re
import subprocess
import sys

import yaml

PAT = 'notations/forbidden_patterns.yaml'


class ConfigError(Exception):
    pass


def scan(m, read=lambda p: open(p, encoding='utf-8').read()):
    files = sorted({f for g in m['fichiers'] for f in glob.glob(g)})
    if not files:
        raise ConfigError('%s : aucun fichier pour %s' % (m['id'], m['fichiers']))
    try:
        rx = re.compile(m['motif'])
    except re.error as e:
        raise ConfigError('%s : motif invalide (%s)' % (m['id'], e))
    hits = []
    for f in files:
        txt = read(f)
        a, b = 0, len(txt)
        if m.get('entre'):
            deb, fin = m['entre']
            a = txt.find(deb)
            if a < 0:
                raise ConfigError('%s : borne de début absente dans %s' % (m['id'], f))
            if fin:
                b = txt.find(fin, a + len(deb))
                if b < 0:
                    raise ConfigError('%s : borne de fin absente dans %s' % (m['id'], f))
        for mt in rx.finditer(txt, a, b):
            ligne = txt.count('\n', 0, mt.start()) + 1
            hits.append((f, ligne, mt.group(0)))
    return hits


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--inventaire', action='store_true')
    ap.add_argument('--motif')
    ap.add_argument('--detail', action='store_true')
    ap.add_argument('--patterns', default=PAT)
    ap.add_argument('--ref')
    a = ap.parse_args(argv)
    lire = (lambda p: subprocess.run(['git', 'show', '%s:%s' % (a.ref, p)], capture_output=True, check=True).stdout.decode('utf-8')) \
        if a.ref else (lambda p: open(p, encoding='utf-8').read())
    try:
        conf = yaml.safe_load(open(a.patterns, encoding='utf-8'))
        motifs = [m for m in conf['motifs'] if not a.motif or m['id'] == a.motif]
        if not motifs:
            raise ConfigError('motif inconnu : %s' % a.motif)
        res = [(m, scan(m, read=lire)) for m in motifs]
    except ConfigError as e:
        print('ERREUR DE CONFIGURATION :', e)
        return 2
    bad = 0
    for m, hits in res:
        n = len(hits)
        if a.inventaire:
            ok = n == m['attendu']
            print('%-16s %4d  attendu %4d  %s  (%s)' % (m['id'], n, m['attendu'], 'OK' if ok else 'ÉCART', ', '.join(m['decisions'])))
        else:
            ok = n == 0
            print('%-16s %4d occurrence(s)  → %s  (%s)' % (m['id'], n, m['cible'], ', '.join(m['decisions'])))
        bad += not ok
        if a.detail:
            for f, ligne, g in hits:
                print('    %s:%d  %s' % (f, ligne, g))
    print('résultat : %s' % ('conforme' if not bad else '%d motif(s) non conforme(s)' % bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
