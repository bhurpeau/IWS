#!/usr/bin/env python3
"""CS7.0 — comparaison structurelle des deux versions antérieures à G0 du volume I.

FR : `g0-baseline` (c74fa04), Volume_I/ ; EN : référence anglaise historique versionnée en CS0 (e6d9c77),
Volume_I/_EN_/. Lecture seule : les fichiers sont lus par `git show`.

La comparaison ne porte pas sur la langue. Chaque ligne est réduite à un squelette indépendant de la langue :
segments mathématiques normalisés (espaces, séparateur décimal, contenu de \\text, \\mbox, \\textrm, \\textup
retiré), commandes structurantes et leurs arguments (label, ref, eqref, cite, begin, end, item, includegraphics,
resultstep, resultheading, sectionnement), statuts [XXX] et nombres décimaux du texte. Les deux suites de
squelettes sont alignées (difflib) ; les lignes de squelette égal sont « concordantes ». Chaque bloc non
concordant est classé : math (mathématiques différentes), structure (labels, renvois, environnements,
citations, sectionnement), nombre, insertion ou suppression (passage présent dans une seule version). Pour les
lignes concordantes de texte, le rapport des longueurs EN/FR signale les omissions ou ajouts possibles hors
des squelettes (seuils 0,45 et 2,2 ; lignes FR d'au moins 120 caractères).
Une concordance de squelette n'établit pas l'identité scientifique : elle localise les écarts à examiner.
Usage (racine du dépôt) : python3 -I audits/CS/CS7/CS7_0/scripts/comparaison_historique.py SORTIE.csv
"""
import csv
import difflib
import re
import subprocess
import sys

FR_REV, EN_REV = 'g0-baseline', 'e6d9c77'
FICHIERS = ['main.tex', 'IWS_PART_I.tex', 'IWS_PART_II.tex', 'IWS_PART_III.tex', 'TABLE_ENONCES.tex',
            'IWS_TOME_I_II_REFERENCES.bib'] + ['Annexes/IWS_ANNEXE_%s.tex' % x for x in 'ABCDEFGHIJKL']
MATH = re.compile(r'\$\$(.+?)\$\$|\$(.+?)\$|\\\((.+?)\\\)|\\\[(.+?)\\\]', re.S)
STRUCT = re.compile(r'\\(label|ref|eqref|cite[pt]?|begin|end|includegraphics|resultstep|input|bibliography'
                    r'|bibliographystyle)(?:\[[^]]*\])?\{([^}]*)\}|\\(resultheading)\{[^}]*\}\{([^}]*)\}'
                    r'|\\(chapter|section|subsection|subsubsection|paragraph|part|item|appendix)\b\*?'
                    r'|(\[(?:PROP|DEF|HYP|CONJ|NUM|CTRL|OUVERT|INTERP|PROP-COND|PROP-NUM|LIM|LEMME|COR|THM)[^]]*\])')
NOMBRE = re.compile(r'(?<![\w.{])\d+(?:\{,\}|[.,])\d+(?![\w}])')
DISPLAY = {'equation', 'equation*', 'align', 'align*', 'gather', 'gather*', 'multline', 'displaymath'}


def norm_math(s):
    s = re.sub(r'\\(?:text|mbox|textrm|textup|textit|emph)\s*\{[^{}]*\}', r'\\text{}', s)
    s = s.replace('{,}', '.').replace('\\,', '').replace('\\;', '').replace('\\!', '').replace('~', '')
    s = re.sub(r'\\(?:quad|qquad)\b', ' ', s)
    s = re.sub(r'\s+', '', s)
    s = re.sub(r'(?<=\d),(?=\d)', '.', s)
    return s


def squelette(lignes):
    """Squelette par ligne ; le mode mathématique d'affichage est suivi d'une ligne à l'autre."""
    out, env = [], None
    for l in lignes:
        l0 = re.sub(r'(?<!\\)%.*', '', l)
        toks = []
        m = re.match(r'\s*\\begin\{([^}]*)\}', l0)
        if env == '\\[':   # affichage \[ … \] sur plusieurs lignes
            fin = l0.find('\\]')
            toks.append('M:' + norm_math(l0[:fin] if fin >= 0 else l0))
            if fin >= 0:
                env = None
            out.append(tuple(t for t in toks if t != 'M:'))
            continue
        if l0.strip().startswith('\\[') and '\\]' not in l0:
            env = '\\['
            toks.append('M:' + norm_math(l0.strip()[2:]))
            out.append(tuple(t for t in toks if t != 'M:') or ('begin:\\[',))
            continue
        if env:
            fin = re.search(r'\\end\{%s\}' % re.escape(env), l0)
            corps = l0[:fin.start()] if fin else l0
            toks.append('M:' + norm_math(corps))
            if fin:
                toks.append('end:' + env)
                env = None
            out.append(tuple(t for t in toks if t not in ('M:',)))
            continue
        if m and m.group(1) in DISPLAY and '\\end{%s}' % m.group(1) not in l0:
            env = m.group(1)
            toks.append('begin:' + env)
            out.append(tuple(toks))
            continue
        for mm in MATH.finditer(l0):
            toks.append('M:' + norm_math(next(g for g in mm.groups() if g is not None)))
        texte = MATH.sub(' ', l0)
        for mm in STRUCT.finditer(texte):
            g = mm.groups()
            if g[0]:
                toks.append('%s:%s' % (g[0], g[1].strip()))
            elif g[2]:
                toks.append('resultheading:' + g[3])
            elif g[4]:
                toks.append(g[4])
            elif g[5]:
                toks.append('statut:' + g[5])
        for mm in NOMBRE.finditer(re.sub(r'\\(?:label|ref|eqref|cite|resultstep|includegraphics)\{[^}]*\}', '', texte)):
            toks.append('N:' + mm.group(0).replace('{,}', '.').replace(',', '.'))
        if not toks and texte_seul(l0):
            toks.append('T')   # ligne de texte sans squelette : conserve la structure des paragraphes
        out.append(tuple(toks))
    return out


def texte_seul(l):
    l = re.sub(r'(?<!\\)%.*', '', l)
    l = MATH.sub(' ', l)
    l = re.sub(r'\\[a-zA-Z]+\*?(\[[^]]*\])?(\{[^}]*\})?', ' ', l)
    return re.sub(r'\s+', ' ', l).strip()


MARQUEURS = [  # (nom, motif FR, motif EN) — modalités et quantificateurs portant sur la portée des énoncés
# « démontré / proved » n'y figure pas : « Démonstration » et « Proof » ne se correspondent pas mot à mot (en-têtes de
# preuve, « proved results »), d’où 57 faux écarts ; les statuts sont comparés à part (décompte des balises {[}XXX{]} :
# 86 balises, 53 lignes de table, identiques en ordre et en valeur, CHOIX/CHOICE et OUVERT/OPEN exceptés).
    ('unicité', r'\buniques?\b|\bunicit', r'\buniques?\b|\buniqueness\b'),
    ('strict', r'\bstrict', r'\bstrict'),
    ('au plus', r'\bau plus\b', r'\bat most\b'),
    ('au moins', r'\bau moins\b', r'\bat least\b'),
    ('équivalence logique', r'si et seulement si', r'if and only if|\biff\b'),
    ('nécessaire', r'\bnécessaire', r'\bnecessar'),
    ('suffisant', r'\bsuffisan|\bsuffi(?:t|sent)\b', r'\bsufficien|\bsuffices?\b|\benough\b'),
    ('conjecture', r'conjectur', r'conjectur'),
    ('numérique', r'numériq', r'numeric'),
    ('local', r'\blocal|\blocaux\b', r'\blocal'),
    ('global', r'\bglobal|\bglobaux\b', r'\bglobal'),
    ('ouvert (statut)', r'\bquestion ouverte|\bproblème ouvert|reste ouvert|\[OUVERT', r'\bopen question|\bopen problem|remains open|\[OUVERT'),
    ('existence', r'\bexist', r'\bexist'),
    ('presque', r'\bpresque', r'\balmost\b|\bnearly\b'),
    ('génériquement', r'génériq', r'\bgeneric'),
]


def marqueurs(txt, lang):
    txt = txt.lower()
    return {n: len(re.findall(fr if lang == 'FR' else en, txt)) for n, fr, en in MARQUEURS}


def classer(sa, sb):
    a = [t for s in sa for t in s if t != 'T']
    b = [t for s in sb for t in s if t != 'T']
    if not a and not b:
        na, nb = sum(s == ('T',) for s in sa), sum(s == ('T',) for s in sb)
        return 'texte' if na == nb else ('texte_suppression' if na > nb else 'texte_insertion')
    if not sb or not any(sb):
        return 'suppression' if any(sa) else 'texte'
    if not sa or not any(sa):
        return 'insertion'
    cats = set()
    da, db = set(a) - set(b), set(b) - set(a)
    for t in da | db:
        cats.add({'M': 'math', 'N': 'nombre'}.get(t.split(':')[0], 'structure'))
    if not cats:
        cats.add('ordre')
    return '+'.join(sorted(cats))


def git_lines(rev, path):
    return subprocess.run(['git', 'show', '%s:%s' % (rev, path)], capture_output=True, text=True,
                          check=True).stdout.splitlines()


def main(sortie):
    rows, bilan = [], []
    for f in FICHIERS:
        fr, en = git_lines(FR_REV, 'Volume_I/' + f), git_lines(EN_REV, 'Volume_I/_EN_/' + f)
        if f.endswith('.bib'):
            same = fr == en
            bilan.append((f, len(fr), len(en), len(fr) if same else 0, 0, 0, 0))
            continue
        sa, sb = squelette(fr), squelette(en)
        sm = difflib.SequenceMatcher(None, sa, sb, autojunk=False)
        conc, n_bloc, n_ratio, n_marq = 0, 0, 0, 0
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal':
                conc += i2 - i1
                for i, j in zip(range(i1, i2), range(j1, j2)):
                    tf, te = texte_seul(fr[i]), texte_seul(en[j])
                    if len(tf) >= 120 and (len(te) / len(tf) < 0.45 or len(te) / len(tf) > 2.2):
                        n_ratio += 1
                        rows.append(dict(fichier=f, lignes_FR='%d' % (i + 1), lignes_EN='%d' % (j + 1),
                                         categorie='longueur', ecart_squelette='rapport EN/FR %.2f' % (len(te) / len(tf)),
                                         FR=fr[i], EN=en[j]))
                # paragraphes alignés : marqueurs logiques
                debut = None
                for k in range(i1, i2 + 1):
                    vide = k == i2 or not fr[k].strip()
                    if vide and debut is not None:
                        pf = '\n'.join(fr[debut:k])
                        pe = '\n'.join(en[debut - i1 + j1:k - i1 + j1])
                        mf, me = marqueurs(pf, 'FR'), marqueurs(pe, 'EN')
                        diff = {n: (mf[n], me[n]) for n in mf if mf[n] != me[n]}
                        if diff:
                            n_marq += 1
                            rows.append(dict(fichier=f, lignes_FR='%d-%d' % (debut + 1, k),
                                             lignes_EN='%d-%d' % (debut - i1 + j1 + 1, k - i1 + j1),
                                             categorie='marqueur', ecart_squelette='; '.join(
                                                 '%s FR %d / EN %d' % (n, a, b) for n, (a, b) in diff.items()),
                                             FR=pf[:1500], EN=pe[:1500]))
                        debut = None
                    elif not vide and debut is None:
                        debut = k
                continue
            cat = classer(sa[i1:i2], sb[j1:j2])
            if cat == 'texte':
                continue
            n_bloc += 1
            a = [t for s in sa[i1:i2] for t in s]
            b = [t for s in sb[j1:j2] for t in s]
            ecart = 'FR seul : %s | EN seul : %s' % (sorted(set(a) - set(b))[:8], sorted(set(b) - set(a))[:8])
            rows.append(dict(fichier=f, lignes_FR='%d-%d' % (i1 + 1, i2) if i2 > i1 else '(après %d)' % i1,
                             lignes_EN='%d-%d' % (j1 + 1, j2) if j2 > j1 else '(après %d)' % j1,
                             categorie=cat, ecart_squelette=ecart,
                             FR='\n'.join(fr[i1:i2])[:1500], EN='\n'.join(en[j1:j2])[:1500]))
        bilan.append((f, len(fr), len(en), conc, n_bloc, n_ratio, n_marq))
    with open(sortie, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['fichier', 'lignes_FR', 'lignes_EN', 'categorie', 'ecart_squelette', 'FR', 'EN'],
                           quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)
    print('%-32s %6s %6s %10s %7s %8s %9s' % ('fichier', 'FR', 'EN', 'concord.', 'blocs', 'longueur', 'marqueurs'))
    for b in bilan:
        print('%-32s %6d %6d %10d %7d %8d %9d' % b)
    import collections
    print('catégories : %s' % dict(collections.Counter(r['categorie'] for r in rows)))


if __name__ == '__main__':
    main(sys.argv[1])
