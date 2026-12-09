#!/usr/bin/env python3
"""CS6.4 — espace insécable avant la ponctuation haute (« : », « ; », « ! », « ? ») en mode texte.

Le volume importe la langue française par \\babelprovide sans espacement automatique de la ponctuation
et neutralise les raccourcis de babel ; une espace saisie avant « : » est donc sécable, et le signe peut
être rejeté en début de ligne (32 cas dans la compilation de clôture de CS4). Le script remplace, en
mode texte seulement, une espace simple précédant l'un de ces signes par « ~ ».
Exclus : mode mathématique ($…$, \\(…\\), \\[…\\], equation, aligned, array, pmatrix, cases, gathered),
verbatim, commentaires, préambule de main.tex, TABLE_ENONCES.tex (table inchangée à l'octet).
Idempotent. Usage : python3 -I audits/CS/CS6/scripts/cs6_ponctuation.py [--appliquer]
"""
import glob
import re
import sys
from pathlib import Path

FR = sorted(f for f in glob.glob('Volume_I/*.tex') + glob.glob('Volume_I/Annexes/*.tex')
            if not f.endswith('TABLE_ENONCES.tex'))
MATH_ENV = {'equation', 'equation*', 'align', 'align*', 'gather', 'gather*', 'multline', 'displaymath', 'math'}
VERB_ENV = {'verbatim'}
PREAMBULE_MAIN = 139


def traiter_texte(src, debut_ligne=0):
    out, i, n, math, verb, ligne, cpt = [], 0, len(src), [], False, 0, 0
    while i < n:
        c = src[i]
        if c == '\n':
            ligne += 1
        if ligne < debut_ligne:
            out.append(c); i += 1; continue
        if verb:
            m = re.match(r'\\end\{verbatim\}', src[i:])
            if m:
                verb = False; out.append(m.group(0)); i += m.end(); continue
            out.append(c); i += 1; continue
        if c == '%' and (i == 0 or src[i - 1] != '\\'):
            j = src.find('\n', i); j = n if j < 0 else j
            out.append(src[i:j]); i = j; continue
        if c == '\\':
            m = re.match(r'\\(begin|end)\{([^}]*)\}', src[i:])
            if m:
                env = m.group(2)
                if m.group(1) == 'begin' and env in VERB_ENV:
                    verb = True
                elif env in MATH_ENV:
                    if m.group(1) == 'begin':
                        math.append(env)
                    elif math and math[-1] == env:
                        math.pop()
                out.append(m.group(0)); i += m.end(); continue
            two = src[i:i + 2]
            if two in ('\\(', '\\['):
                math.append(two); out.append(two); i += 2; continue
            if two in ('\\)', '\\]'):
                if math:
                    math.pop()
                out.append(two); i += 2; continue
            out.append(src[i:i + 2]); i += 2; continue
        if c == '$':
            if src[i:i + 2] == '$$':
                if math and math[-1] == '$$':
                    math.pop()
                else:
                    math.append('$$')
                out.append('$$'); i += 2; continue
            if math and math[-1] == '$':
                math.pop()
            else:
                math.append('$')
            out.append(c); i += 1; continue
        if (not math and c == ' ' and i + 1 < n and src[i + 1] in ':;!?' and i > 0
                and src[i - 1] not in ' \n~' and (i + 2 >= n or src[i + 2] in ' \n}\\)»' or src[i + 2] == '\n')):
            out.append('~'); i += 1; cpt += 1; continue
        out.append(c); i += 1
    return ''.join(out), cpt, math


def main(appliquer):
    total, ok = 0, True
    nouveaux = {}
    for f in FR:
        src = Path(f).read_text(encoding='utf-8')
        res, cpt, pile = traiter_texte(src, PREAMBULE_MAIN if f.endswith('main.tex') else 0)
        if pile:
            print('%s : mode mathématique non refermé en fin de fichier %s — ÉCHEC' % (f, pile)); ok = False
        if cpt:
            print('  %-42s %4d' % (f.replace('Volume_I/', ''), cpt))
        total += cpt
        nouveaux[f] = res
    print('espaces insécables posées : %d' % total)
    if ok and appliquer:
        for f, t in nouveaux.items():
            if t != Path(f).read_text(encoding='utf-8'):
                Path(f).write_text(t, encoding='utf-8')
        print('écrit')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main('--appliquer' in sys.argv))
