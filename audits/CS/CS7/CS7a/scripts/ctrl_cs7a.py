#!/usr/bin/env python3
"""CS7a — contrôles de sortie de la version anglaise (arbre de travail) contre le français iws-notations-v1.0.

C1 couverture : 755 sites traités, chacun rattaché à une intervention de JOURNAL_EN.csv.
C2 squelettes : comparaison_historique (CS7.0) rejouée entre FR iws-notations-v1.0 et l'anglais de travail ;
   les blocs non concordants doivent être exactement les écarts légitimes déjà recensés en CS7.0 entre
   g0-baseline et e6d9c77 (traductions d'indices et de \\text, reflux, virgule DH-06, planches), à numéros de
   ligne près ; tout autre bloc est signalé.
C3 notations : pour chaque forme remplacée par G0 et chaque forme d'arrivée, nombre d'occurrences (segments
   mathématiques, frontière de symbole) égal dans chaque fichier entre l'anglais et le français v1.0 ; cela
   vérifie à la fois les remplacements et la conservation des 55 occurrences non visées.
C4 macros : chaque macro \\IWS… employée est définie par iws-notations.sty ; mêmes décomptes par fichier qu'en
   français v1.0 ; la copie anglaise du paquet est identique octet pour octet à la copie v1.0.
C5 intégrité : français (Volume_I hors _EN_), notations, audits/G0 inchangés par rapport à HEAD ; seuls des
   fichiers de Volume_I/_EN_ sont modifiés dans Volume_I ; tags inchangés.
Les labels, numéros imprimés, renvois indéfinis et la reproductibilité sont contrôlés par compilation_cs7a.sh.
Usage (racine du dépôt) : python3 -I audits/CS/CS7/CS7a/scripts/ctrl_cs7a.py SORTIE_ECARTS.csv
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
from cs7a_analyse import dans_affichage  # noqa: E402

V1, G0, EN0 = 'iws-notations-v1.0', 'g0-baseline', 'e6d9c77'
TAGS = {'g0-baseline': '4622b8c9cd4fc24bebb109de4b09599b3a9fa8d6',
        'g0.1-inventaire-ref': 'c6c646e77b88163c10fffc4c48e4b6dc1f537e9e',
        'iws-notations-v1.0': '72a2054ea313ac8b8727dfbf66153f0dc90afd29',
        'iws-volI-fr-cs6': '7bafaf9f431824a0e4b3147de802de5feba6adbc'}
_git_lines = ch.git_lines


def lignes(rev, path):
    if rev == 'TRAVAIL':
        with open(path, encoding='utf-8') as fh:
            return fh.read().splitlines()
    return _git_lines(rev, path)


def compte_math(lignes_, forme):
    """Occurrences de la forme dans le mode mathématique seul : segments délimités, et lignes entières à
    l'intérieur des affichages multilignes ; frontière de symbole pour une lettre ou une commande."""
    motif = re.escape(forme)
    if re.fullmatch(r'[A-Za-z]', forme):
        motif = r'(?<![A-Za-z\\])' + motif + r'(?![A-Za-z])'
    elif re.fullmatch(r'\\[A-Za-z]+', forme):
        motif += r'(?![A-Za-z])'
    n = 0
    for l, aff in zip(lignes_, dans_affichage(lignes_)):
        l = re.sub(r'\\(?:text|mbox|textrm|textup|label|ref|eqref)\{[^}]*\}', ' ', re.sub(r'(?<!\\)%.*', '', l))
        segs = [l] if aff else [next(g for g in m.groups() if g is not None) for m in ch.MATH.finditer(l)]
        n += sum(len(re.findall(motif, s)) for s in segs)
    return n


def ecarts(fr_rev, en_rev, sortie):
    ch.FR_REV, ch.EN_REV, ch.git_lines = fr_rev, en_rev, lignes
    ch.main(sortie)
    with open(sortie, encoding='utf-8') as fh:
        return [r for r in csv.DictReader(fh) if r['categorie'] != 'marqueur']


def cle(r):
    """Signature d'un écart indépendante des numéros de ligne."""
    return (r['fichier'], r['categorie'], r['ecart_squelette'])


def main(sortie):
    ok = True
    # C1
    with open('audits/CS/CS7/CS7a/CS7a_sites_G0_traitement.csv', encoding='utf-8') as fh:
        t = list(csv.DictReader(fh))
    with open('audits/CS/JOURNAL_EN.csv', encoding='utf-8') as fh:
        j = {r['id_EN'] for r in csv.DictReader(fh)}
    c1 = len(t) == 755 and all(r['id_EN'] and set(r['id_EN'].split(';')) <= j for r in t)
    print('C1 couverture : %d sites, tous rattachés au journal : %s' % (len(t), c1))
    ok &= c1
    # C2
    ref = ecarts(G0, EN0, sortie + '.ref.csv')
    act = ecarts(V1, 'TRAVAIL', sortie)
    os.remove(sortie + '.ref.csv')
    cr, ca = collections.Counter(map(cle, ref)), collections.Counter(map(cle, act))
    nouveaux, disparus = ca - cr, cr - ca
    print('C2 squelettes : blocs non concordants FR v1.0 / EN de travail : %d (référence CS7.0 : %d) ; '
          'nouveaux : %d ; disparus : %d' % (len(act), len(ref), sum(nouveaux.values()), sum(disparus.values())))
    for k in nouveaux:
        print('   nouveau : %s' % (k,))
    for k in disparus:
        print('   disparu : %s' % (k,))
    print('   catégories : %s' % dict(collections.Counter(r['categorie'] for r in act)))
    # C3
    with open('audits/CS/CS0/CS0_ecarts_EN_sites.csv', encoding='utf-8') as fh:
        sites = [s for s in csv.DictReader(fh) if s['type'] == 'substitution']
    formes = sorted({s['avant'] for s in sites} | {s['apres'] for s in sites})
    c3 = []
    for f in ch.FICHIERS:
        if f.endswith('.bib'):
            continue
        fr, en = lignes(V1, 'Volume_I/' + f), lignes('TRAVAIL', 'Volume_I/_EN_/' + f)
        for x in formes:
            a, b = compte_math(fr, x), compte_math(en, x)
            if a != b:
                c3.append((f, x, a, b))
    print('C3 notations : %d formes × %d fichiers ; écarts d\'occurrences : %d' % (len(formes), 17, len(c3)))
    for e in c3:
        print('   %s %r FR v1.0 %d / EN %d' % e)
    # C4
    sty = open('Volume_I/_EN_/iws-notations.sty', 'rb').read()
    sty_v1 = subprocess.run(['git', 'show', V1 + ':Volume_I/iws-notations.sty'], capture_output=True).stdout
    definies = set(re.findall(rb'\\newcommand\{(\\IWS[A-Za-z]+)\}', sty))
    c4 = []
    for f in ch.FICHIERS:
        fr = '\n'.join(lignes(V1, 'Volume_I/' + f))
        en = '\n'.join(lignes('TRAVAIL', 'Volume_I/_EN_/' + f))
        mf = collections.Counter(re.findall(r'\\IWS[A-Za-z]+', fr))
        me = collections.Counter(re.findall(r'\\IWS[A-Za-z]+', en))
        if mf != me:
            c4.append((f, dict(mf - me), dict(me - mf)))
        for m in me:
            if m.encode() not in definies:
                c4.append((f, 'non défini', m))
    en_main = '\n'.join(lignes('TRAVAIL', 'Volume_I/_EN_/main.tex'))
    c4ok = sty == sty_v1 and not c4 and '\\usepackage{iws-notations}' in en_main
    print('C4 macros : paquet identique à v1.0 : %s ; %d macros définies ; écarts : %s ; chargé par main.tex : %s'
          % (sty == sty_v1, len(definies), c4 or 'aucun', '\\usepackage{iws-notations}' in en_main))
    ok &= c4ok
    # C5
    r = subprocess.run(['git', 'status', '--porcelain', '--', 'Volume_I', 'notations', 'audits/G0'],
                       capture_output=True, text=True).stdout.splitlines()
    hors = [x for x in r if not x[3:].startswith('Volume_I/_EN_/')]
    tags = {k: subprocess.run(['git', 'rev-parse', k], capture_output=True, text=True).stdout.strip()
            for k in TAGS}
    c5 = not hors and tags == TAGS
    print('C5 intégrité : modifications hors _EN_ : %s ; tags inchangés : %s' % (hors or 'aucune', tags == TAGS))
    ok &= c5
    print('bilan C1–C5 : %s (C2 et C3 : écarts listés ci-dessus, à justifier)' % ('conforme' if ok else 'NON CONFORME'))


if __name__ == '__main__':
    main(sys.argv[1])
