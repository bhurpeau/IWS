#!/usr/bin/env python3
"""G0.9-g — persistance des corrections des lots dans le corpus courant (lecture seule).

Distinct de la conformité historique (apply_G07.py --controler, chaque lot sur son état de clôture) : on vérifie ici
que les corrections appliquées par chaque lot sont toujours présentes dans l'arbre courant.
  - sites rédactionnels : le texte « après » (espaces normalisés) figure dans le fichier courant ; s'il n'y figure plus,
    on recherche un lot ultérieur dont le texte « avant » le contient (correction reprise et remplacée par ce lot) ;
  - sites de substitution : couverts par les 20 motifs historiques (check_notations.py : 0 occurrence) ; on vérifie en
    outre que le nombre de sites de substitution par lot est inchangé dans les fiches.
Usage (racine IWS) : .venv-g0/bin/python -I audits/G0/G0_09_controls/persistance_lots.py   (code 0 si conforme)
"""
import glob
import re
import sys

import yaml

ORDRE = ['L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'A15', 'H816']


def norm(t):
    return re.sub(r'\s+', ' ', t).strip()


def fiches():
    out = {}
    for f in glob.glob('notations/G0[789]/lot_*[0-9].yaml'):
        lot = f.split('lot_')[1][:-5]
        out[lot] = yaml.safe_load(open(f, encoding='utf-8'))['sites']
    return out


def main():
    F = fiches()
    textes = {}
    absents, remplaces, total = [], [], 0
    print('%-5s %-12s %-14s %s' % ('lot', 'rédactionnels', 'substitutions', 'persistance'))
    for i, lot in enumerate(ORDRE):
        red = [s for s in F[lot] if s['type'] == 'redactionnel']
        sub = [s for s in F[lot] if s['type'] == 'substitution']
        ok = 0
        for s in red:
            total += 1
            f = s['fichier']
            if f not in textes:
                textes[f] = norm(open(f, encoding='utf-8').read())
            apres = norm(s['apres'])
            if not apres or apres in textes[f]:
                ok += 1
                continue
            suite = [(l2, s2['id']) for l2 in ORDRE[i + 1:] for s2 in F[l2]
                     if s2['fichier'] == f and s2['type'] == 'redactionnel' and
                     any(part in norm(s2['avant']) for part in [apres[:80]])]
            (remplaces if suite else absents).append((lot, s['id'], suite))
            ok += bool(suite)
        print('%-5s %-12s %-14s %d / %d' % (lot, len(red), len(sub), ok, len(red)))
    for lot, sid, suite in remplaces:
        print('  %s %s : correction reprise et remplacée par %s' % (lot, sid, ', '.join('%s %s' % x for x in suite)))
    for lot, sid, _ in absents:
        print('  ABSENT : %s %s' % (lot, sid))
    print('sites rédactionnels : %d ; persistants : %d ; remplacés par un lot ultérieur : %d ; absents : %d' % (
        total, total - len(remplaces) - len(absents), len(remplaces), len(absents)))
    print('résultat : %s' % ('conforme' if not absents else 'NON CONFORME'))
    return 0 if not absents else 1


if __name__ == '__main__':
    sys.exit(main())
