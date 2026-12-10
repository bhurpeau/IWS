#!/usr/bin/env python3
"""CS7b — contrôles de sortie de l'anglais (arbre de travail) contre le français 461e28e (iws-volI-fr-cs6).

C1 couverture : 259 entrées de JOURNAL_FR.csv, chacune avec un statut (CS7b_table_259.csv) ; 356 hunks de
   traduction, chacun rattaché à au moins une entrée et à une ligne de JOURNAL_EN.csv ; lignes CS7a conservées.
C2 squelettes : comparaison_historique rejouée entre FR 461e28e et l'anglais de travail ; comparée à la
   référence CS7a (FR iws-notations-v1.0 / anglais iws-volI-en-cs7a) ; blocs nouveaux ou disparus listés.
C3 renvois : multiensembles \\ref, \\eqref, \\cite, \\label, \\resultstep, \\resultheading par fichier.
C4 valeurs : multiensemble des nombres décimaux (virgule française {,} ramenée au point) par fichier.
C5 statuts : balises \\texttt{{[}…{]}} par fichier (OUVERT→OPEN, CHOIX→CHOICE, autres identiques).
C6 macros : \\IWS… par fichier ; paquet anglais identique à celui de 461e28e.
C7 intégrité : rien hors de Volume_I/_EN_ dans Volume_I, notations, audits/G0 ; tags inchangés.
Usage (racine du dépôt) : python3 -I audits/CS/CS7/CS7b/scripts/ctrl_cs7b.py SORTIE_ECARTS.csv
"""
import collections
import csv
import os
import re
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', 'CS7_0', 'scripts'))
import comparaison_historique as ch  # noqa: E402
sys.path.insert(0, ICI)
import cs7b_analyse as A  # noqa: E402

V1, CS6, EN0 = 'iws-notations-v1.0', '461e28e', 'iws-volI-en-cs7a'
TAGS = {'g0-baseline': '4622b8c9cd4fc24bebb109de4b09599b3a9fa8d6',
        'g0.1-inventaire-ref': 'c6c646e77b88163c10fffc4c48e4b6dc1f537e9e',
        'iws-notations-v1.0': '72a2054ea313ac8b8727dfbf66153f0dc90afd29',
        'iws-volI-fr-cs6': '7bafaf9f431824a0e4b3147de802de5feba6adbc',
        'iws-volI-en-cs7a': '8034751'}
_git_lines = ch.git_lines


def lignes(rev, path):
    if rev == 'TRAVAIL':
        with open(path, encoding='utf-8') as fh:
            return fh.read().splitlines()
    return _git_lines(rev, path)


def ecarts(fr_rev, en_rev, sortie):
    ch.FR_REV, ch.EN_REV, ch.git_lines = fr_rev, en_rev, lignes
    ch.main(sortie)
    with open(sortie, encoding='utf-8') as fh:
        return [r for r in csv.DictReader(fh) if r['categorie'] != 'marqueur']


def cle(r):
    return (r['fichier'], r['categorie'], r['ecart_squelette'])


def sans_commentaires(t):
    return '\n'.join(re.sub(r'(?<!\\)%.*', '', l) for l in t.split('\n'))


RENVOIS = re.compile(r'\\(ref|eqref|cite|label|resultstep|resultheading\{[^}]*\})\{([^}]*)\}')
NOMBRE = re.compile(r'(?<![\w.])\d+(?:\{,\}|\.)\d+')
STATUT = re.compile(r'\\texttt\{\{\[\}([^{}]*)\{\]\}\}')
EQUIV = {'OUVERT': 'OPEN', 'CHOIX': 'CHOICE'}


def main(sortie):
    ok = True
    # C1
    t = list(csv.DictReader(open('audits/CS/CS7/CS7b/CS7b_table_259.csv', encoding='utf-8')))
    prim = [r for r in t if not r['entree_agregee']]
    tous = {h['id'] for f in A.FICHIERS for h in A.hunks(f)[0] if h['classe'] == 'traduction'}
    vus = {x for r in prim for x in r['hunks_traduction'].split()}
    je = list(csv.DictReader(open('audits/CS/JOURNAL_EN.csv', encoding='utf-8')))
    je_b = {r['id_EN'] for r in je if r['sous_jalon'] == 'CS7b'}
    n_a = sum(r['sous_jalon'] == 'CS7a' for r in je)
    c1 = (len(prim) == 259 and all(r['statut'] for r in prim) and len(tous) == 356 and tous <= vus
          and tous <= je_b and n_a == 590)
    print('C1 couverture : %d entrées avec statut ; hunks de traduction %d, rattachés au journal FR %d, au journal '
          'EN %d ; lignes CS7a conservées %d : %s' % (len(prim), len(tous), len(tous & vus), len(tous & je_b),
                                                      n_a, c1))
    ok &= c1
    # C2
    ref = ecarts(V1, EN0, sortie + '.ref.csv')
    act = ecarts(CS6, 'TRAVAIL', sortie)
    os.remove(sortie + '.ref.csv')
    cr, ca = collections.Counter(map(cle, ref)), collections.Counter(map(cle, act))
    nouveaux, disparus = ca - cr, cr - ca
    print('C2 squelettes : blocs non concordants FR 461e28e / EN : %d (référence CS7a : %d) ; nouveaux : %d ; '
          'disparus : %d' % (len(act), len(ref), sum(nouveaux.values()), sum(disparus.values())))
    for k in nouveaux:
        print('   nouveau : %s' % (k,))
    for k in disparus:
        print('   disparu : %s' % (k,))
    # C3–C6
    sty = open('Volume_I/_EN_/iws-notations.sty', 'rb').read()
    sty6 = subprocess.run(['git', 'show', CS6 + ':Volume_I/iws-notations.sty'], capture_output=True).stdout
    c3, c4, c5, c6 = [], [], [], []
    for f in A.FICHIERS:
        fr = sans_commentaires('\n'.join(lignes(CS6, 'Volume_I/' + f)))
        en = sans_commentaires('\n'.join(lignes('TRAVAIL', 'Volume_I/_EN_/' + f)))
        for lst, fx in ((c3, lambda s: collections.Counter(m.group(0).split('{')[0] + m.group(2)
                                                           for m in RENVOIS.finditer(s))),
                        (c4, lambda s: collections.Counter(n.replace('{,}', '.') for n in NOMBRE.findall(s))),
                        (c6, lambda s: collections.Counter(re.findall(r'\\IWS[A-Za-z]+', s)))):
            a, b = fx(fr), fx(en)
            if a != b:
                lst.append((f, dict(a - b), dict(b - a)))
        a = collections.Counter(EQUIV.get(x, x) for x in STATUT.findall(fr))
        b = collections.Counter(STATUT.findall(en))
        if a != b:
            c5.append((f, dict(a - b), dict(b - a)))
    for nom, lst in (('C3 renvois', c3), ('C4 valeurs', c4), ('C5 statuts', c5), ('C6 macros', c6)):
        print('%s : %d fichiers en écart' % (nom, len(lst)))
        for e in lst:
            print('   %s : FR seul %s ; EN seul %s' % e)
    print('   paquet iws-notations.sty identique à 461e28e : %s' % (sty == sty6))
    ok &= not c3 and not c5 and not c6 and sty == sty6
    # C7
    r = subprocess.run(['git', 'status', '--porcelain', '--', 'Volume_I', 'notations', 'audits/G0'],
                       capture_output=True, text=True).stdout.splitlines()
    hors = [x for x in r if not x[3:].startswith('Volume_I/_EN_/')]
    tags = {k: subprocess.run(['git', 'rev-parse', k], capture_output=True, text=True).stdout.strip()
            for k in TAGS}
    tags_ok = all(tags[k].startswith(v) for k, v in TAGS.items())
    print('C7 intégrité : modifications hors _EN_ : %s ; tags inchangés : %s' % (hors or 'aucune', tags_ok))
    ok &= not hors and tags_ok
    print('bilan : %s (C2 et C4 : écarts listés, à justifier)' % ('conforme' if ok else 'NON CONFORME'))


if __name__ == '__main__':
    main(sys.argv[1])
