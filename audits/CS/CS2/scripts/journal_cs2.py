#!/usr/bin/env python3
"""CS2 — génération des lignes CS2 de audits/CS/JOURNAL_FR.csv.

Même méthode que CS1 (audits/CS/CS1/scripts/journal_cs1.py, dont les fonctions sont réutilisées
sans modification) : extraits avant/après tirés mécaniquement du différentiel entre la référence
BASE (fin de CS1) et l'état CS2, blocs voisins regroupés, métadonnées attribuées par clés
textuelles. Le script échoue si un bloc n'est couvert par aucune clé ou si une clé ne couvre
aucun bloc.

Tant que CS2 n'est pas validé et commité, CIBLE vaut None : l'état « après » est lu dans l'arbre
de travail et commit_FR vaut « à renseigner ». Après validation, CIBLE et COMMIT_FR seront fixés
dans un commit documentaire ultérieur (le commit CS2 ne contient pas son propre SHA).

Les lignes CS1 du journal sont conservées telles quelles ; seules les lignes CS2-* sont
remplacées. Usage (depuis la racine du dépôt IWS) : python3 -I audits/CS/CS2/scripts/journal_cs2.py
"""
import csv
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'CS1', 'scripts'))
from journal_cs1 import CHAMPS, clusters, cle_ok, git_show, label_before  # noqa: E402

BASE = '67b69bf'   # fin de CS1 (commit documentaire ; Volume_I identique à 3580b46)
CIBLE = 'c744e805e03a0216bed5469d75ba38435f803103'   # commit CS2 (commit documentaire ultérieur)
COMMIT_FR = CIBLE or 'à renseigner'
OUT = 'audits/CS/JOURNAL_FR.csv'
GAP = 10

A = 'Volume_I/Annexes/IWS_ANNEXE_'
P1, P2 = 'Volume_I/IWS_PART_I.tex', 'Volume_I/IWS_PART_II.tex'
T, M = 'Volume_I/TABLE_ENONCES.tex', 'Volume_I/main.tex'
S = 'scientifique'
# (fichier, clé, id_mod, id_cs0, nature, objet_math, traduction)
META = [
    # Lot A — sémantique d'exécution
    (A + 'A.tex', r'On appelle ici \emph{exécution hybride}', 'CS2-A-E01', 'CS0-021 ; CS0-022', 'définition',
     'exécution hybride de Carathéodory ; condition initiale admissible', S),
    # Lot B — bornitude
    (A + 'B.tex', 'vaut pour toute valeur de la trace', 'CS2-B-E01', 'CS0-012', 'précision',
     'encadrement m_0 I ⪯ M ⪯ I', S),
    (A + 'B.tex', 'réalise les deux hypothèses initiales', 'CS2-B-E02', 'CS0-012', 'hypothèse (explicitation)',
     'hypothèses initiales de trace ; propagation', S),
    (A + 'B.tex', 'on a donc, sans division', 'CS2-B-E03', 'CS0-009', 'précision définitionnelle',
     'temps de séjour ; ν(K) ; δ(K) défini si ν>0', S),
    (A + 'B.tex', "l'instant initial étant pris égal à", 'CS2-B-E04', 'CS0-009', 'précision (démonstration)',
     'fenêtre T ; W_n', S),
    (A + 'B.tex', r'fois sur cette portion, de durée inférieure à \(T\)', 'CS2-B-E05', 'CS0-009',
     'précision (démonstration)', 'argument de fenêtre', S),
    (A + 'B.tex', r'On distingue deux cas.', 'CS2-B-E06', 'CS0-009 (A-CS-18)', 'précision',
     'cas ν=0 ; (Z_R^♯) comme choix T=δ', S),
    (A + 'B.tex', "Supposons les hypothèses de l'Annexe~A", 'CS2-B-E07', 'CS0-010 ; CS0-009', 'énoncé (cadre)',
     'prop:B-bornitude-conditionnelle (forme à fenêtre ; points (t,j))', S),
    (A + 'B.tex', 'sous sa forme à fenêtre lorsque', 'CS2-B-E08', 'CS0-009', 'limite', 'bilan de l\'annexe B', S),
    # Lot C
    (A + 'C.tex', 'Titre courant abrégé', 'CS2-C-E01', '— (typographie CS2)', 'typographie',
     'titres courants des sections C.7 et C.12', 'aucune (typographie)'),
    (A + 'C.tex', r'énoncé \emph{à trace gelée}', 'CS2-C-E02', 'CS0-023', 'portée', 'τ_ign (trace gelée)', S),
    # Lot D
    (A + 'D.tex', r'et les conditions de friction \(\gamma_0>0\)', 'CS2-D-E01', 'CS0-025', 'hypothèses ; portée',
     'prop:D-bifurcation-transcritique', S),
    (A + 'D.tex', 'couplés symétriquement par la', 'CS2-D-E02', 'CS0-029', 'définition (explicitation)',
     'modèle à deux copies (couplage mutuel)', S),
    (A + 'D.tex', 'condition spectrale de Hopf', 'CS2-D-E03', 'CS0-027', 'statut', 'résumé des statuts de D', S),
    (A + 'D.tex', 'au sens complet (transversalité', 'CS2-D-E04', 'CS0-027', 'limite', 'limites de D (Hopf)', S),
    (A + 'D.tex', 'spectrale de Hopf établi numériquement', 'CS2-D-E05', 'CS0-027', 'statut',
     'limites de D (encadré)', S),
    (A + 'D.tex', "La notion d'attracteur autonome y reste une hypothèse", 'CS2-D-E06', 'CS0-030 ; CS0-081',
     'portée', 'def:D-appropriation', S),
    # Lot E
    (A + 'E.tex', 'R1 transporte le seuil quasi-statique', 'CS2-E-E01', 'CS0-036', 'précision',
     'prop:E-transport-seuil-R1', S),
    (A + 'E.tex', "d'hystérésis propre de l'interface : l'unicité", 'CS2-E-E02', 'CS0-037', 'portée',
     'absence d\'hystérésis (R1)', S),
    (A + 'E.tex', r'Le temps de premier passage \(\Delta\in(0,\infty]\)', 'CS2-E-E03', 'CS0-033',
     'précision définitionnelle', 'temps de premier passage Δ', S),
    (A + 'E.tex', r'\paragraph{Domaine de la caractérisation.}', 'CS2-E-E04', 'CS0-032',
     'précision définitionnelle', 'domaine de g_K ; activité soutenue', S),
    (A + 'E.tex', "jusqu'au prochain événement est le temps de", 'CS2-E-E05', 'CS0-033', 'précision définitionnelle',
     'application de retour de χ (Δ_n)', S),
    (A + 'E.tex', 'Cette relation, définie aux charges', 'CS2-E-E06', 'CS0-033', 'précision définitionnelle',
     'domaine de R_g', S),
    (A + 'E.tex', "Plusieurs solutions de l'équation de période", 'CS2-E-E07',
     'CS0-035 ; CS0-039 ; CS0-051 ; CS0-052', 'terminologie ; limite', 'cycle de l\'interface ; repos périodique', S),
    (A + 'E.tex', "Sur tout cycle admissible de l'interface de R2", 'CS2-E-E08', 'CS0-035 ; CS0-039 (A-CS-19)', 'énoncé (formulation)',
     'prop:E-trace-moyenne-R2', S),
    (A + 'E.tex', "Le long d'un cycle de l'interface fixé", 'CS2-E-E09', 'CS0-035', 'précision',
     'linéarisation sur le cycle', S),
    (A + 'E.tex', 'la période du cycle choisi', 'CS2-E-E10', 'CS0-035', 'précision', 'période de A_g', S),
    (A + 'E.tex', r"L'indice \(g\) est une abréviation", 'CS2-E-E11', 'CS0-035', 'précision définitionnelle',
     'monodromie 𝓜_g = 𝓜(Δ, χ*⁻(Δ))', S),
    (A + 'E.tex', 'seul franchissement du cercle unité a été observé. Cette observation', 'CS2-E-E12', 'CS0-038',
     'statut numérique', 'franchissement spectral (g_F)', S),
    (A + 'E.tex', 'est une hypothèse de modèle, non un théorème', 'CS2-E-E13', 'CS0-034', 'hypothèse de modèle',
     'réduction triangulaire ; modèle linéaire impulsif', S),
    (A + 'E.tex', 'et la comparaison numérique donne', 'CS2-E-E14', 'CS0-040 ; CS0-039', 'statut numérique ; terminologie',
     'g_K < g_F ; repos périodique', S),
    (A + 'E.tex', 'Cette identité est un changement de variable exact', 'CS2-E-E15', 'CS0-058', 'précision',
     'θ_ign = τ_ign/√2 ; g_F^qs', S),
    (A + 'E.tex', 'signifie, au-delà du franchissement observé numériquement', 'CS2-E-E16', 'CS0-039 ; CS0-038',
     'terminologie', 'perte de stabilité du repos périodique', S),
    (A + 'E.tex', 'la dernière inégalité ayant un sens si ce seuil existe', 'CS2-E-E17', 'CS0-040 ; CS0-056',
     'statut numérique', 'hiérarchie des quatre seuils', S),
    (A + 'E.tex', r'\subsection{Questions ouvertes}', 'CS2-E-E18',
     'CS0-051 ; CS0-052 ; CS0-053 ; CS0-054 ; CS0-055 ; CS0-056 (A-CS-11)', 'limite / questions ouvertes',
     'limites de E ([OUVERT])', S),
    (A + 'E.tex', r'\paragraph{Note de portée provisoire.}', 'CS2-E-E30', 'CS0-032 ; CS0-042 ; CS0-043 (A-CS-20)',
     'note de portée', 'activité soutenue ; existence du cycle (résultats formalisés)', S),
    (A + 'E.tex', 'il est globalement attractif, toute solution y convergeant', 'CS2-E-E31', 'CS0-037 (A-CS-24)',
     'précision', 'équilibre q_∞(g) (R1)', S),
    (A + 'E.tex', 'globalement attractif, vers lequel', 'CS2-E-E32', 'CS0-037 (A-CS-24)', 'précision',
     'absence d\'hystérésis (R1)', S),
    (A + 'E.tex', 'Pour toute valeur initiale', 'CS2-E-E33', 'CS0-047 (A-CS-23)', 'hypothèses (explicitation)',
     'intégrale de l\'excès (E-E-int)', S),
    # Lot G
    (A + 'G.tex', "Un épisode actif d'intensité nulle est une lettre", 'CS2-G-E01', 'CS0-082', 'précision',
     'C13 : épisode d\'intensité nulle', S),
    (A + 'G.tex', 'représentation segmentée, épisode par épisode', 'CS2-G-E02', 'CS0-082', 'précision',
     'C14 : exécution segmentée', S),
    (A + 'G.tex', 'est déclaré pour chaque lecture', 'CS2-G-E03', 'CS0-080', 'précision',
     'C9 : régime terminal déclaré (O2′)', S),
    # CS2-G-E04 non attribué : la phrase D3 de G (« Le verdict d'appropriation du Tome~II compare… »)
    # est antérieure à CS2 (G0, site L5-E07) ; elle n'est que le contexte du bloc CS2-G-E05.
    (A + 'G.tex', 'Seules les deux premières sont établies en général', 'CS2-G-E05', 'CS0-081 ; CS0-030', 'portée',
     'C10–C12 : lecture binaire terminale', S),
    (A + 'G.tex', "par exemple, par le budget des histoires d'au plus un épisode", 'CS2-G-E06', 'CS0-071', 'précision',
     'C7 : condition suffisante de transport', S),
    (A + 'G.tex', 'Cette indépendance directe est une propriété à classe fixée', 'CS2-G-E07', 'CS0-069', 'précision',
     'C3–C4 : prop:G-c-independance-quotient', S),
    (A + 'G.tex', "L'infimum n'est pas nécessairement atteint", 'CS2-G-E08', 'CS0-070', 'précision',
     'C5 : longueur de séparation ℓ', S),
    (A + 'G.tex', "L'inclusion n'est pas stricte en général", 'CS2-G-E09', 'CS0-071', 'précision',
     'C8 : monotonie', S),
    (A + 'G.tex', "de la seule inclusion des relations d'équivalence", 'CS2-G-E10', 'CS0-067', 'précision',
     'C1 : système inverse', S),
    (A + 'G.tex', 'Quatre objets doivent être distingués', 'CS2-G-E11', 'CS0-068', 'précision',
     'C2 : quatre objets ; « limite idéale » interprétative', S),
    (A + 'G.tex', 'La suffisance qualifie le résumé relativement au niveau', 'CS2-G-E12', 'CS0-071', 'précision',
     'C6 : suffisance relative', S),
    (A + 'G.tex', 'quotient plus fin ou égal', 'CS2-G-E13', 'CS0-071', 'précision', 'conclusion de G', S),
    (A + 'G.tex', 'Ce cadre est abstrait', 'CS2-G-E14', 'CS0-098 ; CS0-097 ; CS0-099', 'limite / obligation',
     'obligations du cadre abstrait', S),
    # Lot H
    (A + 'H.tex', 'fixées à la référence', 'CS2-H-E01', 'CS0-089', 'précision définitionnelle', 'PD-H1 : Ω', S),
    (A + 'H.tex', "L'attracteur de référence de ce verdict est fixé par le protocole", 'CS2-H-E02', 'CS0-073',
     'précision', 'D3 (H)', S),
    (A + 'H.tex', r'\paragraph{Instanciation.}', 'CS2-H-E03', 'CS0-097', 'limite / obligation', 'OI-H', S),
    # Lot I
    (A + 'I.tex', "La factorisation elle-même n'utilise que", 'CS2-I-E01', 'CS0-092', 'précision', 'PR-I1', S),
    (A + 'I.tex', "unique sur l'ensemble des résumés effectivement atteints", 'CS2-I-E02', 'CS0-089', 'énoncé (précision)',
     'PD-I2 : prop:I-etat-lent-aligne', S),
    (A + 'I.tex', "L'unicité sur l'ensemble des", 'CS2-I-E03', 'CS0-089', 'précision (démonstration)', 'PD-I2', S),
    (A + 'I.tex', "Pour cette lecture binaire, l'attracteur de référence du verdict est", 'CS2-I-E04', 'CS0-073 (A-CS-16)',
     'précision', 'D3 (I)', S),
    (A + 'I.tex', 'si et seulement si chaque point de cette intersection est adhérent', 'CS2-I-E05', 'CS0-092',
     'précision', 'PR-I3 : cor:I-localisation-bascules', S),
    (A + 'I.tex', "par l'identité de transport", 'CS2-I-E06', 'CS0-072', 'terminologie', 'D2 (I)', S),
    (A + 'I.tex', r'\paragraph{Instanciation.}', 'CS2-I-E07', 'CS0-097', 'limite / obligation', 'OI-I', S),
    # Lot J
    (A + 'J.tex', "Il est exactement l'ensemble des points où la signature", 'CS2-J-E01', 'CS0-092', 'précision',
     'PR-J-K : K_κ', S),
    (A + 'J.tex', r'ce que la définition \eqref{eq:annexe-J-K} assure', 'CS2-J-E02', 'CS0-092', 'précision',
     'PR-J-K : hypothèse 2', S),
    (A + 'J.tex', "cette régularité n'est pas utilisée", 'CS2-J-E03', 'CS0-092', 'précision', 'PR-J3', S),
    (A + 'J.tex', 'Une bascule effective est en particulier un point de bascule', 'CS2-J-E04', 'CS0-090',
     'précision définitionnelle', 'PD-J-switch ; PD-J-mixte', S),
    (A + 'J.tex', "c'est-à-dire l'identité de transport", 'CS2-J-E05', 'CS0-072', 'terminologie', 'D2 (J)', S),
    (A + 'J.tex', r'\paragraph{Instanciation.}', 'CS2-J-E06', 'CS0-097', 'limite / obligation', 'OI-J', S),
    # Lot K
    (A + 'K.tex', "Le choix canonique de l'identification des états", 'CS2-K-E01', 'CS0-096', 'limite / obligation',
     'OI-K2', S),
    (A + 'K.tex', "La correspondance des exécutions utilisée ici n'est pas une comparaison", 'CS2-K-E02', 'CS0-093',
     'précision', 'PR-K-comp', S),
    (A + 'K.tex', 'En revanche, sous la conclusion du Lemme', 'CS2-K-E03', 'CS0-093', 'statut (conditionnel)',
     'PR-K-exp : détection', S),
    (A + 'K.tex', 'restreinte à la classe commune', 'CS2-K-E04', 'CS0-093', 'statut (conditionnel)',
     'PR-K-exp : cor:K-horloge-ontologie (ii)', S),
    (A + 'K.tex', r"La proposition établit l'insuffisance de $\pi_4$", 'CS2-K-E05', 'CS0-093', 'portée', 'PR-K6', S),
    (A + 'K.tex', 'les deux présentations du Théorème', 'CS2-K-E06', 'CS0-091', 'énoncé (conditionnel)',
     'PD-K7 : cor:K-invariance-frontiere', S),
    # Lot L
    (A + 'L.tex', 'canonique relativement aux données déclarées', 'CS2-L-E01', 'CS0-104', 'terminologie',
     'PR-L-can (objet)', S),
    (A + 'L.tex', 'Une autre jauge strictement décroissante', 'CS2-L-E02', 'CS0-104', 'précision',
     'PR-L-can (jauge)', S),
    (A + 'L.tex', "l'hypothèse (O3) de", 'CS2-L-E03', 'CS0-103', 'précision', 'PR-L-mon', S),
    (A + 'L.tex', "l'application induite est une injection", 'CS2-L-E04', 'CS0-102', 'précision',
     'PR-L-K : cor:L-invariance-rebapteme', S),
    (A + 'L.tex', "construit pour l'illustration", 'CS2-L-E05', 'CS0-101 (A-CS-07)', 'précision', 'PD-L-ex', S),
    (A + 'L.tex', "témoin d'existence autonome", 'CS2-L-E06', 'CS0-101 (A-CS-07)', 'précision', 'PD-L-ex (Toy.R3)', S),
    (A + 'L.tex', 'opérations doivent être distinguées', 'CS2-L-E07', 'CS0-103', 'précision', 'PR-L-c', S),
    (A + 'L.tex', "critère de non-séparation déclaré est une relation d'équivalence", 'CS2-L-E08', 'CS0-103',
     'précision', 'PR-L-stoch', S),
    (A + 'L.tex', "relativement à la classe d'histoires admissibles", 'CS2-L-E09', 'CS0-104', 'terminologie',
     'PR-L-can (conclusion)', S),
    (M, 'infimum des complexités des histoires', 'CS2-L-E10', 'CS0-104', 'terminologie',
     'introduction : profondeur de séparabilité', S),
    # Livre I
    (P1, 'Lorsque le dénominateur est nul, aucun nœud ne saute', 'CS2-B-E09', 'CS0-009', 'précision (démonstration)',
     'argument de fenêtre (livre I)', S),
    (P1, 'ou sous la forme à fenêtre de cette condition', 'CS2-B-E10', 'CS0-009 ; CS0-010', 'énoncé (cadre)',
     'prop:t1-bornitude-conditionnelle', S),
    # Livre II
    (P2, "la structure locale des équilibres et de l'échange de stabilité", 'CS2-D-E07', 'CS0-025', 'portée',
     'transcritique (livre II)', S),
    (P2, 'Seule cette signature est démontrée analytiquement', 'CS2-D-E08', 'CS0-027', 'statut', 'Hopf (livre II)', S),
    (P2, "La notion d'attracteur autonome reste ici une hypothèse", 'CS2-D-E09', 'CS0-030 ; CS0-081', 'portée',
     'def:t2-appropriation', S),
    (P2, 'reste strictement sous', 'CS2-E-E19', 'CS0-036', 'précision', 'transport des seuils (livre II)', S),
    (P2, "d'hystérésis propre de l'interface en régime stationnaire", 'CS2-E-E20', 'CS0-037', 'portée',
     'hystérésis (livre II)', S),
    (P2, 'attractif dans les simulations', 'CS2-E-E21', 'CS0-039 ; CS0-051 ; CS0-052', 'terminologie ; limite',
     'cycle au repos (livre II)', S),
    (P2, r'au premier passage de \(p\) au seuil', 'CS2-E-E22', 'CS0-033', 'précision définitionnelle',
     'Δ (livre II)', S),
    (P2, 'Dans la réduction linéaire impulsive considérée', 'CS2-E-E23', 'CS0-034 ; CS0-035 ; CS0-039',
     'hypothèse de modèle ; terminologie', 'stabilité du repos (livre II)', S),
    (P2, 'un seul franchissement du cercle unité a été observé', 'CS2-E-E24', 'CS0-038', 'statut numérique',
     'g_F (livre II)', S),
    (P2, "résulte d'un changement de variable exact", 'CS2-E-E25', 'CS0-058', 'précision', 'g_F^qs (livre II)', S),
    (P2, 'perte de stabilité linéaire du repos périodique dans la réduction R2', 'CS2-E-E26', 'CS0-039', 'tableau',
     'table des seuils de R2', S),
    (P2, 'Cette caractérisation vaut sur le domaine', 'CS2-E-E27', 'CS0-032', 'précision définitionnelle',
     'g_K (livre II)', S),
    (P2, "Restent ouverts l'ordre analytique", 'CS2-E-E28', 'CS0-040 ; CS0-051 à CS0-056 (A-CS-11)',
     'statut numérique ; synthèse des questions ouvertes', 'seuils de R2 (livre II)', S),
    (P2, 'stabilité linéaire du repos périodique et appropriation', 'CS2-E-E29', 'CS0-039', 'terminologie',
     'conclusion du livre II', S),
    (P2, 'globalement attractif, vers lequel toute solution converge', 'CS2-E-E34', 'CS0-037 (A-CS-24)', 'précision',
     'hystérésis (livre II)', S),
    (P2, 'seuil éventuel non identifié', 'CS2-E-E35', '— (A-CS-21)', 'tableau (correction éditoriale)',
     'table des seuils de R2 : ligne parasite fusionnée, sans perte d\'information', S),
    # Table des énoncés
    (T, 'une condition de fenêtre', 'CS2-T-E01', 'CS0-009 ; CS0-124', 'table des énoncés', 'prop:t1-bornitude-conditionnelle', S),
    (T, r'fenêtre $T$', 'CS2-T-E02', 'CS0-009 ; CS0-010 ; CS0-124', 'table des énoncés', 'prop:B-bornitude-conditionnelle', S),
    (T, 'échange de stabilité linéarisée sous', 'CS2-T-E03', 'CS0-025 ; CS0-124', 'table des énoncés',
     'prop:D-bifurcation-transcritique', S),
    (T, 'Transport du seuil quasi-statique', 'CS2-T-E04', 'CS0-036 ; CS0-124', 'table des énoncés',
     'prop:E-transport-seuil-R1', S),
    (T, "Trace moyenne sur un cycle de l'interface", 'CS2-T-E05', 'CS0-035 ; CS0-039 ; CS0-124', 'table des énoncés',
     'prop:E-trace-moyenne-R2', S),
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
        anciens = [r for r in csv.DictReader(fh) if not r['id_mod'].startswith('CS2-')]
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=CHAMPS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(anciens + rows)
    print('lignes CS2 : %d ; lignes conservées : %d ; fichiers : %d ; entrées META : %d'
          % (len(rows), len(anciens), len(files), len(META)))


if __name__ == '__main__':
    main()
