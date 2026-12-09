#!/usr/bin/env python3
"""CS4 — génération des lignes CS4 de audits/CS/JOURNAL_FR.csv.

Même méthode que CS1 à CS5 (fonctions de audits/CS/CS1/scripts/journal_cs1.py réutilisées sans
modification) : extraits avant/après tirés mécaniquement du différentiel entre BASE (fin de CS5) et
l'état CS4, blocs voisins regroupés, métadonnées attribuées par clés textuelles. Le script échoue si
un bloc n'est couvert par aucune clé ou si une clé ne couvre aucun bloc.

Tant que CS4 n'est pas validé et commité, CIBLE vaut None : l'état « après » est lu dans l'arbre de
travail et commit_FR vaut « à renseigner ». Les lignes antérieures (CS1, CS2, CS3, CS5) sont
conservées telles quelles ; seules les lignes CS4-* sont remplacées.
Usage (racine du dépôt IWS) : python3 -I audits/CS/CS4/scripts/journal_cs4.py
"""
import csv
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'CS1', 'scripts'))
from journal_cs1 import CHAMPS, clusters, cle_ok, git_show, label_before  # noqa: E402

BASE = 'f362582'   # fin de CS5 (commit documentaire ; Volume_I identique à 9464bff)
CIBLE = None       # commit CS4, après validation
COMMIT_FR = CIBLE or 'à renseigner'
OUT = 'audits/CS/JOURNAL_FR.csv'
GAP = 10

P1, P2, P3 = 'Volume_I/IWS_PART_I.tex', 'Volume_I/IWS_PART_II.tex', 'Volume_I/IWS_PART_III.tex'
E, F = 'Volume_I/Annexes/IWS_ANNEXE_E.tex', 'Volume_I/Annexes/IWS_ANNEXE_F.tex'
GK = 'A-CS-32 (g_K, paramétrage P4)'
S = 'scientifique'
COH = 'cohérence transversale'
# (fichier, clé, id_mod, id_cs4, nature, objet_math, traduction)
META = [
    (P1, 'énoncés numérotés des trois tomes et des annexes', 'CS4-I-01', 'CS4 T-01', COH + ' (portée de la table)',
     'la table des énoncés couvre aussi les énoncés des tomes (prop:t1-*, prop:t2-*, prop:t3-*)', S),
    (P1, "Le long du flot, l'état reste ainsi contrôlé", 'CS4-I-02', 'CS4 I-01', COH + ' (restriction de portée)',
     '« Les états restent bornés » (λ = 0, γ1 = 0, entrée bornée) restreint au flot ; bornitude hybride renvoyée aux '
     'résultat conditionnel de l\'Annexe B, qui admet un forçage non nul ; témoin de non-vacuité seulement sans '
     'forçage (prop:B-temoin-non-vacuite) ; formulation révisée à la validation (§ 3)', S),
    (P1, 'les sauts ne s\'accumulent pas en temps fini', 'CS4-I-03', 'CS4 I-02', COH + ' (synthèse)',
     'synthèse du Tome I complétée par prop:t1-absence-zenon et l\'unicité de l\'exécution hybride, déjà établies '
     'au chapitre précédent ; nombre de points inchangé', S),
    (P2, 'section~\\ref{annexe-reduction-scalaire-tome-ii}', 'CS4-II-01', 'CS4 II-09', COH + ' (renvoi)',
     'réduction scalaire du Tome II rattachée à sa justification dans l\'Annexe C (section dédiée au Tome II), '
     'jusque-là non citée par le Tome II', S),
    (P2, 'Cette\nvaleur est celle du balayage historique', 'CS4-II-02', 'CS4 II-02 ; CS5 AN-4 (P-AN4)',
     COH + ' (propagation CS5)', 'g_H = 0,1285 présenté comme seuil : précision « point du balayage historique ; '
     'racine recalculée 0,12856 » propagée depuis l\'Annexe F', S),
    (P2, 'le domaine\nd\'existence des états actifs communs', 'CS4-II-03', 'CS4 II-03', COH + ' (restriction de portée)',
     '« stabilise » remplacé : le calcul (ζ_inf 0,3986 → 0,3772, puits 3,3116) porte sur l\'existence, pas sur la '
     'stabilité', S),
    (P2, 'trois des quatre intensités testées', 'CS4-II-04', 'CS4 II-04', COH + ' (précision de valeur)',
     'concordance de θ̄ : 10⁻⁴ sur trois intensités, 5·10⁻⁴ sur la plus faible (tableau de l\'Annexe E, '
     'annexe-r2-verification-moyenne) ; aucune valeur modifiée', S),
    (P2, "L'inhibition repose sur l'écart", 'CS4-II-05', 'CS4 II-05', COH + ' (statut numérique)',
     'inhibition directionnelle fondée sur 1/12 contre 2/12 : résultat d\'un protocole, sans estimation de '
     'robustesse', S),
    (P2, 'Ces douze points n\'ont pas le même statut', 'CS4-II-06', 'CS4 II-06', COH + ' (statuts)',
     'statut des douze points de la synthèse du Tome II selon la table des énoncés ; point 8 : activité '
     'événementielle soutenue, existence du cycle ssi g > g_K et critère de stabilité linéaire réduit démontrés, '
     'distincts des localisations numériques (g_F, g_app), de l\'attractivité observée et de l\'appropriation (§ 3)', S),
    (P3, 'pour une lecture terminale ou pour la lecture ancrée', 'CS4-III-01', 'CS4 III-03', COH + ' (hypothèse)',
     'compression structurelle (prop:H-compression-structurelle) : restriction de lecture explicitée '
     '(terminale ; chemin compatible au suffixe, lecture ancrée)', S),
    # A-CS-32 — g_K = Θκ₃λ_χ/(κ_χ√2 w) : 0,03607467 (w = 0,98006) ; 0,03607930 (w = tanh 2,2959)
    (E, 'Cette valeur correspond à \\(w=0{,}98006\\)', 'CS4-E-01', GK, COH + ' (valeur ; provenance)',
     'g_K 0,03608 → 0,03607 (formule exacte, w = 0,98006) ; 0,03608 rattaché aux scripts historiques', S),
    (E, "valeur \\(g_K=0{,}03607\\) n'est qu'une évaluation", 'CS4-E-02', GK, COH + ' (valeur)',
     'évaluation de la formule de g_K au paramétrage P4', S),
    (E, ('0{,}03607', 'annexe-r2-hierarchie'), 'CS4-E-03', GK, COH + ' (valeur)',
     'tableau des quatre seuils : g_K = 0,03607', S),
    (F, 'valeur retenue pour les résultats\nconsolidés', 'CS4-F-01', GK + ' ; CS5 P-AN3', COH + ' (provenance)',
     'deux valeurs de g_K : 0,03607 retenue (P4), 0,03608 pour les expériences historiques (w des scripts)', S),
    (F, ('g_K=0{,}03607', 'annexe-num-hierarchie-resultats'), 'CS4-F-02', GK, COH + ' (valeur)',
     'hiérarchie des seuils : g_K = 0,03607', S),
    (P2, '\\(g_K\\) & 0,03607 &', 'CS4-II-07', GK, COH + ' (valeur)',
     'tableau des seuils du Tome II : g_K = 0,03607', S),
    # A-CS-33 — θ
    (P3, 'désigne la phase intermédiaire du modèle canonique', 'CS4-III-02', 'A-CS-33 (CS4 III-01)',
     COH + ' (notation ; distinction d\'objets)', 'θ (Tome III, H–K) : phase intermédiaire, dite horloge '
     'intermédiaire, à échelle de temps propre, éteinte au repos, non paramétrisation monotone du temps ; '
     'homonyme de la composante de trace θ (Tome II, C–F) ; identité non établie, rapprochement illustratif ; '
     'décision G0 S2/D-A2 conservée, aucun renommage', S),
    (P3, 'de la phase intermédiaire $\\theta$ ;', 'CS4-III-03', 'A-CS-33 (CS4 III-01)', COH + ' (notation)',
     '« horloge interne θ » → « phase intermédiaire θ »', S),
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
        for i1, i2, j1, j2 in clusters(a, b, GAP):
            avant, apres = '\n'.join(a[i1:i2]), '\n'.join(b[j1:j2])
            label = label_before(b, j1)
            hits = [m for m in META if m[0] == f and cle_ok(m[1], avant, apres, label)]
            if not hits:
                err.append('bloc non couvert : %s l. %d-%d' % (f, j1 + 1, j2))
                continue
            used.update(m[2] for m in hits)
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
        anciens = [r for r in csv.DictReader(fh) if not r['id_mod'].startswith('CS4-')]
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=CHAMPS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(anciens + rows)
    print('lignes CS4 : %d ; lignes conservées : %d ; fichiers : %d ; entrées META : %d'
          % (len(rows), len(anciens), len(files), len(META)))


if __name__ == '__main__':
    main()
