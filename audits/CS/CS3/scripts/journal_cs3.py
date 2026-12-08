#!/usr/bin/env python3
"""CS3 — génération des lignes CS3 de audits/CS/JOURNAL_FR.csv.

Même méthode que CS1 et CS2 (audits/CS/CS1/scripts/journal_cs1.py, dont les fonctions sont
réutilisées sans modification) : extraits avant/après tirés mécaniquement du différentiel entre la
référence BASE (fin de CS2) et l'état CS3, blocs voisins regroupés, métadonnées attribuées par clés
textuelles. Le script échoue si un bloc n'est couvert par aucune clé ou si une clé ne couvre
aucun bloc.

Tant que CS3 n'est pas validé et commité, CIBLE vaut None : l'état « après » est lu dans l'arbre
de travail et commit_FR vaut « à renseigner ». Après validation, CIBLE et COMMIT_FR seront fixés
dans un commit documentaire ultérieur (le commit CS3 ne contient pas son propre SHA).

Les lignes CS1 et CS2 du journal sont conservées telles quelles ; seules les lignes CS3-* sont
remplacées. Usage (depuis la racine du dépôt IWS) : python3 -I audits/CS/CS3/scripts/journal_cs3.py
"""
import csv
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'CS1', 'scripts'))
from journal_cs1 import CHAMPS, clusters, cle_ok, git_show, label_before  # noqa: E402

BASE = 'f197838'   # fin de CS2 (commit documentaire ; Volume_I identique à c744e80)
CIBLE = '6edb89527e0ded4ee23185f5fb98d1c0b87ce7c4'   # commit CS3 (commit documentaire ultérieur)
COMMIT_FR = CIBLE or 'à renseigner'
OUT = 'audits/CS/JOURNAL_FR.csv'
GAP = 10

A = 'Volume_I/Annexes/IWS_ANNEXE_'
P2, P3 = 'Volume_I/IWS_PART_II.tex', 'Volume_I/IWS_PART_III.tex'
T = 'Volume_I/TABLE_ENONCES.tex'
S = 'scientifique'
EN = 'enrichissement'
# (fichier, clé, id_mod, id_cs0, nature, objet_math, traduction)
META = [
    # CS3-B — bornitude
    (A + 'B.tex', r'\paragraph{Statut algébrique de \((S)\).}', 'CS3-B-E01', 'CS0-017 ; CS0-013', EN + ' (portée algébrique)',
     '(S) ⇔ existence d\'un ε admissible (m₀>0) ; redondance de ε<√m₀/2', S),
    (A + 'B.tex', r'\section{Non-vacuité des conditions suffisantes}', 'CS3-B-E02', 'CS0-018 (A-CS-10)', EN + ' (proposition)',
     'prop:B-temoin-non-vacuite (λ=0 ; rien pour λ=2 ni B>0)', S),
    # CS3-D — solutions forcées (G11b)
    (A + 'D.tex', 'Solutions du système forcé et composition des expositions', 'CS3-D-E01', 'CS0-075 ; CS0-076 ; CS0-077 (A-CS-10)',
     EN + ' (proposition ; mentions)', 'prop:D-solutions-forcees ; composition des flots et des expositions ; ω₀ déterminé', S),
    # CS3-E — interfaces
    (A + 'E.tex', r'\paragraph{Transport dynamique local du seuil \(g_c^0\).}', 'CS3-E-E01', 'CS0-041',
     EN + ' (proposition)', 'prop:E-transport-dynamique-R1 ; transport spectral de Hopf', S),
    (A + 'E.tex', r'{prop:E-gK-premiers-passages}{}', 'CS3-E-E02', 'CS0-042 ; CS0-048 (A-CS-20)',
     EN + ' (proposition) ; remplacement de la note de portée provisoire', 'prop:E-gK-premiers-passages', S),
    (A + 'E.tex', r'{prop:E-existence-cycle-R2}{}', 'CS3-E-E03', 'CS0-043 ; CS0-048 (A-CS-06)',
     EN + ' (proposition)', 'prop:E-existence-cycle-R2 ; trois caractérisations de g_K', S),
    (A + 'E.tex', r'\subsection{Déterminant, critère de Schur--Jury et décroissance}', 'CS3-E-E04',
     'CS0-044 ; CS0-045 ; CS0-046 ; CS0-049 (A-CS-10)', EN + ' (propositions)',
     'prop:E-determinant-monodromie ; prop:E-decroissance-monodromie ; identité de bilan', S),
    (A + 'E.tex', r'le transport dynamique local du seuil \(g_c^0\) pour le receveur', 'CS3-E-E05',
     'CS0-041 à CS0-049 (A-CS-11)', 'bilan des résultats', 'résultats analytiques de E', S),
    (P2, r'Ce transport est quasi-statique. Pour le receveur couplé', 'CS3-E-E06', 'CS0-041', 'mention (livre II)',
     'transport dynamique de g_c (livre II)', S),
    (P2, r'{prop:t2-existence-cycle}', 'CS3-E-E07', 'CS0-043 ; CS0-042 (A-CS-06)', EN + ' (proposition, livre II)',
     'prop:t2-existence-cycle ; activité soutenue', S),
    (P2, 'ce qui ne suffit pas à établir la stabilité', 'CS3-E-E08', 'CS0-045 ; CS0-049', 'mention (livre II)',
     'det 𝓜 < 1 ; critère de Jury (livre II)', S),
    (P2, 'admet ainsi trois caractérisations démontrées', 'CS3-E-E09', 'CS0-048', 'mention (livre II)',
     'trois caractérisations de g_K (livre II)', S),
    # CS3-G — histoires
    (A + 'G.tex', r'\paragraph{Exemple : lecture du bassin sur la variété de repos.}', 'CS3-G-E01', 'CS0-079',
     EN + ' (exemple)', 'lecture du bassin sur la variété de repos (β>0)', S),
    (A + 'G.tex', "place de l'équivalence ancrée", 'CS3-G-E02', 'CS0-065', EN + ' (proposition ; mentions E2, E5)',
     'prop:G-ancree-maximalite', S),
    (A + 'G.tex', 'est antitone sous les mêmes', 'CS3-G-E03', 'CS0-066', 'mention', 'antitonie de ℓ', S),
    (A + 'G.tex', r'Proposition~\ref{prop:G-ancree-maximalite}', 'CS3-G-E04', 'CS0-065', 'tableau de portée',
     'niveau requis de prop:G-ancree-maximalite', S),
    (A + 'G.tex', "et la proposition qui situe l'équivalence ancrée", 'CS3-G-E05', 'CS0-065', 'tableau de portée',
     'conclusion du tableau de portée', S),
    # CS3-HK
    (A + 'H.tex', 'Seul compte le comportement de', 'CS3-HK-E01', 'CS0-094 (B-H2)', 'mention',
     'commutation unique sur les contenus atteints', S),
    (A + 'H.tex', r'\paragraph{Compression sous conditions structurelles.}', 'CS3-HK-E02', 'CS0-094 (A-CS-10)',
     EN + ' (proposition ; mention B-H1)', 'prop:H-compression-structurelle', S),
    (A + 'I.tex', "L'invariance alignée n'entraîne pas la suffisance", 'CS3-HK-E03', 'CS0-094', 'témoin',
     'invariance sans suffisance ((A2) sans (A3))', S),
    (A + 'I.tex', 'la constance locale de la lecture hors de', 'CS3-HK-E04', 'CS0-094 (I6(b))', 'mention',
     'cor:I-localisation-bascules (b)', S),
    (A + 'I.tex', 'Deux témoins élémentaires', 'CS3-HK-E05', 'CS0-094', 'témoins',
     'activité globale sans locale ; locale sans ponctuelle', S),
    (A + 'J.tex', 'Couture, frontière de réponse et transition', 'CS3-HK-E06', 'CS0-094', 'témoin',
     'couture sans transition', S),
    (P3, "elle n'est pas nécessaire à la compression elle-même", 'CS3-HK-E07', 'CS0-094', 'mention (livre III)',
     'prop:t3-compression-sous-critique', S),
    # CS3-L
    (A + 'L.tex', r'\section{Jauges admissibles, quotient métrique et cas limites}', 'CS3-L-E01', 'CS0-105 (A-CS-10)',
     EN + ' (section compacte)', 'prop:L-jauges-filtration', S),
    (A + 'L.tex', 'Seule une comparaison', 'CS3-L-E02', 'CS0-105', 'mentions',
     'monotonie en coût ; budgets non emboîtés ; critère d\'équivalence', S),
    # Table des énoncés
    (T, 'Ann. D.4', 'CS3-T-E01', '— (renumérotation)', 'table des énoncés', 'def:t2-appropriation (dépendance)', S),
    (T, 'prop:t2-existence-cycle', 'CS3-T-E02', 'CS0-043 ; CS0-124', 'table des énoncés', 'prop:t2-existence-cycle', S),
    (T, 'prop:B-temoin-non-vacuite', 'CS3-T-E03', 'CS0-018 ; CS0-124', 'table des énoncés', 'prop:B-temoin-non-vacuite', S),
    (T, 'prop:D-solutions-forcees', 'CS3-T-E04', 'CS0-075 ; CS0-124', 'table des énoncés', 'prop:D-solutions-forcees', S),
    (T, 'prop:E-transport-dynamique-R1', 'CS3-T-E05', 'CS0-041 ; CS0-042 ; CS0-043 ; CS0-048 ; CS0-124', 'table des énoncés',
     'prop:E-transport-dynamique-R1 ; prop:E-gK-premiers-passages ; prop:E-existence-cycle-R2', S),
    (T, 'prop:E-determinant-monodromie', 'CS3-T-E06', 'CS0-045 ; CS0-046 ; CS0-049 ; CS0-124', 'table des énoncés',
     'prop:E-determinant-monodromie ; prop:E-decroissance-monodromie', S),
    (T, 'prop:G-ancree-maximalite', 'CS3-T-E07', 'CS0-065 ; CS0-124', 'table des énoncés', 'prop:G-ancree-maximalite', S),
    (T, 'prop:H-compression-structurelle', 'CS3-T-E08', 'CS0-094 ; CS0-124', 'table des énoncés', 'prop:H-compression-structurelle', S),
    (T, 'prop:L-jauges-filtration', 'CS3-T-E09', 'CS0-105 ; CS0-124', 'table des énoncés', 'prop:L-jauges-filtration', S),
]


def lire_apres(path):
    if CIBLE:
        return git_show(path, CIBLE)
    with open(path, encoding='utf-8') as fh:
        return fh.read().splitlines()


def main():
    cmd = ['git', 'diff', '--name-only', BASE] + ([CIBLE] if CIBLE else []) + ['--', 'Volume_I']
    files = [f for f in subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.split()
             if '/_EN_/' not in f]
    rows, used, err = [], set(), []
    for f in files:
        a, b = git_show(f, BASE), lire_apres(f)
        gap = 0 if f.endswith('TABLE_ENONCES.tex') else GAP
        for i1, i2, j1, j2 in clusters(a, b, gap):
            avant, apres = '\n'.join(a[i1:i2]), '\n'.join(b[j1:j2])
            label = label_before(b, j1)
            hits = [m for m in META if m[0] == f and cle_ok(m[1], avant, apres, label)]
            if not hits:
                err.append('bloc non couvert : %s l. %d-%d' % (f, j1 + 1, j2))
                continue
            used.update(m[2] for m in hits)
            if f.endswith('TABLE_ENONCES.tex'):
                refs = re.findall(r'\\ref\{([^}]*)\}', apres)
                label = ' ; '.join(refs) if refs else label
            rows.append(dict(
                id_mod=' + '.join(m[2] for m in hits), id_cs0=' ; '.join(dict.fromkeys(m[3] for m in hits)),
                fichier_FR=f, label=label,
                lignes_avant='%d-%d' % (i1 + 1, i2) if i2 > i1 else 'insertion après %d' % i1,
                lignes_apres='%d-%d' % (j1 + 1, j2) if j2 > j1 else 'suppression avant %d' % (j1 + 1),
                nature=' ; '.join(dict.fromkeys(m[4] for m in hits)), texte_avant=avant, texte_apres=apres,
                objet_math=' ; '.join(dict.fromkeys(m[5] for m in hits)),
                site_EN='%s, label %s' % (f.replace('Volume_I/', 'Volume_I/_EN_/'), label),
                traduction_requise=' ; '.join(dict.fromkeys(m[6] for m in hits)),
                commit_FR=COMMIT_FR, etat_EN='à faire'))
    for m in META:
        if m[2] not in used:
            err.append('clé sans bloc : %s (%s)' % (m[2], str(m[1])[:50]))
    if err:
        print('\n'.join(err))
        sys.exit(1)
    with open(OUT, encoding='utf-8', newline='') as fh:
        anciens = [r for r in csv.DictReader(fh) if not r['id_mod'].startswith('CS3-')]
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=CHAMPS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(anciens + rows)
    print('lignes CS3 : %d ; lignes conservées : %d ; fichiers : %d ; entrées META : %d'
          % (len(rows), len(anciens), len(files), len(META)))


if __name__ == '__main__':
    main()
