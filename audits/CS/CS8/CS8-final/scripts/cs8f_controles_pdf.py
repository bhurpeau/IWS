#!/usr/bin/env python3
"""CS8-final - contrôles des compilations : journaux, labels, citations, DOI, statuts, métadonnées.

Usage : python3 -I cs8f_controles_pdf.py FR_REF EN_REF FR EN   (répertoires de compilation contenant main.aux, .log, .bbl, .pdf, sources)
"""
import re
import subprocess
import sys
import zlib
from collections import Counter

rd = lambda p: open(p, encoding='utf-8', errors='replace').read()  # noqa: E731


def labels(d):
    return {m.group(1): m.group(2) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{((?:[^{}]|\{[^{}]*\})*)\}', rd(d + '/main.aux'))
            if not m.group(1).startswith('tocindent')}


def toc(d):
    return [re.sub(r'\{\d+\}\{[^{}]*\}%?$', '', l) for l in rd(d + '/main.toc').splitlines() if l.startswith('\\contentsline')]


def lignes_statut(d):
    """(labels de la ligne, statuts de la ligne) pour chaque ligne de la table portant un statut."""
    r = []
    for l in rd(d + '/TABLE_ENONCES.tex').replace('OPEN', 'OUVERT').splitlines():
        s = re.findall(r'\{\[\}([A-Z-]+)\{\]\}', l)
        if s and l.count('&') >= 2:
            r.append((re.findall(r'\\ref\{([^}]+)\}', l.split('&')[0]), s))
    return r


D = dict(zip(('FR réf', 'EN réf', 'FR', 'EN'), sys.argv[1:5]))
for n, d in D.items():
    log = rd(d + '/main.log').replace('\n', ' \n')
    pdf = subprocess.run(['pdfinfo', d + '/main.pdf'], capture_output=True, text=True).stdout
    info = {k: v.strip() for k, v in (l.split(':', 1) for l in pdf.splitlines() if ':' in l)}
    print('%-6s : %s pages ; Overfull %d ; Underfull %d ; références/citations indéfinies %d ; LaTeX Warning %s ; avertissements de paquets %s' % (
        n, info['Pages'], len(re.findall('Overfull', log)), len(re.findall('Underfull', log)),
        len(re.findall(r'undefined', log)), dict(Counter(re.findall(r'LaTeX Warning: ([^\n]{0,60})', log))),
        dict(Counter(re.findall(r'Package (\w+) Warning', log)))))
    brut = open(d + '/main.pdf', 'rb').read()
    b = b''
    for m in re.finditer(rb'/Type /ObjStm.*?stream\r?\n', brut, re.S):  # le catalogue est dans un flux d'objets compressé
        b += zlib.decompressobj().decompress(brut[m.end():m.end() + 400000])
    print('         titre=%r ; auteur=%r ; langue=%s' % (info.get('Title', ''), info.get('Author', ''), re.findall(rb'/Lang\s*(\([^)]*\)|<[^>]*>)', b)))
L = {n: labels(d) for n, d in D.items()}
for a, b in (('FR réf', 'FR'), ('EN réf', 'EN'), ('FR', 'EN')):
    print('labels %s / %s : %d / %d ; communs %d ; numéros différents %d' % (
        a, b, len(L[a]), len(L[b]), len(set(L[a]) & set(L[b])), sum(L[a][k] != L[b].get(k) for k in L[a])))
C = {n: set(re.findall(r'\\bibcite\{([^}]+)\}', rd(d + '/main.aux'))) for n, d in D.items()}
O = {n: set(re.findall(r'\\doilink\{([^}]+)\}', rd(d + '/main.bbl'))) for n, d in D.items()}
print('citations :', {n: len(v) for n, v in C.items()}, 'identiques :', len({frozenset(v) for v in C.values()}) == 1)
print('DOI :', {n: len(v) for n, v in O.items()}, 'identiques :', len({frozenset(v) for v in O.values()}) == 1)
print('.bbl inchangés : FR %s ; EN %s' % tuple(rd(D[x + ' réf'] + '/main.bbl') == rd(D[x] + '/main.bbl') for x in ('FR', 'EN')))
T = {n: lignes_statut(d) for n, d in D.items()}
print('table des énoncés :', {n: (len(v), dict(Counter(x for _, s in v for x in s))) for n, v in T.items()}, 'identiques :', all(v == T['FR réf'] for v in T.values()))
for x in ('FR', 'EN'):
    a, b = toc(D[x + ' réf']), toc(D[x])
    print('table des matières %s : %d -> %d entrées ; entrées changées (hors page) :' % (x, len(a), len(b)))
    for l in sorted(set(b) - set(a)):
        print('   +', l[:170])
