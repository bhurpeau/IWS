#!/usr/bin/env python3
"""CS7b — application des traductions à l'anglais.

Part de l'anglais au tag iws-volI-en-cs7a ; pour chaque hunk FR v1.0 → CS6 de classe « traduction »
(cs7b_analyse.py), remplace la plage anglaise localisée par le bloc de traductions/<fichier>.txt
(« @@ <id> » puis les lignes anglaises ; bloc vide : suppression ; « @@ <id> CONSERVE » : anglais inchangé,
justification dans la table de traitement ; « @@ <id> PLAGE a-b » : la plage anglaise remplacée est fixée
explicitement, lignes a à b de l'anglais CS7a, lorsque l'ordre des mots anglais déborde la plage localisée). Les hunks de classe « typographie » laissent l'anglais inchangé.
Copie iws-unsrt-doi.bst depuis 461e28e. Remplacements appliqués de bas en haut.
Usage : python3 -I audits/CS/CS7/CS7b/scripts/cs7b_appliquer.py [--partiel]   (racine du dépôt)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cs7b_analyse as A  # noqa: E402

ICI = A.ICI


def blocs(f):
    p = os.path.join(ICI, 'traductions', f.replace('Annexes/', '') + '.txt')
    if not os.path.exists(p):
        return {}, {}
    out, cle = {}, None
    plages = {}
    with open(p, encoding='utf-8') as fh:
        for l in fh.read().split('\n'):
            if l.startswith('@@ '):
                x = l[3:].split()
                cle = x[0]
                assert cle not in out, cle
                out[cle] = 'CONSERVE' if x[1:] == ['CONSERVE'] else []
                if x[1:2] == ['PLAGE']:
                    a, b = x[2].split('-')
                    plages[cle] = (int(a) - 1, int(b))
            elif cle is not None and out[cle] != 'CONSERVE':
                out[cle].append(l)
    for k, v in out.items():   # dernière ligne vide d'un bloc (fin de fichier) retirée
        if v != 'CONSERVE' and v and v[-1] == '' and k == list(out)[-1]:
            v.pop()
    return out, plages


# Corrections sémantiques de clôture (arbitrages A-CS-49 et A-CS-50), appliquées après les hunks ; chaque
# ancien texte doit figurer exactement une fois. (id, fichier, ancien, nouveau, arbitrage)
CORRECTIONS = [
    ('CS7b-SEM-01', 'Annexes/IWS_ANNEXE_K.tex',
     'Detectable as an active clock, ontologically underdetermined}]',
     'Detectable as a clock, ontologically undecidable}]', 'A-CS-49 (titre du corollaire)'),
    ('CS7b-SEM-02', 'Annexes/IWS_ANNEXE_K.tex',
     'ontologically underdetermined under the conclusion of Lemma',
     'ontologically undecidable under the conclusion of Lemma',
     'A-CS-49 (même expression française « indécidable comme ontologie », registre de statut)'),
    ('CS7b-SEM-03', 'TABLE_ENONCES.tex',
     'Detectable as a clock (i), ontologically underdetermined (ii,',
     'Detectable as a clock (i), ontologically undecidable (ii,',
     'A-CS-49 (même expression française, table des énoncés)'),
    ('CS7b-SEM-04', 'Annexes/IWS_ANNEXE_K.tex',
     'between law and state is underdetermined by observation as soon as the two',
     'between law and state is not observable as soon as the two', 'A-CS-50 (conclusion)'),
]


def corriger(f, out):
    texte = '\n'.join(out)
    for cid, cf, ancien, nouveau, _ in CORRECTIONS:
        if cf == f:
            assert texte.count(ancien) == 1, cid
            texte = texte.replace(ancien, nouveau)
    return texte.split('\n')


def main(partiel):
    manquants, total = [], 0
    for f in A.FICHIERS:
        hs, a, b, en = A.hunks(f)
        bl, plages = blocs(f)
        inconnus = set(bl) - {h['id'] for h in hs if h['classe'] == 'traduction'}
        assert not inconnus, (f, inconnus)
        out = list(en)
        for h in sorted(hs, key=lambda h: h['e1'], reverse=True):
            if h['classe'] != 'traduction':
                continue
            total += 1
            if h['id'] not in bl:
                manquants.append(h['id'])
                continue
            if bl[h['id']] == 'CONSERVE':
                continue
            e1, e2 = plages.get(h['id'], (h['e1'], h['e2']))
            assert e1 <= h['e1'] and e2 >= h['e2'] and e2 - e1 <= h['e2'] - h['e1'] + 3, h['id']
            out[e1:e2] = bl[h['id']]
        out = corriger(f, out)
        with open('Volume_I/_EN_/' + f, 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(out))
    bst = A.show(A.CS6, 'Volume_I/iws-unsrt-doi.bst')
    with open('Volume_I/_EN_/iws-unsrt-doi.bst', 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(bst))
    print('hunks à traduire : %d ; manquants : %d' % (total, len(manquants)))
    if manquants and not partiel:
        print(manquants)
        sys.exit(1)


if __name__ == '__main__':
    main('--partiel' in sys.argv)
