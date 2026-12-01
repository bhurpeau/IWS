#!/usr/bin/env python3
"""G0.7 — état d'application des 65 collisions du catalogue (champ « etat_G07 » de notations/collisions.yaml).

Le champ « etat_G05e » (consolidation G0.5e) est un diagnostic historique : il n'est pas modifié. Le champ
« etat_G07 » est inséré juste après lui. Pour chaque collision « à appliquer en G0.7 », il indique les lots
dont les sites citent l'une de ses décisions (fiches notations/G07/lot_L*.yaml) et les contrôles associés ;
pour les autres, « documentaire ». La difficulté scientifique n'est pas réévaluée : elle reste celle
d'etat_G05e (aucun statut scientifique n'est modifié sur le seul fondement de l'application éditoriale).

Usage (depuis la racine) : .venv-g0/bin/python -I notations/scripts/etat_G07.py --apply | --check
Code de sortie : 0 si le catalogue porte l'état attendu (--check) ou a été écrit (--apply).
"""
import argparse
import collections
import re
import sys

import yaml

CAT = 'notations/collisions.yaml'
LOTS = ['L1', 'L2', 'L3', 'L4', 'L5', 'L6']
CLOTURES = {'L1': 'c163919', 'L2': 'ee610fc', 'L3': '86589f0', 'L4': 'e9cd7a7', 'L5': '02edfd9', 'L6': 'clôture G0.7'}


def etats():
    dec_lots = collections.defaultdict(set)
    for lot in LOTS:
        for s in yaml.safe_load(open('notations/G07/lot_%s.yaml' % lot, encoding='utf-8'))['sites']:
            for d in s['decisions']:
                dec_lots[d].add(lot)
    out = {}
    for c in yaml.safe_load(open(CAT, encoding='utf-8'))['collisions']:
        e = c['etat_G05e']
        if e['intervention'].startswith('à appliquer en G0.7'):
            decs = [d.strip() for d in e['intervention'].split('(', 1)[1].rstrip(')').split(',')]
            lots = sorted({l for d in decs for l in dec_lots.get(d, ())})
            if not lots:
                raise SystemExit('%s : aucune décision appliquée (%s)' % (c['id'], decs))
            inter = 'appliquée en G0.7 (%s ; décisions %s)' % (', '.join('%s, clôture %s' % (l, CLOTURES[l]) for l in lots),
                                                              ', '.join(decs))
            ctrl = 'apply_G07.py --controler (lots clos sur leur état de clôture) ; audit_G07.py'
        else:
            inter = 'documentaire ; aucune édition des manuscrits en G0.7'
            ctrl = 'audit_G07.py'
        out[c['id']] = '{intervention: "%s", controles: "%s", difficulte_scientifique: "inchangée (voir etat_G05e)"}' % (inter, ctrl)
    return out


def rendre(texte, et):
    out, cur = [], None
    lignes = [l for l in texte.split('\n') if not l.startswith('  etat_G07: ')]
    for ln in lignes:
        if ln.startswith('- id: '):
            cur = ln[6:].strip()
        out.append(ln)
        if cur in et and ln.startswith('  etat_G05e: '):
            out.append('  etat_G07: ' + et.pop(cur))
    if et:
        raise SystemExit('état non inséré : %s' % list(et))
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--apply', action='store_true')
    g.add_argument('--check', action='store_true')
    a = ap.parse_args()
    texte = open(CAT, encoding='utf-8').read()
    et = etats()
    n_app = sum(1 for v in et.values() if 'appliquée' in v)
    nouveau = rendre(texte, dict(et))
    yaml.safe_load(nouveau)
    if a.apply:
        open(CAT, 'w', encoding='utf-8').write(nouveau)
        print('etat_G07 écrit : %d collisions, dont %d appliquées en G0.7' % (len(et), n_app))
        return 0
    ok = nouveau == texte
    print('etat_G07 : %s (%d collisions, %d appliquées)' % ('à jour' if ok else 'ÉCART', len(et), n_app))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
