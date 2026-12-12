#!/usr/bin/env python3
"""CS8-final - corrections des sources du volume I (A-CS-58 à A-CS-61).

Remplacements exacts, un par un : (fichier, AR, ancien, nouveau). L'ancien texte doit apparaître exactement une fois
dans le fichier, sinon arrêt sans écriture. Aucun remplacement global.
Usage (racine du dépôt, sources à l'état 5382363) : python3 -I cs8f_corrections.py
Le journal des lignes modifiées est produit séparément par cs8f_differentiel.py.
"""
import sys

V, E = 'Volume_I/', 'Volume_I/_EN_/'
P = []


def r(f, ar, a, b):
    P.append((f, ar, a, b))


# --- AR-01 / A-CS-58 : priming (anglais)
f = E + 'TABLE_ENONCES.tex'
r(f, 'AR-01', '& Interface preconditioning &', '& Interface priming &')
f = E + 'IWS_PART_II.tex'
r(f, 'AR-01', '\\chapter{Preconditioning by a slow', '\\chapter{Priming by a slow')
r(f, 'AR-01', 'without preconditioning & 17/24', 'without priming & 17/24')
r(f, 'AR-01', 'full scalar preconditioning & 24/24', 'full scalar priming & 24/24')
r(f, 'AR-01', 'produces an \\textbf{interface preconditioning} if', 'produces \\textbf{interface priming} if')
r(f, 'AR-01', 'without preconditioning & 17 & 75', 'without priming & 17 & 75')
r(f, 'AR-01', 'part of the preconditioning therefore comes', 'part of the priming therefore comes')
r(f, 'AR-01', '\\text{preconditioning}', '\\text{priming}')
r(f, 'AR-01', 'After a preconditioning exposure', 'After a priming exposure')
r(f, 'AR-01', 'baseline without preconditioning', 'baseline without priming')
r(f, 'AR-01', 'The preconditioning is global.', 'The priming is global.')
r(f, 'AR-01', '\\chapter{Appropriation, preconditioning and', '\\chapter{Appropriation, priming and')
r(f, 'AR-01', '\\section{Preconditioning}', '\\section{Priming}')
r(f, 'AR-01', 'A preconditioning leaves the system', 'Priming leaves the system')
r(f, 'AR-01', 'Preconditioning bears on their', 'Priming bears on their')
r(f, 'AR-01', 'the preconditioning and directional-memory controls', 'the priming and directional-memory controls')
r(f, 'AR-01', 'that several preconditionings compose', 'that several priming episodes compose')
f = E + 'IWS_PART_III.tex'
r(f, 'AR-01', 'contains a preconditioning episode $P$', 'contains a priming episode $P$')
r(f, 'AR-01', 'but without this preconditioning.', 'but without this priming episode.')
r(f, 'AR-01', 'that the preconditioning remains silent', 'that the priming episode remains silent')
r(f, 'AR-01', 'then the preconditioning has transformed', 'then the priming episode has transformed')
r(f, 'AR-01', 'The preconditioning therefore does not merely', 'The priming episode therefore does not merely')
r(f, 'AR-01', 'preceding the preconditioning.', 'preceding the priming episode.')
f = E + 'Annexes/IWS_ANNEXE_H.tex'
r(f, 'AR-01', 'composition with a preconditioning.', 'composition with a priming episode.')
r(f, 'AR-01', 'preconditioned histories,', 'primed histories,')
f = E + 'Annexes/IWS_ANNEXE_F.tex'
r(f, 'AR-01', '\\section{Scalar preconditioning of the interface}', '\\section{Scalar interface priming}')
r(f, 'AR-01', '\\section{Effect of preconditioning}', '\\section{Effect of priming}')
r(f, 'AR-01', '\\text{without preconditioning} & 17', '\\text{without priming} & 17')
r(f, 'AR-01', 'part of the preconditioning comes', 'part of the priming comes')
r(f, 'AR-01', '\\text{without preconditioning}\n', '\\text{without priming}\n')
r(f, 'AR-01', 'The preconditioning becomes exactly invisible', 'The priming episode becomes exactly invisible')
r(f, 'AR-01', 'relative to the arm without preconditioning.', 'relative to the arm without priming.')
r(f, 'AR-01', 'the transferability of a preconditioning', 'the transferability of a priming episode')
r(f, 'AR-01', 'the order of several preconditionings.', 'the order of several priming episodes.')
r(f, 'AR-01', 'Does the preconditioning come', 'Does the priming come')
r(f, 'AR-01', '\\text{directional preconditioning of', '\\text{directional priming of')
r(E + 'Annexes/IWS_ANNEXE_E.tex', 'AR-01', 'scalar preconditioning;', 'scalar priming;')

# --- AR-04 / A-CS-59 : profondeur de séparabilité (deux langues)
r(V + 'Annexes/IWS_ANNEXE_G.tex', 'AR-04', 'la profondeur de séparation\n\\eqref{eq:annexe-G-longueur-separation}',
  'la profondeur de séparabilité\n\\eqref{eq:annexe-G-longueur-separation}')
r(E + 'Annexes/IWS_ANNEXE_G.tex', 'AR-04', 'the separation depth\n\\eqref{eq:annexe-G-longueur-separation}',
  'the separability depth\n\\eqref{eq:annexe-G-longueur-separation}')

# --- AR-05 : coquille
r(V + 'Annexes/IWS_ANNEXE_D.tex', 'AR-05', 'sur son puit positif', 'sur son puits positif')

# --- AR-10 à AR-14 / A-CS-61 : anglais
r(E + 'Annexes/IWS_ANNEXE_I.tex', 'AR-10', 'motivates by the inertia of $ssc$', 'motivates by the inertness of $ssc$')
r(E + 'Annexes/IWS_ANNEXE_K.tex', 'AR-11', 'A control pair with the same $z_4$', 'A witness pair with the same $z_4$')
r(E + 'Annexes/IWS_ANNEXE_K.tex', 'AR-11', 'is a control for the structural part (i)', 'is a witness of the structural part (i)')
r(E + 'Annexes/IWS_ANNEXE_L.tex', 'AR-12', '\\section{Separation tree}', '\\section{Separability tree}')
r(E + 'main.tex', 'AR-13', '\\chapter{Ultrametric and separability}', '\\chapter{Ultrametrics and separability}')
r(E + 'main.tex', 'AR-14', '\\backmatter\n\\end{document}', '\\end{document}')

# --- AR-03 : figures françaises accentuées (nouvelles ressources fig/scientifiques/fr/) et légende
f = V + 'IWS_PART_III.tex'
for n in ('figure_frontiere_reponse', 'figure_raccord_frontiere', 'figure_separabilite_budgets'):
    r(f, 'AR-03', '{fig/scientifiques/%s.png}' % n, '{fig/scientifiques/fr/%s.png}' % n)
r(f, 'AR-03', 'histoires reelles', 'histoires réelles')

# --- AR-02, AR-06 à AR-09 : préambules
COMMUN = [
    ('AR-07', '\\makeatletter\n\n\\providecommand*{\\toclevel@tome}{-2}%',
     '\\makeatletter\n\n'
     '{FR}\\renewcommand*\\l@section{\\@dottedtocline{1}{1.5em}{2.9em}}\n\n'
     '\\providecommand*{\\toclevel@tome}{-2}%'),
    ('AR-08', '\\makeatother\n\n\\newcounter{tome}',
     '{BL}\\renewcommand*{\\cleardoublepage}{%\n'
     '  \\clearpage\n'
     '  \\if@twoside\\ifodd\\c@page\\else\n'
     '    \\hbox{}\\thispagestyle{empty}\\newpage\n'
     '  \\fi\\fi\n'
     '}\n\n\\makeatother\n\n\\newcounter{tome}'),
    ('AR-08', '\\newcommand{\\planche}[4]{%\n', '\\newcommand{\\planche}[4]{%\n  \\thispagestyle{plain}%\n'),
]
COM = {V: {'{FR}': '% Table des matières : boîte élargie pour les numéros de section à cinq caractères (37.10 et suivants).\n',
           '{BL}': "% Les pages blanches insérées avant ou après une page de Tome ne portent ni en-tête ni folio.\n"},
       E: {'{FR}': '% Table of contents: wider box for five-character section numbers (37.10 and following).\n',
           '{BL}': '% Blank pages inserted before or after a Book page carry neither running head nor folio.\n'}}
for base in (V, E):
    for ar, a, b in COMMUN:
        for k, v in COM[base].items():
            b = b.replace(k, v)
        r(base + 'main.tex', ar, a, b)
    lang = 'fr-FR' if base == V else 'en-US'
    r(base + 'main.tex', 'AR-09', '\\urlstyle{same}\n',
      '\\urlstyle{same}\n\\hypersetup{%\n  pdftitle={IWS — Inner World System, Volume I},%\n'
      '  pdfauthor={BadH},%\n  pdflang={LANG}%\n}\n'.replace('LANG', lang))
r(V + 'main.tex', 'AR-06', '\\babelprovide[main,import]{french}\n',
  '\\babelprovide[main,import]{french}\n\\setlocalecaption{french}{part}{Partie}\n')
r(V + 'main.tex', 'AR-02', '\\title{IWS}\n', '\\title{IWS --- Inner World System}\n')
r(V + 'main.tex', 'AR-02', '\\subtitle{Noyau hybride', '\\subtitle{Volume I}\n\\subtitle{Noyau hybride')
r(V + 'main.tex', 'AR-02', '\\date{septembre 2026}', '\\date{Version 1.0 --- décembre 2026}')
r(E + 'main.tex', 'AR-02', '\\date{September 2026}', '\\date{Version 1.0 --- December 2026}')


if __name__ == '__main__':
    T = {}
    for f, ar, a, b in P:
        s = T.setdefault(f, open(f, encoding='utf-8').read())
        n = s.count(a)
        if n != 1:
            sys.exit('ARRÊT (rien écrit) : %s : %d occurrence(s) de %r' % (f, n, a))
        T[f] = s.replace(a, b)
    for f, s in T.items():
        open(f, 'w', encoding='utf-8').write(s)
    print(len(P), 'remplacements exacts dans', len(T), 'fichiers')
