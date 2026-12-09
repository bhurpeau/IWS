#!/usr/bin/env python3
"""CS5 — génération des lignes CS5 de audits/CS/JOURNAL_FR.csv.

Même méthode que CS1 à CS3 (fonctions de audits/CS/CS1/scripts/journal_cs1.py réutilisées sans
modification) : extraits avant/après tirés mécaniquement du différentiel entre BASE (fin de CS3) et
l'état CS5, blocs voisins regroupés, métadonnées attribuées par clés textuelles. Le script échoue si
un bloc n'est couvert par aucune clé ou si une clé ne couvre aucun bloc.

Tant que CS5 n'est pas validé et commité, CIBLE vaut None : l'état « après » est lu dans l'arbre de
travail et commit_FR vaut « à renseigner ». Les lignes antérieures (CS1 à CS3) sont conservées telles
quelles ; seules les lignes CS5-* sont remplacées.
Usage (racine du dépôt IWS) : python3 -I audits/CS/CS5/scripts/journal_cs5.py
"""
import csv
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'CS1', 'scripts'))
from journal_cs1 import CHAMPS, clusters, cle_ok, git_show, label_before  # noqa: E402

BASE = '96cbbaf'   # fin de CS3 (commit documentaire ; Volume_I identique à 6edb895)
CIBLE = None        # commit CS5 (à fixer par un commit documentaire ultérieur)
COMMIT_FR = CIBLE or 'à renseigner'
OUT = 'audits/CS/JOURNAL_FR.csv'
GAP = 10

A = 'Volume_I/Annexes/IWS_ANNEXE_'
P2, P3 = 'Volume_I/IWS_PART_II.tex', 'Volume_I/IWS_PART_III.tex'
T = 'Volume_I/TABLE_ENONCES.tex'
S = 'scientifique'
EN = 'enrichissement'
# (fichier, clé, id_mod, id_cs0, nature, objet_math, traduction)
P1 = 'Volume_I/IWS_PART_I.tex'
F = A + 'F.tex'
NUM = 'articulation numérique'
META = [
    # CS5-B — bornitude
    (P1, r"à un facteur d'environ \(1{,}027\)", 'CS5-B-N01', 'CS0-020', NUM + ' (précision de valeur)',
     '« quelques pourcents » remplacé par le facteur 1,027 de l\'Annexe B (≈ 3 %) ; aucune valeur modifiée', S),
    # CS5-D — branche résistante (complément du résultat local, A-CS-05), statut de Hopf
    (F, 'La continuation\nnumérique complète ce résultat local', 'CS5-D-N01', 'CS0-121 (A-CS-05)', NUM + ' (statut)',
     'continuation numérique comme complément de prop:D-bifurcation-transcritique', S),
    (F, "C'est la valeur du balayage historique où la plus grande partie réelle", 'CS5-D-N02', 'CS0-121',
     NUM + ' (statut)', 'g_H localisé sur le balayage ; condition spectrale seule démontrée ; transversalité et '
     'pulsation numériques ; coefficient de Lyapunov non calculé', S),
    # CS5-E — interface R2 dans F (sites reportés par CS2)
    (F, "Le calcul s'appuie sur un résultat démontré", 'CS5-E-N01', 'CS0-043 ; CS0-033 (PD-E-Δ) ; CS0-035 (PD-E-𝓜)',
     NUM + ' (statut ; reformulation)', 'existence analytique du cycle ; unicité non établie ; attractivité constatée '
     'numériquement ; « une solution positive », celle retenue par le calcul', S),
    (F, 'Elle est démontrée sur tout cycle admissible', 'CS5-E-N02', 'CS0-122 (θ̄)', NUM + ' (statut)',
     'formule de θ̄ démontrée (prop:E-trace-moyenne-R2) ; la prédiction est évaluée sur le cycle calculé', S),
    (F, "L'indice \\(g\\) désigne le cycle retenu", 'CS5-E-N03',
     'CS0-035 (PD-E-𝓜) ; CS0-039 (PR-E-stab) ; CS0-038 (PR-E-gF) ; CS0-054 (O-E-franch) ; CS0-046',
     NUM + ' (statut ; contrôles analytiques)', 'M_g relatif au cycle retenu ; repos périodique ≠ cycle ; identités '
     'det/Jury comme contrôles de cohérence', S),
    (F, 'Le protocole de référence du calcul est le suivant', 'CS5-E-N09', 'CS0-038 (PR-E-gF) ; CS0-054 (O-E-franch) ; CS0-046 ; A-CS-28',
     NUM + ' (protocole ; valeur)', 'A-CS-28 : protocole de référence P4 (r_V = 0,5, w = 0,98006, cycle par l\'équation '
     'de E, M = R_V Φ(Δ), RK4) ; g_F 0,0763 → ≃ 0,0753 (0,07526, proximité de la limite d\'arrondi signalée)', S),
    (F, "Le rayon spectral calculé n'est pas monotone", 'CS5-E-N16', 'CS0-054 (O-E-franch) ; A-CS-29',
     NUM + ' (statut)', 'A-CS-29 : franchissement détecté sur la grille CS5b (pas 5·10⁻⁴), encadrement '
     '[0,07480 ; 0,07530], multiplicateur critique +1 réel ; ni unicité ni stabilité/instabilité générale ; '
     'non-monotonie numérique du rayon spectral, non certifiée ; contrôles det/Jury', S),
    (F, 'est un changement de\nvariable exact', 'CS5-E-N04', 'CS0-058 (HP-E-22)', NUM + ' (précision)',
     'θ_ign = τ_ign/√2 exact ; seule la moyenne est approchée', S),
    (F, 'pour la stabilité linéaire du repos périodique réduit porté par le', 'CS5-E-N05', 'CS0-039 ; CS0-048',
     NUM + ' (statut)', 'g_F : repos périodique ; g_K : formule close et trois caractérisations démontrées', S),
    (F, 'La hiérarchie observée est', 'CS5-E-N06', 'CS0-040 (PR-E-hier) ; CS0-056 (O-E-ordre)', NUM + ' (statut)',
     'chaîne des seuils marquée [NUM] ; ordre analytique ouvert', S),
    (F, 'ainsi que, pour la monodromie, de la forme exacte de', 'CS5-E-N07', 'CS0-045 ; CS0-046', NUM + ' (protocole)',
     'tests recommandés : identité du déterminant, critère de Jury, convention R_V', S),
    (F, r"\subsection{Cycle de l'interface et repos périodique}", 'CS5-E-N08', 'CS0-054 ; CS0-056 (A-CS-11)',
     NUM + ' (questions ouvertes)', 'questions ouvertes de F harmonisées avec les [OUVERT] de E', S),
    # CS5a — AN-5 : borne historique « < 0,5 % » qualifiée (données brutes non retrouvées)
    (A + 'D.tex', 'Le compte rendu historique de ce calcul indique un écart relatif', 'CS5-D-N03', 'CS5 AN-5',
     NUM + ' (provenance)', 'borne < 0,5 % attribuée au compte rendu historique ; non vérifiable sur les valeurs '
     'arrondies ; ni vérifiée ni infirmée', S),
    (F, 'Le compte rendu historique de ce calcul indique un écart relatif', 'CS5-D-N04', 'CS5 AN-5',
     NUM + ' (provenance)', 'idem pour le tableau T* de F', S),
    (P2, 'Le compte rendu historique de ce calcul indique un écart inférieur', 'CS5-D-N05', 'CS5 AN-5',
     NUM + ' (provenance)', 'idem pour le livre II', S),
    # CS5a — AN-6 : « un seul franchissement observé » sans source (aucun balayage retrouvé)
    (A + 'E.tex', 'est calculée selon un protocole de référence déclaré', 'CS5-E-N10', 'CS0-038 (PR-E-gF) ; CS5 AN-6 ; A-CS-29',
     NUM + ' (protocole ; statut)', '« un seul franchissement observé » (sans source) remplacé par le constat de la '
     'grille CS5b sous P4 ; existence seulement numérique ; unicité, localisation analytique, monotonie non établies', S),
    (A + 'E.tex', 'signifie que le couplage dépasse la valeur numérique', 'CS5-E-N11',
     'CS0-039 (PR-E-stab) ; CS0-038 ; CS5 AN-6 ; A-CS-29', NUM + ' (statut)', 'g > g_F : μ > 1 aux points de la '
     'grille seulement ; aucune instabilité générale ; unicité, absence d\'autres franchissements, monotonie non établies', S),
    (P2, 'Cette valeur est calculée selon le protocole de référence de', 'CS5-E-N12', 'CS0-038 (PR-E-gF) ; CS5 AN-6 ; A-CS-28 ; A-CS-29',
     NUM + ' (protocole ; valeur ; statut)', 'livre II : g_F 0,0763 → ≃ 0,0753 (P4) ; franchissement sur grille, +1 ; '
     'pas de monotonie ; valeur historique reproduite (r_V = 1)', S),
    (A + 'E.tex', 'La valeur historique \\(0{,}0763\\), reproduite, correspond', 'CS5-E-N17', 'CS0-038 (PR-E-gF) ; A-CS-28',
     NUM + ' (valeur ; provenance)', 'E : g_F 0,0763 → ≃ 0,0753 (P4) ; renvoi à la note de provenance de F', S),
    (A + 'E.tex', 'grille examinée dans cet intervalle', 'CS5-E-N18', 'CS0-039 (PR-E-stab) ; A-CS-29',
     NUM + ' (statut)', 'g_K < g < g_F : stabilité aux seuls points de la grille', S),
    (A + 'E.tex', "La séparation des temps n'en donne qu'une justification", 'CS5-E-N19', 'CS0-058 (HP-E-22) ; A-CS-30 ; § 6',
     NUM + ' (valeur ; justification)', 'A-CS-30 / § 6 : écart 0,4 % → ≈ +1 % (P4) ; Δ(g_F) ≃ 4,54 au lieu de « 3 à 4 » ; '
     'βΔ ≃ 0,55 ; justification heuristique, aucune borne analytique', S),
    (A + 'E.tex', ('0{,}0753', 'annexe-r2-hierarchie'), 'CS5-E-N20', 'CS0-040 (PR-E-hier) ; A-CS-28',
     NUM + ' (valeur)', 'tableau des quatre seuils : g_F ≃ 0,0753', S),
    (A + 'E.tex', "proviennent d'expériences historiques qui n'ont pas été recalculées", 'CS5-E-N29',
     'CS0-040 (PR-E-hier) ; CS0-056 ; A-CS-28', NUM + ' (valeur ; protocole)',
     'g_F^qs ≃ 0,0760 (P4) ; g_app et g_H historiques, non recalculés sous P4 : chaîne inter-protocoles', S),
    (A + 'E.tex', 'g_F\\simeq0{,}0753,\n\\]', 'CS5-E-N21', 'CS0-038 ; A-CS-28', NUM + ' (valeur)',
     'liste des valeurs complétées numériquement : g_F ≃ 0,0753', S),
    (A + 'E.tex', 'localisée sur une grille finie', 'CS5-E-N22', 'CS0-054 (O-E-franch) ; A-CS-29', NUM + ' (valeur ; statut)',
     'question ouverte du franchissement : g_F ≃ 0,0753 localisée sur une grille finie', S),
    (P2, "L'écart est d'environ \\(1\\,\\%\\)", 'CS5-E-N23', 'CS0-058 ; A-CS-30 ; § 6', NUM + ' (valeur ; justification)',
     'livre II : écart quasi-statique ≈ 1 % (surestimation) ; période ≈ 4,5 non petite devant 1/β ; heuristique', S),
    (P2, '\\(g_F\\) & 0,0753 &', 'CS5-E-N24', 'CS0-040 ; A-CS-28', NUM + ' (valeur)', 'tableau des seuils R2 : 0,0753', S),
    (P2, "issues d'expériences historiques qui n'ont pas été recalculées", 'CS5-E-N25', 'CS0-040 (PR-E-hier) ; A-CS-28',
     NUM + ' (protocole)', 'chaîne des seuils : protocoles différents (g_app, g_H historiques)', S),
    (F, "La séparation des temps ne fournit donc qu'une", 'CS5-E-N26', 'CS0-058 (HP-E-22) ; A-CS-30 ; § 6',
     NUM + ' (valeur ; justification)', 'F : g_F^qs évalué sous P4 (indépendant de r_V) ; écart ≈ +1 % ; Δ(g_F) ≃ 4,54, '
     'βΔ ≃ 0,55, trace de 0,198 à 0,342 de part et d\'autre de θ_ign ; justification heuristique et partielle', S),
    (F, r'\paragraph{Remarque méthodologique.}', 'CS5-E-N27', 'CS5 AN-2 ; A-CS-31', NUM + ' (méthode)',
     'A-CS-31 : biais de la période simulée (1,1 à 5,7·10⁻³ au pas 0,002 ; 1,7·10⁻³ → 7·10⁻⁴ → 2·10⁻⁴ à g = 0,0763) ; '
     'non universel', S),
    (F, 'recalculées sous le protocole de référence de \\(g_F\\).', 'CS5-E-N28', 'CS0-040 ; CS0-056 ; A-CS-28',
     NUM + ' (protocole)', 'F : hiérarchie, g_F ≃ 0,0753 et protocoles différents', S),
    # CS5a — notes de provenance autorisées (P-AN1 à P-AN4)
    (F, r'\paragraph{Note de provenance.}', 'CS5-E-N13', 'CS5 AN-1 (P-AN1) ; A-CS-28',
     NUM + ' (provenance)', 'valeur historique 0,0763 reproduite (script historique : Euler, w = tanh(2,2959), sans R_V, '
     'soit r_V = 1) ; ne correspond pas au reset déclaré, pas une erreur de calcul ; décomposition reset/w/méthode ; '
     'accord historique 0,4 % limité à r_V = 1', S),
    (F, "Dans le script historique, la période n'est pas obtenue en", 'CS5-E-N14', 'CS5 AN-2 (P-AN2) ; A-CS-28',
     NUM + ' (provenance ; méthode)', 'méthode historique de la période (Euler, dt = 0,002, 400 u.t., moyenne de 7 '
     'intervalles) ; protocole de référence : résolution de l\'équation, une racine encadrée par g examiné', S),
    (F, "Cette mesure n'est pas archivée dans le dépôt de", 'CS5-E-N15', 'CS5 AN-3 (P-AN3)', NUM + ' (provenance)',
     'deux valeurs de w (0,98006 déclarée ; tanh(2,2959) des scripts) et leur origine ; effet sur la 5ᵉ décimale '
     'de g_K', S),
    (F, 'racine de la condition spectrale, recalculée de façon déterministe aux', 'CS5-D-N06', 'CS5 AN-4 (P-AN4)',
     NUM + ' (provenance)', 'g_H = 0,1285 conservé comme point du balayage historique ; racine recalculée 0,12856 '
     'distinguée ; pas de bifurcation de Hopf établie', S),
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
        anciens = [r for r in csv.DictReader(fh) if not r['id_mod'].startswith('CS5-')]
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=CHAMPS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(anciens + rows)
    print('lignes CS5 : %d ; lignes conservées : %d ; fichiers : %d ; entrées META : %d'
          % (len(rows), len(anciens), len(files), len(META)))


if __name__ == '__main__':
    main()
