#!/usr/bin/env python3
"""G0.9-i — manifeste final du chantier G0 (audits/G0/G0_09_final_manifest.md), lecture seule.

Contenu : références historiques et finales (IWS, iws-lean, dépôts connexes), empreintes SHA-256 de tous les fichiers
versionnés de Volume_I/ et Volume_II/ (sources, figures, compagnons), du référentiel notationnel (notations/, hors
scripts) et des PDF compilés (repris de audits/G0/G0_09_controls/compilations_finales.txt, compilation reproductible).
Les empreintes portent sur le contenu versionné au commit indiqué (git show), non sur l'arbre de travail. Seules des
références immuables (tags, identifiants de commit) sont lues, pour que le manifeste reste vérifiable après intégration.
Usage (racine IWS) : .venv-g0/bin/python -I audits/G0/G0_09_controls/manifeste_final.py [--check] [--ref COMMIT]
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys

OUT = 'audits/G0/G0_09_final_manifest.md'
COMP = 'audits/G0/G0_09_controls/compilations_finales.txt'
LEAN = os.path.join('..', 'iws-lean')
REFERENTIEL = ['notations/registry.yaml', 'notations/canonical.yaml', 'notations/conventions.yaml',
               'notations/forbidden_patterns.yaml', 'notations/NOTATIONS.md', 'notations/policy_G06.yaml',
               'notations/decisions_G05.yaml', 'notations/collisions.yaml', 'notations/crosswalk.csv',
               'notations/crosswalk_relations.yaml', 'notations/lean_crosswalk.csv', 'notations/lean_crosswalk_source.yaml',
               'notations/consolidation_G05e.yaml', 'notations/consolidation_G09.yaml', 'notations/etat_final_G09.yaml',
               'notations/latex/iws-notations.sty', 'notations/latex/test_iws_notations.tex']


def git(*a, depot='.'):
    return subprocess.run(['git', '-C', depot] + list(a), capture_output=True, check=True).stdout


def h(ref, f):
    return hashlib.sha256(git('show', '%s:%s' % (ref, f))).hexdigest()


def rev(r, depot='.'):
    return git('rev-parse', r + '^{commit}', depot=depot).decode().strip()


def construire(ref):
    ref = rev(ref)
    L = ['# G0 — Manifeste final (G0.9-i)', '',
         'Généré par `audits/G0/G0_09_controls/manifeste_final.py` (ne pas éditer). Empreintes SHA-256 du contenu '
         'versionné au commit de référence ; PDF : compilation reproductible de G0.9-g (`compilations_finales.txt`).', '',
         '**Commit de référence des empreintes :** `%s` (`harmonisation/g0`). Les manuscrits y sont identiques à ceux '
         'de `e40a243` (dernière modification des manuscrits, lot H816).' % ref, '',
         '## 1. Références', '', '| Dépôt | Référence | Commit | Rôle |', '|---|---|---|---|']
    refs = [('IWS', 'g0-baseline (tag)', rev('g0-baseline'), 'base immuable du chantier'),
            ('IWS', 'g0.1-inventaire-ref (tag)', rev('g0.1-inventaire-ref'), 'inventaire lexical de début'),
            ('IWS', 'main avant intégration', rev('c74fa04'), '`main` = `g0-baseline` pendant tout le chantier'),
            ('IWS', 'clôture G0.7', rev('23acd16'), 'application des conventions (lots L0–L6)'),
            ('IWS', 'lot A15', rev('3bb8103'), 'correction scientifique A-G02-15'),
            ('IWS', 'lot H816', rev('e40a243'), 'alignement éditorial de l\'annexe H'),
            ('IWS', 'référence des empreintes', ref, 'état final contrôlé')]
    if os.path.isdir(os.path.join(LEAN, '.git')):
        refs += [('iws-lean', 'annex-d-certified-v4.36.0 (tag ; `main` avant intégration)', rev('annex-d-certified-v4.36.0', LEAN),
                  'référence de certification historique'),
                 ('iws-lean', 'g0.8-d/documentation', rev('refs/heads/g0.8-d/documentation', LEAN), 'documentation G0.8-d'),
                 ('iws-lean', 'g0.9/documentation', rev('refs/heads/g0.9/documentation', LEAN), 'documentation G0.9-e (R-G0-08)')]
    for d, c in (('IWS_minimality_package', 'b1a9738'), ('IWS_1', '4240233')):
        p = os.path.join('..', d)
        if os.path.isdir(os.path.join(p, '.git')):
            refs.append((d, 'référence G0.0', rev(c, p), 'lecture seule, non modifié'))
    L += ['| %s | %s | `%s` | %s |' % r for r in refs]
    L += ['', '## 2. PDF compilés (G0.9-g)', '', '| Document | Pages | Labels | SHA-256 |', '|---|---|---|---|']
    for l in open(COMP, encoding='utf-8'):
        m = re.match(r'final\s+(\S+)\s+pages=(\d+).*labels=(\d+) sha256=([0-9a-f]+)', l)
        if m:
            L.append('| `%s` | %s | %s | `%s` |' % m.groups())
    for titre, prefixes in (('3. Sources des manuscrits et compagnons', ('Volume_I/', 'Volume_II/')),):
        fichiers = [f for f in git('ls-tree', '-r', '--name-only', ref, '--', 'Volume_I', 'Volume_II').decode().split('\n') if f]
        src = [f for f in fichiers if not f.startswith(('Volume_I/fig/', 'Volume_II/fig/'))]
        fig = [f for f in fichiers if f.startswith(('Volume_I/fig/', 'Volume_II/fig/'))]
        L += ['', '## ' + titre, '', '| Fichier | SHA-256 |', '|---|---|'] + ['| `%s` | `%s` |' % (f, h(ref, f)) for f in src]
        L += ['', '## 4. Figures (inchangées depuis `g0-baseline`)', '', '| Fichier | SHA-256 |', '|---|---|']
        L += ['| `%s` | `%s` |' % (f, h(ref, f)) for f in fig]
    L += ['', '## 5. Référentiel notationnel', '', '| Fichier | SHA-256 |', '|---|---|']
    L += ['| `%s` | `%s` |' % (f, h(ref, f)) for f in REFERENTIEL]
    return '\n'.join(L) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--ref', default='HEAD')
    a = ap.parse_args()
    txt = construire(a.ref)
    if a.check:
        ok = open(OUT, encoding='utf-8').read() == txt
        print('manifeste final : %s' % ('à jour' if ok else 'ÉCART'))
        return 0 if ok else 1
    open(OUT, 'w', encoding='utf-8').write(txt)
    print('écrit %s' % OUT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
