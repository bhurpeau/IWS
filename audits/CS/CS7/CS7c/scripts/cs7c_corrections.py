#!/usr/bin/env python3
"""CS7c.1–2, 5 — corrections terminologiques, linguistiques et éditoriales de l'anglais.

Chaque correction : (id, fichier relatif à Volume_I/_EN_, ancien, nouveau, nombre d'occurrences attendu,
référence). Déterministe : chaque fichier touché est relu au tag iws-volI-en-cs7b, puis les corrections sont
appliquées dans l'ordre, avec vérification du nombre exact d'occurrences de l'ancien texte ; le résultat est
écrit dans l'arbre de travail. Relancer le script redonne le même arbre.
Il écrit sorties/cs7c_corrections.csv (une ligne par correction, avec lignes d'arrivée).
Usage (racine IWS) : python3 -I audits/CS/CS7/CS7c/scripts/cs7c_corrections.py
"""
import csv
import os
import subprocess

R = 'Volume_I/_EN_/'
A = 'Annexes/IWS_ANNEXE_'
C = [
    # G-09 : separability depth là où le français dit « profondeur de séparabilité » ; G l. 975 conservé
    ('CS7c-T-01', 'TABLE_ENONCES.tex', '& Separation depth & equivalence', '& Separability depth & equivalence', 1, 'G-09'),
    ('CS7c-T-02', 'IWS_PART_III.tex', 'The separation depth\n', 'The separability depth\n', 1, 'G-09'),
    ('CS7c-T-03', A + 'G.tex', 'No class, no separation depth and', 'No class, no separability depth and', 1, 'G-09'),
    ('CS7c-T-04', A + 'G.tex', 'values of the separation depth', 'values of the separability depth', 1, 'G-09'),
    ('CS7c-T-05', A + 'G.tex', '& Separation depth of \\(X\\)', '& Separability depth of \\(X\\)', 1, 'G-09'),
    ('CS7c-T-06', A + 'L.tex', 'what separation depth is associated', 'what separability depth is associated', 1, 'G-09'),
    ('CS7c-T-07', A + 'L.tex', 'The answer is the separation depth', 'The answer is the separability depth', 1, 'G-09'),
    ('CS7c-T-08', A + 'L.tex', 'governed by the separation depth,', 'governed by the separability depth,', 1, 'G-09'),
    ('CS7c-T-09', A + 'L.tex', '--- separation depth.}', '--- separability depth.}', 1, 'G-09'),
    ('CS7c-T-10', A + 'L.tex', 'Ultrametric inequality for separation depth}', 'Ultrametric separability inequality}', 1,
     'G-09 ; FR « Inégalité ultramétrique de séparabilité »'),
    ('CS7c-T-11', A + 'L.tex', '& separation depth \\\\', '& separability depth \\\\', 1, 'G-09'),
    ('CS7c-T-12', A + 'L.tex', 'The separation depth provides', 'The separability depth provides', 1, 'G-09'),
    ('CS7c-T-13', A + 'L.tex', 'from another by a separation depth,', 'from another by a separability depth,', 1, 'G-09'),
    # G-05
    ('CS7c-T-14', A + 'E.tex', '\\subsection{Fixed cycle of the interface}', '\\subsection{Fixed interface cycle}', 1, 'G-05'),
    ('CS7c-T-15', A + 'E.tex', 'The cycle of the interface creates', 'The interface cycle creates', 1, 'G-05'),
    # G-50
    ('CS7c-T-16', A + 'E.tex', 'period gap', 'period discrepancy', 6, 'G-50'),
    # G-35 : adhérence (jamais accumulation)
    ('CS7c-T-17', A + 'H.tex', 'and $b$ is an adherent point of $\\{', 'and $b$ lies in the closure of $\\{', 1, 'G-35'),
    ('CS7c-T-18', A + 'H.tex', 'and if $b$ is an adherent point of\n', 'and if $b$ lies in the closure of\n', 1, 'G-35'),
    ('CS7c-T-19', A + 'H.tex', '$b$ is an adherent point of this set', '$b$ lies in the closure of this set', 1, 'G-35'),
    ('CS7c-T-20', A + 'I.tex', 'this intersection is an adherent point, in\n', 'this intersection lies in the closure, in\n', 1, 'G-35'),
    ('CS7c-T-21', A + 'J.tex', 'in $C^\\circ$ is an adherent point, in\n', 'in $C^\\circ$ lies in the closure, in\n', 1, 'G-35'),
    ('CS7c-T-22', A + 'J.tex', 'each zero is an adherent point of the\n', 'each zero lies in the closure of the\n', 1, 'G-35'),
    ('CS7c-T-23', A + 'J.tex', 'hence $q$ is an adherent point of\n', 'hence $q$ lies in the closure of\n', 1, 'G-35'),
    ('CS7c-T-24', A + 'J.tex', 'since $q$ is an adherent point of both', 'since $q$ lies in the closure of both', 1, 'G-35'),
    # G-42, G-44, G-52
    ('CS7c-T-25', A + 'L.tex', 'A regraduation \\(c', 'A regrading \\(c', 1, 'G-42'),
    ('CS7c-T-26', A + 'G.tex', '\\emph{anchored complete behavioral quotient}', '\\emph{complete anchored behavioral quotient}', 1,
     'G-44'),
    ('CS7c-T-27', A + 'H.tex', 'Compression without linearity assumption}', 'Compression without a linearity assumption}', 1,
     'G-52'),
    ('CS7c-T-28', 'TABLE_ENONCES.tex', 'Exact compression without linearity assumption',
     'Exact compression without a linearity assumption', 1, 'G-52'),
    # AN-CS7b-08 : FR « indécidabilité de son support », « interdit seulement de décider si »
    ('CS7c-T-29', A + 'K.tex', 'plasticity and underdetermination of its support}', 'plasticity and undecidability of its support}',
     1, 'AN-CS7b-08 ; A-CS-49'),
    ('CS7c-T-30', A + 'K.tex', 'It leaves underdetermined only whether that\nvariable',
     'It only prevents deciding whether that\nvariable', 1, 'AN-CS7b-08 ; FR « interdit seulement de décider si »'),
    # CS7c.2 : anglais américain
    ('CS7c-L-01', 'IWS_PART_III.tex', 'The path travelled', 'The path traveled', 1, 'CS7c.2 (américain)'),
    # CS7c.3 : figures anglaises (originaux conservés dans fig/scientifiques/)
    ('CS7c-F-01', 'IWS_PART_II.tex', '{fig/scientifiques/figure_trois_seuils.pdf}', '{fig/scientifiques/en/figure_trois_seuils.pdf}', 1, 'A-CS-45'),
    ('CS7c-F-02', 'IWS_PART_II.tex', '{fig/scientifiques/figure_duree_appropriation.pdf}', '{fig/scientifiques/en/figure_duree_appropriation.pdf}', 1, 'A-CS-45'),
    ('CS7c-F-03', 'IWS_PART_III.tex', '{fig/scientifiques/figure_frontiere_reponse.png}', '{fig/scientifiques/en/figure_frontiere_reponse.png}', 1, 'A-CS-45'),
    ('CS7c-F-04', 'IWS_PART_III.tex', '{fig/scientifiques/figure_raccord_frontiere.png}', '{fig/scientifiques/en/figure_raccord_frontiere.png}', 1, 'A-CS-45'),
    ('CS7c-F-05', 'IWS_PART_III.tex', '{fig/scientifiques/figure_separabilite_budgets.png}', '{fig/scientifiques/en/figure_separabilite_budgets.png}', 1, 'A-CS-45'),
    ('CS7c-F-06', 'IWS_PART_III.tex', '\\emph{histoires reelles (F-III.6, $D\\geq 15$)}', '\\emph{real histories (F-III.6, $D\\geq 15$)}', 1,
     'CS7c.3 : libellé de la figure traduit'),
    # CS7c.4 : planches (DH-01) et couverture
    ('CS7c-P-01', 'main.tex', '\n\\planche{', '\n\\hspace{0pt}\n\\vfill\n\\planche{', 3, 'DH-01 (encadrement du français)'),
    ('CS7c-P-02', 'main.tex', '\n\\input{IWS_PART_', '\n\\vfill\n\\hspace{0pt}\n\\newpage\n\\input{IWS_PART_', 3, 'DH-01'),
    ('CS7c-P-03', 'main.tex', '\\title{Inner World System}', '\\title{IWS --- Inner World System}', 1, 'CS7c.4 (couverture)'),
    ('CS7c-P-04', 'main.tex', '\\subtitle{Hybrid core, open system, interface and histories}',
     '\\subtitle{Volume I}\n\\subtitle{Hybrid core, open system, interface and histories}', 1, 'CS7c.4 (couverture)'),
    # CS7c.5 : DH-06
    ('CS7c-E-01', 'IWS_PART_III.tex', 'Let one and the same initial realization\n\\[\nX_0\\in\\mathfrak X\n\\]\nbe subjected to two histories',
     'Consider one and the same initial realization\n\\[\nX_0\\in\\mathfrak X,\n\\]\nand subject it to two histories', 1,
     'DH-06 ; A-CS-55 : « it » désigne sans ambiguïté la réalisation \\(X_0\\) (et non \\(\\mathfrak X\\))'),
    ('CS7c-P-05', 'main.tex', '{Book I --- The Furrow}', '{Book I --- The furrow}', 1, 'CS7c.2 (casse des titres de planche)'),
    # CS7c.5 : boîtes trop pleines (mise en page seule ; texte et formules inchangés)
    ('CS7c-E-02', 'IWS_PART_II.tex',
     '\\[\n\\text{external state}\n\\longrightarrow\n\\text{writing into the trace}\n\\longrightarrow\n\\text{modification of the restoring term}\n\\longrightarrow\n\\text{evolution of the state}.\n\\]',
     '\\[\n\\begin{aligned}\n&\\text{external state}\n\\longrightarrow\n\\text{writing into the trace}\n\\\\\n&\\qquad\\longrightarrow\n\\text{modification of the restoring term}\n\\longrightarrow\n\\text{evolution of the state}.\n\\end{aligned}\n\\]',
     1, 'CS7c.5 : overfull 62,9 pt (chaîne causale coupée en deux lignes)'),
    ('CS7c-E-03', 'Annexes/IWS_ANNEXE_D.tex',
     '\\boxed{\n\\text{loading of the trace}\n+\n\\text{temporary instability of the rest state}\n+\n\\text{crossing of the autonomous saddle}.\n}',
     '\\boxed{\n\\begin{array}{c}\n\\text{loading of the trace}\n+\n\\text{temporary instability of the rest state}\n\\\\\n+\n\\text{crossing of the autonomous saddle}.\n\\end{array}\n}',
     1, 'CS7c.5 : overfull 31,6 pt (D l. 1902, encadré sur deux lignes)'),
    ('CS7c-E-04', 'Annexes/IWS_ANNEXE_B.tex',
     '\\section{Difference from the abbreviated formulation in the body of the text}',
     '\\section{Difference from the abbreviated formulation in the body of the text}\n\\sectionmark{Difference from the abbreviated formulation}',
     1, 'CS7c.5 : en-tête courant trop large (64,6 pt) ; titre et table des matières inchangés'),
    ('CS7c-E-05', 'TABLE_ENONCES.tex', '@{}p{0.075\\textwidth}p{0.135\\textwidth}p{0.46\\textwidth}p{0.245\\textwidth}@{}',
     '@{}p{0.085\\textwidth}p{0.135\\textwidth}p{0.45\\textwidth}p{0.245\\textwidth}@{}', 1,
     'CS7c.5 : en-têtes « Statement » trop larges (4 pt) ; largeur totale inchangée'),
]
EXTRA = []  # complété par cs7c_corrections_suite.py


def appliquer(liste):
    textes = {}
    for _, f, *_ in liste:
        if f not in textes:
            textes[f] = subprocess.run(['git', 'show', 'iws-volI-en-cs7b:' + R + f], capture_output=True,
                                       check=True).stdout.decode('utf-8')
    lignes = []
    for cid, f, old, new, n, ref in liste:
        t = textes[f]
        k = t.count(old)
        assert k == n, (cid, f, k, n)
        t = t.replace(old, new)
        textes[f] = t
        pos, ls = 0, []
        while True:
            i = t.find(new, pos)
            if i < 0:
                break
            ls.append(str(t.count('\n', 0, i) + 1))
            pos = i + len(new)
        lignes.append([cid, f, old.replace('\n', '⏎'), new.replace('\n', '⏎'), n, ';'.join(ls), ref])
    for f, t in textes.items():
        with open(R + f, 'w', encoding='utf-8') as fh:
            fh.write(t)
    return lignes


if __name__ == '__main__':
    out = appliquer(C + EXTRA)
    os.makedirs('audits/CS/CS7/CS7c/sorties', exist_ok=True)
    with open('audits/CS/CS7/CS7c/sorties/cs7c_corrections.csv', 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['id', 'fichier', 'ancien', 'nouveau', 'occurrences', 'lignes_EN', 'reference'])
        w.writerows(out)
    print(len(out), 'corrections appliquées depuis iws-volI-en-cs7b ;', len({r[1] for r in out}), 'fichiers')
