#!/usr/bin/env python3
"""CS7c — contrôles de sortie de l'anglais consolidé (arbre de travail).

C0 traçabilité : relancer cs7c_corrections.py (depuis iws-volI-en-cs7b) redonne l'arbre de travail octet pour
   octet ; toute différence textuelle EN cs7b → travail provient donc d'une correction listée.
C1 nature des changements (EN cs7b → travail) : renvois, statuts, macros \\IWS… identiques ; nombres et
   contenus mathématiques comparés, écarts listés (attendus : ponctuation DH-06, mise en forme aligned/array,
   largeurs de colonnes de la table des énoncés).
C2 squelettes FR 461e28e / EN travail, comparés à FR 461e28e / EN iws-volI-en-cs7b : blocs nouveaux et disparus.
C3–C6 renvois, valeurs, statuts, macros contre le français 461e28e (comme ctrl_cs7b) ; paquet .sty et .bst.
C7 DOI : ensembles des DOI de la bibliographie anglaise et française identiques.
C8 intégrité : rien hors de Volume_I/_EN_ dans Volume_I, notations, audits/G0 ; tags inchangés ; figures
   originales conformes au manifeste G0 (dans Volume_I/fig et Volume_I/_EN_/fig).
Usage (racine du dépôt) : python3 -I audits/CS/CS7/CS7c/scripts/ctrl_cs7c.py SORTIE_ECARTS.csv
"""
import collections
import hashlib
import os
import re
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', 'CS7b', 'scripts'))
import ctrl_cs7b as B  # noqa: E402
import cs7b_analyse as A  # noqa: E402

CS6, EN_B = '461e28e', 'iws-volI-en-cs7b'
TAGS = dict(B.TAGS, **{'iws-volI-en-cs7b': '7bc936f'})
G0 = {'figure_duree_appropriation.pdf': 'b785c204', 'figure_frontiere_reponse.png': 'c22285ab',
      'figure_raccord_frontiere.png': 'a24918f3', 'figure_separabilite_budgets.png': 'a112cd8b',
      'figure_trois_seuils.pdf': '7a7cd54a'}
MATH = re.compile(r'(?<!\\)\\\[(.*?)(?<!\\)\\\]|\$\$(.*?)\$\$|(?<!\\)\$(.*?)(?<!\\)\$|(?<!\\)\\\((.*?)(?<!\\)\\\)', re.S)


def empreinte_en():
    h = hashlib.sha256()
    for racine, _, fs in sorted(os.walk('Volume_I/_EN_')):
        for f in sorted(fs):
            p = os.path.join(racine, f)
            h.update(p.encode() + open(p, 'rb').read())
    return h.hexdigest()


def maths(s):
    return collections.Counter(re.sub(r'\s+', '', next(g for g in m.groups() if g is not None))
                               for m in MATH.finditer(s))


def main(sortie):
    ok = True
    # C0
    avant = empreinte_en()
    subprocess.run([sys.executable, '-I', os.path.join(ICI, 'cs7c_corrections.py')], check=True,
                   stdout=subprocess.DEVNULL)
    c0 = empreinte_en() == avant
    print('C0 traçabilité : arbre EN reproduit par cs7c_corrections.py : %s' % c0)
    ok &= c0
    # C1
    print('C1 nature des changements EN %s → travail :' % EN_B)
    c1 = True
    for f in A.FICHIERS + ['main.tex']:
        a = B.sans_commentaires('\n'.join(B.lignes(EN_B, 'Volume_I/_EN_/' + f)))
        b = B.sans_commentaires('\n'.join(B.lignes('TRAVAIL', 'Volume_I/_EN_/' + f)))
        if a == b:
            continue
        for nom, fx in (('renvois', lambda s: collections.Counter(m.group(0) for m in B.RENVOIS.finditer(s))),
                        ('statuts', lambda s: collections.Counter(B.STATUT.findall(s))),
                        ('macros', lambda s: collections.Counter(re.findall(r'\\IWS[A-Za-z]+', s)))):
            if fx(a) != fx(b):
                c1 = False
                print('   %s : %s modifiés' % (f, nom))
        na = collections.Counter(B.NOMBRE.findall(a))
        nb = collections.Counter(B.NOMBRE.findall(b))
        ma, mb = (maths(a), maths(b)) if f != 'main.tex' else (collections.Counter(), collections.Counter())
        print('   %-30s nombres : -%s +%s ; maths : -%s +%s' % (f, dict(na - nb), dict(nb - na),
                                                               list((ma - mb).elements()), list((mb - ma).elements())))
    print('   renvois, statuts et macros inchangés : %s' % c1)
    ok &= c1
    # C2
    ref = B.ecarts(CS6, EN_B, sortie + '.ref.csv')
    act = B.ecarts(CS6, 'TRAVAIL', sortie)
    os.remove(sortie + '.ref.csv')
    cr, ca = collections.Counter(map(B.cle, ref)), collections.Counter(map(B.cle, act))
    print('C2 squelettes : blocs non concordants FR 461e28e / EN : %d (référence CS7b : %d) ; nouveaux %d ; '
          'disparus %d' % (len(act), len(ref), sum((ca - cr).values()), sum((cr - ca).values())))
    for k in ca - cr:
        print('   nouveau : %s' % (k,))
    for k in cr - ca:
        print('   disparu : %s' % (k,))
    # C3–C6
    c3, c4, c5, c6 = [], [], [], []
    for f in A.FICHIERS:
        fr = B.sans_commentaires('\n'.join(B.lignes(CS6, 'Volume_I/' + f)))
        en = B.sans_commentaires('\n'.join(B.lignes('TRAVAIL', 'Volume_I/_EN_/' + f)))
        for lst, fx in ((c3, lambda s: collections.Counter(m.group(0).split('{')[0] + m.group(2)
                                                           for m in B.RENVOIS.finditer(s))),
                        (c4, lambda s: collections.Counter(n.replace('{,}', '.') for n in B.NOMBRE.findall(s))),
                        (c6, lambda s: collections.Counter(re.findall(r'\\IWS[A-Za-z]+', s)))):
            x, y = fx(fr), fx(en)
            if x != y:
                lst.append((f, dict(x - y), dict(y - x)))
        x = collections.Counter(B.EQUIV.get(s, s) for s in B.STATUT.findall(fr))
        y = collections.Counter(B.STATUT.findall(en))
        if x != y:
            c5.append((f, dict(x - y), dict(y - x)))
    for nom, lst in (('C3 renvois', c3), ('C4 valeurs', c4), ('C5 statuts', c5), ('C6 macros', c6)):
        print('%s : %d fichiers en écart' % (nom, len(lst)))
        for e in lst:
            print('   %s : FR seul %s ; EN seul %s' % e)
    st = collections.Counter(B.STATUT.findall('\n'.join('\n'.join(B.lignes('TRAVAIL', 'Volume_I/_EN_/' + f))
                                                         for f in A.FICHIERS)))
    print('   statuts EN (toutes sources) : %s' % dict(sorted(st.items())))
    for p in ('iws-notations.sty', 'iws-unsrt-doi.bst'):
        e = open('Volume_I/_EN_/' + p, 'rb').read() == subprocess.run(
            ['git', 'show', CS6 + ':Volume_I/' + p], capture_output=True).stdout
        print('   %s identique à 461e28e : %s' % (p, e))
        ok &= e
    ok &= not c3 and not c5 and not c6
    # C7
    doi = re.compile(r'doi\s*=\s*\{([^}]*)\}', re.I)
    de = set(doi.findall(open('Volume_I/_EN_/IWS_TOME_I_II_REFERENCES.bib', encoding='utf-8').read()))
    df = set(doi.findall('\n'.join(B.lignes(CS6, 'Volume_I/IWS_TOME_I_II_REFERENCES.bib'))))
    print('C7 DOI : EN %d, FR %d, ensembles identiques : %s' % (len(de), len(df), de == df))
    ok &= de == df and len(de) == 13
    # C8
    r = subprocess.run(['git', 'status', '--porcelain', '--', 'Volume_I', 'notations', 'audits/G0'],
                       capture_output=True, text=True).stdout.splitlines()
    hors = [x for x in r if not x[3:].startswith('Volume_I/_EN_/')]
    tags = {k: subprocess.run(['git', 'rev-parse', k], capture_output=True, text=True).stdout.strip() for k in TAGS}
    tags_ok = all(tags[k].startswith(v) for k, v in TAGS.items())
    figs = all(hashlib.sha256(open(d + f, 'rb').read()).hexdigest().startswith(h) for f, h in G0.items()
               for d in ('Volume_I/fig/scientifiques/', 'Volume_I/_EN_/fig/scientifiques/'))
    print('C8 intégrité : modifications hors _EN_ : %s ; tags inchangés : %s ; figures originales G0 : %s'
          % (hors or 'aucune', tags_ok, figs))
    ok &= not hors and tags_ok and figs
    print('bilan : %s (C1, C2 et C4 : écarts listés, à justifier)' % ('conforme' if ok else 'NON CONFORME'))


if __name__ == '__main__':
    main(sys.argv[1])
