# G0 — État d'avancement

**Dernière mise à jour :** 30 novembre 2026
**Phase courante :** **G0.6 clôturée le 30/11/2026** ; **G0.7 clôturée le 01/12/2026** (plan validé le 30/11/2026 ; L0 clôturé, `6a637c8` ; L1 clôturé le 01/12/2026, `c163919` ; L2 clôturé le 01/12/2026, `ee610fc` ; L3 clôturé le 01/12/2026, `86589f0` ; L4 clôturé le 01/12/2026, `e9cd7a7` ; L5 clôturé le 01/12/2026, `02edfd9` ; L6 et audit transversal clôturés) ; **G0.8 ouverte** (plan validé le 01/12/2026 ; G0.8-a clôturée ; G0.8-b en cours) ; G0.5 clôturée (sous-phases a à e) : **G0.5a clôturée le 28/11/2026** (S1 à S7) ; **G0.5b clôturée le 30/11/2026** (B0 à B9 ; `f96f8f6`) ; **G0.5c clôturée le 30/11/2026** (C1 à C11 ; `994b9fa`) ; **G0.5d clôturée le 30/11/2026** (D-A1 à D-A5, D-B1 à D-B4, D-C ; `G0_05d_residual_dossiers.md` ; 65 collisions sur 65 décidées) ; **G0.5d clôturée** (`a91de65`, poussé) ; **G0.5e clôturée le 30/11/2026** (consolidation ; `7765739`) ; **G0.6 clôturée le 30/11/2026** (référentiel canonique et macros ; `G0_06_referential.md` § 8)
**Commit de base :** `c74fa047171ff51e308f1855d8f636add2ac33ca` (IWS, tag `g0-baseline`)
**Branche de travail :** `harmonisation/g0` (poussée sur `origin`, non fusionnée dans `main`)
**Dernier commit de travail :** `fcf132a` (G0.3, registre 305 entrées, table figée ; poussé) ; `2703b44` (G0.4, catalogue figé `G0_04_collisions/reference_F/` ; poussé) ; `20ccda3` (clôture de G0.5a ; poussé) ; `f96f8f6` (clôture de G0.5b ; poussé)
**PDF de référence :** prépublication [IWS — G0 Baseline](https://github.com/bhurpeau/IWS/releases/tag/g0-baseline) (4 PDF + `SHA256SUMS`, empreintes vérifiées après téléchargement)

## Références figées

| Dépôt | Commit |
|---|---|
| IWS | `c74fa04` (base, tag `g0-baseline`) |
| iws-lean | `e9fb1a6` = tag `annex-d-certified-v4.36.0` |
| IWS_minimality_package | `b1a9738` |
| IWS_1 | `4240233` |

Détail : [G0_00_manifest.md](G0_00_manifest.md), § 1.

## Phases

| Phase | État | Livrable |
|---|---|---|
| G0.0 | **Clôturée, validée le 27/11/2026** | `G0_00_manifest.md`, `G0_00_controls/`, `ERRATA_PLAN_G0.md`, ce fichier, README actualisé, release `g0-baseline` |
| G0.1 | **Clôturée, validée le 27/11/2026** | `G0_01_inventory/` (occurrences, expressions, familles, glyphes, exclusions, couverture, `extraction_report.md`) ; `notations/scripts/extract_symbols.py`, `check_coverage.py`, tests |
| G0.2 | **Clôturée le 28/11/2026 (D1)** | `notations/registry.yaml` (registre candidat **intermédiaire** ; itération 1 : 95 objets, copie figée `G0_02_semantic/reference_95/`), `G0_02_objects_report.md`, `RESERVES.md`, `G0_02_semantic/`, scripts `definition_sites.py`, `link_registry.py` ; addendum G0.1 (B2a) et `check_regression.py` |
| G0.2bis | **Validée, clôturée (D1)** | registre candidat intermédiaire, itération 2 (301 objets, YAML style bloc) ; `G0_02bis_completeness_report.md` ; `G0_02bis/` (journal de lecture, matrice de couverture, énoncés formels, classement des non-rattachés, revue des sites de définition, différentiel, échantillon) ; `RESERVES.md` ; scripts `registry_io.py`, `formal_environments.py`, `coverage_matrix.py`, `classify_unresolved.py`, `registry_diff.py`, tests |
| G0.3 | **Validée, clôturée (E1)** | `notations/crosswalk.csv` (généré), `notations/crosswalk_relations.yaml` (source), `G0_03_crosswalk_report.md`, `G0_03_crosswalk/` (bilan par objet, décomptes, recalcul D2), script `build_crosswalk.py`, tests |
| G0.4 | **Validée, clôturée (F2)** | `G0_04_collision_report.md`, `notations/collisions.yaml` (catalogue source), `G0_04_collisions/` (collisions, propagation, bilan des 50 clés, résumé, occurrences de 𝔛), script `build_collisions.py`, tests |
| G0.5 | **Clôturée le 30/11/2026** (sous-phases a à e) ; **G0.5a clôturée le 28/11/2026** (S1 à S7 validées ; `G0_05a_scientific_dossiers.md` §§ 12–19, `notations/decisions_G05.yaml`, `G0_05_arbitrages/`) ; **G0.5b clôturée le 30/11/2026** (B0 à B9 ; `G0_05b_volume_II_dossiers.md`) ; **G0.5c clôturée le 30/11/2026** (C1 à C11 ; `G0_05c_intervolume_dossiers.md`) ; **G0.5d clôturée le 30/11/2026** (D-A1 à D-A5, D-B1 à D-B4, D-C ; `G0_05d_residual_dossiers.md` ; `a91de65`) ; **G0.5e clôturée le 30/11/2026** (consolidation ; `G0_05e_consolidation.md`) | `G0_05a_scientific_dossiers.md`, `G0_05b_volume_II_dossiers.md`, `G0_05c_intervolume_dossiers.md`, `G0_05d_residual_dossiers.md`, `notations/decisions_G05.yaml`, `G0_05_arbitrages/`, catalogue annoté (`decision_G05`) |
| G0.6 | **Validée, clôturée le 30/11/2026** (`G0_06_referential.md` § 8) | `G0_06_referential.md`, `notations/policy_G06.yaml`, `canonical.yaml`, `conventions.yaml`, `forbidden_patterns.yaml`, `NOTATIONS.md`, `latex/` |
| G0.7 | **Clôturée le 01/12/2026** : plan validé (L0–L6) ; L0 (chargement de `iws-notations.sty`, volume I) clôturé (`6a637c8`) ; L1 (cadre observationnel : 306 ρ → 𝔯, 17 sites rédactionnels) clôturé le 01/12/2026 (`c163919`) ; L2 (sondes, cartes de réponse, frontières, contenus, appropriation : 312 sites, 310 occurrences) clôturé le 01/12/2026 (`ee610fc`) ; L3 (noyau dynamique et réductions : 80 sites, 77 occurrences) clôturé le 01/12/2026 (`86589f0`) ; L4 (corrections locales et terminologiques : 46 sites) clôturé le 01/12/2026 (`e9cd7a7`) ; L5 (S4/D-A1, D-A1-COMPL, S5, T-1, S7, A-G02-14, A-G02-16 : 22 sites ; A-G02-15 exclue) clôturé le 01/12/2026 ; L6 (légendes de raccord F-III.9, F-III.10, complément F-III.6 ; images intactes) clôturé ; **G0.7 clôturée le 01/12/2026** (780 sites ; 29 / 29 collisions appliquées ; § 20) | `G0_07_application_plan.md` |
| G0.8 – G0.9 | Non entamées | — |

## Résultats des contrôles G0.0

| Contrôle | Résultat |
|---|---|
| Synchronisation des quatre dépôts avec `origin/main` | Conforme |
| Inclusions LaTeX volume I (17 fichiers + `.bib`) | Tous présents, aucun label dupliqué |
| Source canonique unique volume II | Conforme |
| Figures référencées (8 + 7) | Toutes présentes |
| Compilation de référence (pdfTeX, TeX Live 2026, sans `latexmk`) | Réussie : volume I 306 p., volume II 41 p., compagnons 5 et 4 p. ; 0 erreur, 0 référence ou citation non définie |
| Inventaire des labels (`.aux`) | Volume I : 525 ; volume II : 19 ; concordant avec les sources |
| Archivage des PDF | Release `g0-baseline`, SHA-256 vérifiés avant envoi et après téléchargement (4/4) |
| Intégrité des sources mathématiques | `git diff c74fa04 -- Volume_I Volume_II` vide |
| Bilan Lean | Rapporté (905 théorèmes, 3 axiomes standard, sans `sorryAx`) ; non reconstruit |

## Résultats des contrôles G0.1

| Contrôle | Résultat |
|---|---|
| Occurrences inventoriées | Volume I : 11 697 ; volume II : 3 591 (+14 dans les définitions de macros) ; compagnons LaTeX : 1 415 (+4) ; Markdown : 23 (extraction limitée) |
| Classes lexicales | I : 6 741 nu, 3 459 indexé, 1 102 variante, 395 composite ; II : 2 132 / 1 109 / 261 / 89 ; 0 non classé |
| Audit des 455 `\rho` | 455/455 ; répartition 48 / 8 / 4 / 395 reproduite par les plages de l'audit |
| Contrôle croisé regex ↔ inventaire | 408 couples commande × fichier, 0 écart |
| Lettres latines (indicatif) | 17/20 fichiers égaux ; 3 écarts expliqués par une limite du contrôle |
| Segmentation | 0 délimiteur non fermé ; 0 commande non reconnue |
| Ancres | Tous les labels utilisés existent dans les `.aux` de référence ; volume II : 37 % des occurrences sans label (19 labels seulement) |
| Motifs obsolètes V5.16 (13) | 0 occurrence dans V5.17 |
| Déterminisme | Deux exécutions identiques octet pour octet ; 15 tests unitaires passent |
| Intégrité des sources | `git diff c74fa04 -- Volume_I Volume_II` vide |

## Résultats des contrôles G0.2

| Contrôle | Résultat |
|---|---|
| Registre candidat | 95 objets (II : 57 ; I : 36 ; compagnons : 2) ; 82 EXPLICIT, 8 IMPLICIT, 4 AMBIGUOUS, 1 UNDEFINED ; confiance haute 72, moyenne 23 |
| Validation du schéma | 0 erreur (unicité, statuts, dépendances, notation canonique vide) ; 0 sélecteur vide ; 0 occurrence rattachée à plusieurs objets |
| Couverture des clés structurantes (≥ 5 occurrences, niveau 0) | Volume II 60,2 % ; volume I 35,3 % ; compagnons 28,8 % ; clés non résolues listées, principales classées à la main |
| Audit ρ | 4 objets distincts : 48 / 8 / 4 / 395 occurrences, reproduits |
| Symboles nouveaux dans V5.17 | Aucun glyphe nouveau dans la sous-section ajoutée ; 6 clés nouvelles ; 131 glyphes hors tableau V5.16, tous antérieurs à cette sous-section |
| Cas d'étude | d_ρ : UNDEFINED (A-G02-04) ; \mathcal R^{\mathfrak B,ρ} : AMBIGUOUS (A-G02-05) |
| Échantillon de contrôle | 30 rattachements : 28 corrects, 2 recevables avec réserve ; 24 tirages sur les sélecteurs larges cohérents |
| Addendum B2a | Attributs secondaires ajoutés ; non-régression contre `05afddd` : 0 différence |
| Intégrité des sources | `git diff c74fa04 -- Volume_I Volume_II` vide |


## Résultats des contrôles G0.2bis

| Contrôle | Résultat |
|---|---|
| Lecture | Volume I lu intégralement et journalisé (livres I–III, annexes A–L, table des énoncés) ; volume II : 31 énoncés et sites non couverts relus ; compagnons lus intégralement ; 390 unités de la matrice de couverture lues intégralement, 0 non lue |
| Registre | 301 objets (I : 205 ; II : 88 ; C : 8) ; 271 éléments, 30 familles ; 265 EXPLICIT, 28 IMPLICIT, 5 AMBIGUOUS, 3 UNDEFINED |
| Schéma | 0 erreur (y compris granularité et réciprocité famille ↔ composants) ; 0 rattachement multiple ; 0 sélecteur vide |
| Couverture des clés structurantes | Volume I 69,9 % ; volume II 63,8 % ; compagnons 50,8 % (indicatif, non visé) |
| Non-rattachés | Toutes les clés structurantes non rattachées classées ; 0 objet structurant non instruit, 0 usage non résolu ; 50 clés à usage ambigu (R-G0-12) |
| Sites de définition | 198 passages non couverts revus et classés (`definition_sites_review.csv`) |
| Différentiel | 95 identifiants de référence conservés ; 206 ajoutés ; 16 décompositions ; 1 changement de statut (C2) |
| Format (C4) | YAML style bloc, PyYAML 6.0.2 en environnement `.venv-g0` ; conversion sans perte (0 écart) |
| Non-régression | Inventaire G0.1 : 0 différence ; référence 95 objets inchangée ; 27 tests verts |
| Échantillon | 40 rattachements : 38 corrects, 2 recevables avec réserve |
| Intégrité des sources | `git diff c74fa04 -- Volume_I Volume_II` vide ; dépôts connexes non modifiés |

## Résultats des contrôles G0.3

| Contrôle | Résultat |
|---|---|
| Table | 82 relations intervolumes à la remise (46 établies, 33 candidates, 3 indéterminées) ; après E2–E6 : 86 (50 établies, 33 candidates, 3 indéterminées) + 2 intravolume établies (R001, R002) |
| Couverture | 301 objets sur 301 avec bilan ; volume I : 21 correspondants établis, 10 candidats, 3 indéterminés ; volume II : 32 établis, 12 candidats, 1 indéterminé ; « sans correspondant identifié » motivé par groupe (non preuve d'absence) |
| Cohérence | 0 erreur (identifiants, codes, orientation, contradictions, NEW contre identification, propagation de familles) |
| D2 | Recalcul reproduit : c₁ = −2,1779, c₂ = 0,3220 ; annulation exacte des termes en m₂ ; occurrences et dépendances recensées |
| Non-régression | Registre identique à `reference_301` ; inventaire G0.1 : 0 différence ; 30 tests verts ; sources et dépôts connexes inchangés |

## Résultats des contrôles G0.4

| Contrôle | Résultat |
|---|---|
| Catalogue | 65 collisions ; initial : N0 4, N1 18, N2 30, N3 9, N4 4 ; après F1 : N2 32, N3 7 (COL-PHI-01 et COL-C-01 de N3 à N2) ; 0 erreur de validation |
| Interventions (F1) | A_ARBITRER 49, PRESERVER 10, DOCUMENTER 5, CORRECTION_CANDIDATE 1 ; N0–N1 sans intervention par défaut |
| 50 clés ambiguës | 50/50 rattachées ; niveau maximal après F1 : N0 10, N1 22, N2 18 |
| Couverture | 30 relations DIST/ANA/UNK examinées ; synonymies des relations ID et de R001, R002 examinées ; 18 réservations du volume II examinées |
| 𝔛 (E3) | 32 occurrences : 18 réalisations, 12 indéterminées, 2 états d'un système fixé, 0 présentation explicite |
| Propagation | 3 619 occurrences distinctes côté à examiner (borne supérieure), dont 643 pour N3–N4 après F1 ; ρ : 395, rapprochées de l'audit historique (l'écart initial de 1 tenait à une occurrence de niveau 2 non sélectionnée) |
| Non-régression | Registre identique à `reference_305` ; table identique à `reference_E` ; inventaire G0.1 : 0 différence ; 37 tests verts ; sources et dépôts connexes inchangés |

## Résultats des contrôles G0.5a

| Contrôle | Résultat |
|---|---|
| Journal des décisions | 8 entrées (S1, S4, S3, S6, S2, S7, S5, clôture) ; YAML valide ; collisions citées = collisions portant `decision_G05` au catalogue (19) |
| Catalogue | 65 collisions ; bilan courant N0 4, N1 18, N2 31, N3 8, N4 4 (bilan figé de G0.4 dans `reference_F` : N2 32, N3 7) ; reclassements consignés : COL-PHI-01 et COL-C-01 (N3 → N2, F1), COL-DEPTH-01 (N2 → N3, réexamen S6, validé) ; corrections scientifiques SCI-01 à SCI-04 ; 0 erreur de validation |
| Réserves | anomalies et réserves citées par le journal toutes présentes dans `RESERVES.md` ; A-G02-16 enregistrée ; R-G0-16 à R-G0-22 ouvertes |
| Dossiers | addenda §§ 12–18 (un par décision) et clôture § 19 ; dossiers §§ 0–11 conservés en l'état de la remise |
| Non-régression | registre identique à `reference_305` ; table identique à `reference_E` ; `reference_F` intacte ; sources inchangées depuis `2703b44` ; 37 tests verts ; dépôts connexes propres |
| Reports différés | registre (désignations, relations intra, statuts AMBIGUOUS), table (X037 UNK → DIST) : G0.5e |

## Résultats des contrôles G0.5b

| Contrôle | Résultat |
|---|---|
| Journal | 19 entrées (après B8) ; objets cités présents au registre ; collisions citées présentes au catalogue |
| Catalogue | 32 collisions portent une décision G0.5 (après B8) ; niveaux inchangés (N0 4, N1 18, N2 31, N3 8, N4 4) ; `decouvertes_post_G04` (10 entrées) ; `reference_F` inchangée |
| Complétude interne au volume II (contrôle du 30/11, première passe) | **non satisfaite** : 6 collisions `intra_II` et 5 collisions `inter` ou `inter_C` à composante interne arbitrées (COL-G-01, COL-T-01, COL-M-01, COL-PHIV-01, COL-H-01) ; COL-H-01 rattachée à B7 lors de la clôture ; restent COL-EPS-01, COL-D-01, COL-DELTA-01 (dossier B8) |
| Couverture élargie (47 collisions touchant le volume II) | 20 sans composante interne ; 15 à composante interne arbitrée (B1–B8, S5, clôture) ; 3 conservées par F1 sans réexamen (COL-O-01, COL-SYN-07, COL-LOC-02) ; **9 non arbitrées** (COL-HIST-01, COL-DEPTH-01, COL-K-01, COL-R-01, COL-RESP-01, COL-A-01, COL-S-02, COL-THETA-01, COL-SYN-05) ; volets intervolumes ouverts (G0.5c) ; découvertes DEC-01 à DEC-10 |
| Couverture actualisée après B9 (47 collisions) | 19 sans composante interne ; 28 à composante interne arbitrée ; **0 non arbitrée** ; 34 volets intervolumes ouverts (G0.5c, G0.5d pour θ) ; DEC-01 à DEC-11 arbitrées ; journal 20 entrées ; 42 collisions portent une décision G0.5 ; `reference_F` inchangée |
| Réserves | R-G0-15, R-G0-20, R-G0-22 et toutes les réserves scientifiques ouvertes ; A-G02-06 résolue documentairement |
| Non-régression | 37 tests OK ; `check_regression.py` exit 0 ; registre identique à reference_305 ; table identique à reference_E ; sources et dépôts connexes inchangés |

## Résultats des contrôles G0.5d

| Contrôle | Résultat |
|---|---|
| Couverture | 65 collisions examinées (25 entièrement arbitrées ; 12 D-A, 17 D-B, 11 D-C) |
| Décisions | D-A1 à D-A5, le complément de D-A1, D-B1 à D-B4 et D-C consignés (journal : 47 entrées avec CLOTURE-G05d) ; 17 collisions D-B et 11 D-C annotées ; renvoi COL-OME-01 → D-A1 ; `collisions_summary.json` régénéré avec les 8 collisions D-B (acceptées) et 10 collisions D-C (dérivé, accepté) ; COL-RESP-03, COL-RESP-02, COL-RHO-08, COL-THETA-01, COL-SYN-01, COL-SYN-02, COL-CHI-01, COL-S-01, COL-S-02, COL-SSTRUCT-01, COL-EQ-01, COL-SYN-05 annotées ; `collisions_summary.json` (G0.4) régénéré avec COL-SSTRUCT-01 (acceptée) et COL-EQ-01 (même nature, D-A4), reference_F intacte ; 65 collisions sur 65 portent une décision G0.5 ; niveaux inchangés (N0 4, N1 18, N2 31, N3 8, N4 4) |
| Typage du triplet | T^* et g_app : fonctionnelles sur des familles de sondes, ni lecture terminale ni lecture de chemin au sens de l'annexe G ; \mathcal A_∞ et g_app général non définis au volume I ; \mathcal A_∞ compatible avec une lecture terminale [hypothèse] ; P1–P4 validés ; R-G0-23 ouverte ; COL-RESP-03 : notationnel arbitré, sémantique documenté non résolu |
| Non-régression | build exit 0 ; 37 tests OK ; `check_regression.py` exit 0 ; registre identique à reference_305 ; table identique à reference_E ; manuscrits, figures, compagnons et dépôts connexes inchangés (iws-lean e9fb1a6, IWS_minimality_package b1a9738, IWS_1 4240233) |

## Résultats des contrôles G0.6

| Contrôle | Résultat |
|---|---|
| Référentiel | 305 objets : 42 cible arbitrée (61 alias), 135 conservés après arbitrage, 128 conservés sans arbitrage ; 16 macros (21 objets) ; 3 dérogations ; 9 correspondances Lean |
| Reproductibilité | `render_registry.py --check` conforme |
| LaTeX | 89 comparaisons de rendu et 3 témoins négatifs conformes sous pdflatex, lualatex, xelatex ; compatibilité avec les macros du volume II |
| Contrôle lexical | 20 motifs ; inventaires avant G0.7 retrouvés exactement (20 / 20) |
| Tests | 59 OK (12 nouveaux) ; non-régression conforme ; manuscrits et dépôts connexes inchangés |

## Résultats des contrôles G0.5e (consolidation)

| Contrôle | Résultat |
|---|---|
| Registre | bloc `consolidation_G05` sur 177 objets, 320 éléments typés ; champs historiques identiques à reference_305 ; `notation_canonique` vide ; relations intra requalifiées par S2 (3), ajoutée (1), actualisées par D-C-COMPL (2) ; schéma valide (`link_registry.py`) |
| Table | seule X037 modifiée (UNK → DIST, S6, C6) ; `crosswalk.csv` diffère de reference_E sur cette seule ligne ; fichiers dérivés G0.3 régénérés |
| Catalogue | corrections COL-X-02, COL-SYN-04, COL-D-01, COL-R-01 tracées (`corrections_G05e`) ; `etat_G05e` sur 65 / 65 collisions (29 interventions G0.7, 10 difficultés documentées) ; niveaux inchangés ; reference_F intacte |
| Traçabilité | `consolidate_G05e.py --check` OK : chaque élément cite une décision du journal (47 entrées) ou la table |
| Incohérences | INC-01 résolue (D-B4-COMPL : 12 occurrences, même lot G0.7) ; INC-02 résolue (D-C-COMPL) |
| Reproductibilité | deux rejeux complets : empreintes identiques ; notations cibles sans défaut LaTeX détecté |
| Non-régression | build exit 0 ; 47 tests OK (10 nouveaux) ; `check_regression.py` exit 0 ; manuscrits, figures, compagnons et dépôts connexes inchangés |

## Résultats des contrôles G0.5c

| Contrôle | Résultat |
|---|---|
| Couverture | 8 collisions N3 intervolumes arbitrées (C1, C4–C10) ; dossiers complémentaires arbitrés (COL-X-01 : C2 ; X016 : C3 ; d_ρ, indice S4 : C1 ; espace des traces : C11) |
| Journal et catalogue | 34 entrées (14 pour G0.5c) ; objets et collisions cités présents ; 45 collisions portent une décision G0.5 ; niveaux inchangés ; `reference_F` intacte |
| Relations et réserves | table identique à reference_E ; aucune relation candidate ou indéterminée requalifiée ; R-G0-14 à R-G0-22 ouvertes |
| Non-régression | 37 tests OK ; `check_regression.py` exit 0 ; registre identique à reference_305 ; sources, figures, compagnons, Lean et dépôts connexes inchangés |
| Points résiduels | COL-THETA-01 (annexes D, F ; proximité θ_d / θ_D), COL-RESP-03, symboles S4, volets N2 : G0.5d ; proximités typographiques à surveiller en G0.7 ; figures (R-G0-04) |

## Décisions rendues

| Id | Date | Décision |
|---|---|---|
| A1 | 27/11/2026 | Paquets manquants installés dans TeX Live 2026 via `tlmgr` |
| A1bis | 27/11/2026 | PDF de référence archivés en prépublication GitHub `g0-baseline` → `c74fa04` |
| A2 | 27/11/2026 | Base `c74fa04` acceptée ; branche `harmonisation/g0` validée ; commit et poussée autorisés ; pas de fusion dans `main` |
| A3 | 27/11/2026 | G0.1 autorisée après versionnement de G0.0 |
| B1 | 27/11/2026 | G0.1 validée ; livrables, scripts et tests committés et poussés sur `harmonisation/g0` (pas de fusion dans `main`) ; résultats d'extraction conservés comme **références de non-régression** |
| B2a | 27/11/2026 | Classe `composite` acceptée ; elle peut porter sur l'indice, l'exposant ou les deux ; classification principale déterministe et documentée ; attributs élémentaires (glyphe, police, indices, exposants, structure, liens) conservés ; catégorie principale distinguée des attributs secondaires |
| B2b | 27/11/2026 | Regroupement des polices dans une même famille lexicale accepté ; les formes restent distinctes ; une même famille n'implique **aucune** identité ni proximité sémantique |
| B3 | 27/11/2026 | Localisation par section et empreinte acceptée pour les occurrences sans label ; aucun label ajouté aux manuscrits ; ajout éventuel de labels aux définitions structurantes du volume II inscrit comme amélioration documentaire à examiner en G0.7 (R-G0-09) |
| B4 | 27/11/2026 | Extraction Markdown limitée acceptée ; compagnons = corpus auxiliaire distinct, mobilisable avec provenance explicite ; pas d'analyseur Markdown exhaustif |
| B5 | 27/11/2026 | G0.2 autorisée après clôture de G0.1, ordre G0.2a–f imposé ; registre **candidat**, non normatif ; arrêt avant G0.3 |
| C1 | 27/11/2026 | G0.2 acceptée comme **première itération** ; commit et poussée autorisés (livrables, B2a, tests) ; tag `g0.1-inventaire-ref` poussé après vérification de sa cible (`05afddd`) ; registre qualifié de candidat **intermédiaire** ; état de référence des 95 objets conservé ; pas de fusion dans `main` |
| C2 | 27/11/2026 | « Fibre d'opacité » : deux objets distincts, « fibre d'opacité complète » (l. 185) et « fibre d'opacité admissible au flot » \mathcal O_y (l. 863), reliés par O_y = ρ_X^{-1}(y)∩C = (ρ_X\|_C)^{-1}(y) ; égalité non présumée ; désignations provisoires, arbitrage terminologique en G0.5 ; aucun manuscrit modifié |
| C3 | 27/11/2026 | Correspondance intervolumes non limitée aux objets instruits ; ouverture de **G0.2bis** (complétude et consolidation) : lecture intégrale du volume I, complétude du volume II, environnements formels, matrice de couverture documentaire, classement des non-rattachés, différentiel ; pas de pourcentage lexical cible |
| C4 | 27/11/2026 | JSON compatible YAML recevable pour le registre intermédiaire ; PyYAML autorisé dans un environnement virtuel dédié, version épinglée, dépendance documentée ; YAML lisible privilégié pour le registre pérenne ; conversion à vérifier sans perte ; aucune installation globale |
| C5 | 27/11/2026 | G0.3 **non autorisée** avant validation de G0.2bis et clôture de G0.2 |
| D1 | 28/11/2026 | G0.2bis **validée**, G0.2 **clôturée** ; commit et poussée autorisés sur `harmonisation/g0` (pas de fusion dans `main`) ; état intermédiaire des 95 objets conservé ; nouvel état de référence des 301 entrées figé (`G0_02_semantic/reference_301/`) ; le registre reste candidat, non normatif |
| D2 | 28/11/2026 | Coefficients de la branche résistante : recalcul indépendant (annexe D, paramètres de l'annexe F) : c₁ = −2,1779, c₂ = 0,3220 ; la valeur 0,3216 (livre II) et le coefficient linéaire −2,1774 sont à corriger ultérieurement ; recalcul à reproduire et tracer ; occurrences et dépendances à recenser ; annulation exacte des contributions en m₂ à documenter ; corrections numériques distinguées des corrections notationnelles ; aucun manuscrit modifié |
| D3 | 28/11/2026 | Appropriation : deux entrées conservées ; correspondance des deux définitions à instruire en G0.3 (prédicats coïncidant par substitution de y_T et renommage de l'attracteur final, sous réserve des domaines et de la dynamique autonome), sans identité inconditionnelle ni généralisation stricte présumées ; conditions de validité à documenter |
| D4 | 28/11/2026 | Homonymies internes : relèvent de G0.4 ; en G0.3, un blocage dû à une homonymie est documenté et la relation est UNK |
| D5 | 28/11/2026 | Les 50 clés ambiguës relèvent de G0.4 ; G0.3 ne résout que les ambiguïtés indispensables à une correspondance ; occurrences non résolues et provenance préservées |
| D6 | 28/11/2026 | G0.3 autorisée après clôture, commit et poussée de G0.2 ; exécuter exclusivement G0.3 selon `PLAN_G0.md` ; relations ID, GEN, SPEC, PROJ, DER, ANA, DIST, UNK, NEW orientées ; arrêt avant G0.4 |
| E1 | 28/11/2026 | G0.3 **validée** sous réserve de l'intégration de E2–E6 (faite) ; commit et poussée autorisés ; pas de fusion dans `main` ; registre de 301 entrées conservé comme référence historique ; enrichissements documentés ; table figée après arbitrages (`G0_03_crosswalk/reference_E/`) |
| E2 | 28/11/2026 | X002 maintenue **candidate** ; spécimen (X001) distingué de la démonstration de l'appartenance à \Hyb (raccord H1–H4 / invariance d'admissibilité / annexe A) ; réserve de recherche du volume II R-G0-15 ; aucune démonstration en G0 |
| E3 | 28/11/2026 | \mathcal X réservé aux états complets ; pas d'identification globale de \mathfrak X à \mathcal X ; généralité de \mathfrak X préservée ; X043, X044 maintenues UNK ; examen des occurrences de \mathfrak X en G0.4 (états d'un système fixé, réalisations, présentations, niveau indéterminé) et conséquences pour X010, X011, X026 ; arbitrage notationnel en G0.5 |
| E4 | 28/11/2026 | X026, X028, X029 maintenues candidates ; compatibilités de X026 documentées ; réserve explicite sur l'égalité des domaines d'histoires pour X028, X029 |
| E5 | 28/11/2026 | 4 entrées du volume II ajoutées par renvoi (Q, M, Γ, D du noyau) ; attribut `provenance_definition` (LOCAL, BY_REFERENCE, DERIVED) ; relations ID X083–X086 ; rôles de D distingués ; registre de 305 entrées figé (`reference_305/`) |
| E6 | 28/11/2026 | R001 : identité conditionnelle établie entre les prédicats (C1–C4), domaines d'application non identifiés, deux entrées conservées ; R002 : équivalence conditionnelle acceptée pour le noyau (P⁻=Θ), non étendue à R2, différence hors de P⁻=Θ sauf r_P=0 |
| E7 | 28/11/2026 | G0.4 autorisée après intégration, clôture, commit et poussée de G0.3 ; exécuter exclusivement G0.4 ; arrêt avant G0.5 |
| F1 | 28/11/2026 | N3 : collision intervolumes entre objets distincts dont les portées, rôles ou contextes sont assez proches pour compromettre l'interprétation du corpus commun ; la réservation par le volume II est un facteur aggravant fixant la priorité notationnelle, ni nécessaire ni suffisante ; classements revus (2 reclassements documentés) ; ρ rapproché (395) ; N0–N1 sans intervention systématique, réemplois à préserver distingués des corrections |
| F2 | 28/11/2026 | G0.4 clôturée après intégration de F1 ; commit et poussée autorisés sur `harmonisation/g0`, pas de fusion dans `main` ; catalogue figé avec contrôles, bilan et règles (`G0_04_collisions/reference_F/`) ; références antérieures préservées ; le diagnostic initial n'est pas effacé par les décisions ultérieures |
| F3 | 28/11/2026 | Organisation de G0.5 : G0.5a arbitrages scientifiques (S1–S7, N4, questions de portée ; aucune nouvelle démonstration sans autorisation ; question non résolue conservable en réserve) ; G0.5b collisions internes au volume II (stabiliser les conventions cibles, réutiliser C2 et A-G02-07) ; G0.5c collisions N3 (primauté notationnelle du volume II, définitions du volume I inchangées) ; G0.5d N2 et examen des N0–N1 (réemplois légitimes conservés, pas d'unicité globale artificielle) ; G0.5e consolidation et préparation de G0.6 |
| F4 | 28/11/2026 | G0.5 ouverte après clôture, commit et poussée de G0.4 ; validation humaine requise pour chaque arbitrage scientifique et notationnel ; dossiers d'arbitrage au format prescrit ; distinction états complets, réalisations du volume I et présentations du volume II (occurrences de 𝔛 documentées séparément ; l'absence d'occurrence explicite pour les présentations ne les exclut pas) ; A-G02-14, A-G02-15 et constat ζ_min dans un circuit distinct ; première étape : dossiers G0.5a seulement, arrêt avant toute décision et avant G0.5b |
| S1 | 28/11/2026 | Option A enrichie : 𝔛 domaine déclaré de réalisations soumises à comparaison observationnelle, non restreint aux états complets d'un système fixé (cas particulier) ; réalisations de constitutions distinctes comparables sous hypothèses d'exécutabilité et de comparabilité des réponses ; \mathcal X réservé aux états complets, pas d'identification globale ; lecture terminale : réalisation terminale définie et dans le domaine de la lecture ; présentations du volume I non assimilées à celles du volume II ; X043, X044 UNK ; X010, X011, X026 conditionnelles ; ni fibré, ni projection canonique, ni union disjointe ; pas de théorie des interactions en G0 ; structure du domaine : question de recherche ouverte |
| S4 | 28/11/2026 | Option A, lecture L1 : application globale de réponse \mathcal R^{𝔅,ρ} : 𝔛 → \mathcal Y_ρ^{𝔅}, X ↦ (\mathcal R_X^ρ(\mathcal H))_{\mathcal H∈𝔅}, à définir en annexe G (renvoi depuis K), sous H-EXEC et H-COMP, sans structure supplémentaire ; ∼_{𝔅,ρ} = égalité des images ; (P5) porte sur la dépendance de la lecture à l'exécution, l'égalité des réponses des présentations restant une conséquence du lemme K ; D-08 conservée ; réserve R-G0-17 sur (P4) ; symboles en G0.5d ; manuscrits inchangés avant G0.7 |
| S3 | 28/11/2026 | Option A avec précision de portée : d_ρ distance déclarée sur \mathcal Y_ρ, locale à l'étude quantitative de l'extinction approchée ; ni hypothèse générale du cadre, ni distance canonique fournie par ρ ; borne de l'annexe I conditionnelle (régularité supplémentaire requise, la distance ne suffit pas) ; distance discrète pour la lecture binaire ; d_ρ distincte de d_{c,𝔅,ρ}, aucune relation postulée ; formulation locale en annexe I ; notation avec la famille ρ ; manuscrits inchangés avant l'application |
| S6 | 28/11/2026 | Option A : profondeur de séparabilité ℓ_{c,𝔅,ρ} (volume I) et profondeur événementielle k (volume II) distinctes ; X037 UNK → DIST (report G0.5e) ; X036 conservée (ANA) ; aucune identité, spécialisation, monotonie commune ni relation quantitative postulée, sans exclure une relation future ; désignations explicites à privilégier, choix en G0.5c ; COL-DEPTH-01 réexaminée selon F1 : N2 → N3 (proximité de rôle et de contexte, terme non qualifié) ; COL-EQ-02 N2 maintenu ; réserve de recherche R-G0-18 ; aucun manuscrit modifié |
| S2 | 28/11/2026 | Option A enrichie : annexes H–K cadre observationnel général (généralité intentionnelle) ; R2 réalisation possible, non établie ; pas d'hypothèses H–K présumées pour R2 ni d'équations R2 imposées au cadre ; χ : correspondance fonctionnelle candidate ; s : correspondance candidate, mécanisme, contenu et représentations distingués, séparation des échelles distincte de la persistance ; θ trace et θ horloge distincts (G0.5d, identifiants Lean préservés) ; pas de notation distincte imposée à chaque réalisation candidate ; réserve de recherche R-G0-19 ; aucun manuscrit modifié |
| S7 | 28/11/2026 | Option A et convention d'écriture : équivalence des resets établie pour le noyau (R002) ; pour R2, retenue seulement sur le cycle au repos de l'annexe E (p⁻ = Θ), non étendue sans justification ; P⁺ = r_P P⁻ écriture générale, P⁺ = r_P Θ spécialisation conditionnelle là où le déclenchement exact au seuil est établi ; ni domaine ni garde modifiés implicitement ; Lean de l'annexe A conservé, correspondance documentée (README iws-lean l. 127–131) ; R-G0-16 maintenue ; aucun manuscrit modifié |
| S5 | 28/11/2026 | Option A complétée par B : accessibilité définie existentiellement par union sur les exécutions admissibles issues de I sous \mathcal B (objets du volume II réemployés) ; Reach^{G_1} : phases de flot et bords de cascade, sans états intermédiaires, G_0/G_1 distinctes ; Supp^{G_1}_{\mathcal B}(I) = I ∪ Reach^{G_1}_{\mathcal B}(I) conservée ; Supp^{G_1}_{\mathcal B}(C) = C par inclusion et invariance, sans contrôlabilité ; l. 300 à indexer (classe maximale, granularité) ; définition avant usage ou renvoi ; N4 conservé comme diagnostic historique ; vérifications : réserve R-G0-20 |
| Clôture G0.5a | 28/11/2026 | S1 à S7 définitivement validées ; S5 : Reach^{flow} défini par la trajectoire G_1 hors des temps d'événement, quantification existentielle conservée, R-G0-20 validée sans imposer la fermeture de C, Supp^{G_1}_{\M}(C) = C conditionnelle, énoncés dépendants recensés (dossier § 19.2) ; COL-DEPTH-01 N3 validé ; COL-EQ-02 N2 maintenu ; A-G02-16 (ζ_min) enregistrée : infimum comme définition générale, hypothèses exactes des résultats Lean (ζ < 1 pour l'équivalence), valeurs numériques inchangées sans vérification ; R-G0-16 à R-G0-20 maintenues ; réserve documentaire R-G0-21 ; commit et push autorisés sur `harmonisation/g0`, sorties locales de compilation exclues, pas de fusion dans `main` ; suite : dossiers G0.5b, arrêt avant G0.5c |
| B0 | 28/11/2026 | Notations et conventions du volume II, provisoires comprises, adoptées comme référentiel notationnel cible, sous réserve des arbitrages internes de G0.5b ; caractère provisoire préservé et documenté ; stabilisation notationnelle, détermination sémantique et statut scientifique distingués ; stabiliser une notation ne valide ni ne démontre rien et ne lève pas le provisoire ; priorité du volume II méthodologique et notationnelle ; pas d'identification d'objets par notation commune ; réserves et correspondances candidates inchangées ; référentiel de travail de G0.5c–d à l'issue de G0.5b, révisable |
| B1 | 28/11/2026 | Désignations de C2 conservées : « fibre d'opacité complète » ρ_X^{-1}(y) et « fibre d'opacité admissible au flot » \mathcal O_y = ρ_X^{-1}(y) ∩ C (fibre de ρ_X\|_C) ; objets distincts, aucune égalité générale ; terme générique non réservé, admis sans qualificatif en portée locale non ambiguë ; désignations complètes dans les définitions, énoncés et passages mobilisant les deux objets ; notations conservées ; aucune propriété topologique ou géométrique postulée ; admissibilité au flot distincte de l'accessibilité ; aucun manuscrit modifié |
| B2 | 28/11/2026 | Notations Reach^{flow}_{\mathcal B}(I), Reach^{G_1}_{\mathcal B}(I), Supp^{G_1}_{\mathcal B}(I) et macros conservées ; définition du support maintenue après les granularités (non déplacées) ; l. 300 : Supp^{G_1}_{\M}(C) = C, renvoi anticipé et rappel de la condition sur les bords gauches ; R-G0-20 ouverte ; fermeture de C non imposée ; pas de support G_0 ; Rep^{max} défini sur X_s ∩ C indépendamment de l'égalité ; notations indexées dans définitions et énoncés, formes abrégées en portée locale fixée ; renvois LaTeX contrôlés en G0.7 (R-G0-21) |
| B3 | 29/11/2026 | \Hyb (classe), \Hyb_G, \Hyb_{G_0}, \Hyb_{G_1} (catégories), \Hyb_G^{obs} (catégorie observationnelle) conservés ; pas de collision à supprimer ; statut provisoire préservé (B0) ; l. 504–506 à reformuler en termes de granularités et d'exécutions, renvoi si nécessaire vers la l. 569, développements non déplacés ; inclusion non remplacée par une inclusion de catégories, un foncteur, une projection ou un quotient ; nature de la relation réservée (R-G0-22) ; R-G0-15 maintenue ; A-G02-07 : volets éditorial et catégorique distingués |
| B4 | 29/11/2026 | ρ_X, ρ_int et formes indexées (H_ρ, I1_ρ) conservés ; convention « en indice de lecture, ρ abrège ρ_X » à déclarer près de la première utilisation, sans identification à ρ_int ; ρ et ρ_j polaires conservés dans le bloc conique (réemploi local légitime), pas de renommage en r ; COL-RHO-05 et COL-RHO-06 : résolution documentaire, N1 historique conservé ; COL-RHO-01 non arbitrée, reportée à G0.5c ; aucun préjugé sur le symbole de la résolution du volume I |
| B5 | 29/11/2026 | Décision de principe : q et q_0 conservés pour le paramètre de protocole, compagnons inchangés (q = (ϑ, ε)) ; nœud du bloc du premier franchissement renommé localement (17 occurrences relevées), sans remplacement global de q ni modification des énoncés, hypothèses ou preuves ; j examiné et indisponible (variable liée des autres nœuds) ; alternatives présentées, symbole à valider ; COL-Q-02 N2 conservé ; COL-Q-01 non préjugée |
| B5 (notation) | 30/11/2026 | j_0 retenu pour le nœud fixé du bloc du premier franchissement (indice sans rapport avec la numérotation du réseau) ; j conservé comme variable de parcours ; q, q_0 conservés ; 17 occurrences (l. 1262–1286) ; j ≠ j_0, τ_{j_0}, mar_{j_0}^{(r)} ; COL-Q-02 N2 historique ; figure PNG en G0.7 (R-G0-04) ; manuscrits et compagnons inchangés |
| B6 | 30/11/2026 | Option A : quatre usages de T conservés (système cible, horizon ou durée, ensemble de niveau de la proposition orbitale, espace des traces) ; espace des traces T = (ℝ^d)^N notation cible actuelle, réexamen en G0.5c sans identité présumée avec le volume I ; COL-T-01 N1, DOCUMENTER, complétée du quatrième rôle (l. 773), référence figée inchangée ; aucun renommage ; identifiants Lean préservés |
| B7 | 30/11/2026 | Options E1 et K1 : H1–H4 et (H1)–(H5) conservées, avertissement de la l. 1792 préservé, désignation qualifiée hors portée locale, pas d'assimilation ; COL-G-01, COL-M-01, COL-PHIV-01 conservées (N0–N1) ; A-G02-06 résolue documentairement |
| Clôture G0.5b | 30/11/2026 | B0 à B7 définitivement validés ; compléments : B0, attribution de « notation provisoire » (l. 873) corrigée vers le statut notationnel ; B1, l. 320 confirmée comme fibre d'opacité admissible au flot, contrôle de la l. 1831 maintenu ; B4, ρ et r de la l. 440 conservés (N0) ; B5, j_0 et 17 occurrences confirmés ; B6, X, G, T conservés dans la portée l. 769–790, X local N0, documentation en G0.5e sans objet structurant ; B7, NOTES_V5_17.md inclus dans la convention de qualification (G0.7) ; découvertes postérieures à G0.4 documentées sans modifier les références figées ; R-G0-15, R-G0-20, R-G0-22 ouvertes ; commit et push autorisés après réussite des contrôles, sans fusion dans `main` ; ouverture de G0.5c après clôture effective |
| B8 | 30/11/2026 | Options EA, DA, ΔA, limitées aux composantes internes : ε (unité, déformation, côté ε ∈ {−,+}, \epsilon local) conservés, distinction par type et contexte et non par la seule typographie, 19 occurrences de l'indice de côté documentées (DEC-05) ; D et D_{(φ,μ)} conservés ; Δτ_h et Δτ_j conservés sans identification ni relation postulée ; volets intervolumes en G0.5c ; niveaux historiques conservés ; contrôle de couverture élargi demandé |
| B9 | 30/11/2026 | Conservation des composantes internes résiduelles ; B9.1 titre l. 571 qualifié « Transport attendu de l'historicité structurelle ordinale » ; B9.6 « paire miroir A » conservée (A étiquette de témoin, vérifié) ; étiquettes B et C du même tableau conservées par application de B9.6 (DEC-11) ; B9.9 K = 7 remplacé par « jusqu'au septième Kairos » (borne d'exploration, 3 sites) ; S orbitale N0 ; i_k^* conforme à la l. 1298 ; B9.11 COL-O-01, COL-SYN-07, COL-LOC-02 confirmées ; clôture de G0.5b |
| C1 | 30/11/2026 | Option B : résolution d'observation du volume I notée \mathfrak r ; ρ_X, ρ_int et abréviation B4 conservés ; objets distincts ; définition, portée et raffinements inchangés ; propagation aux 395 occurrences rattachées (réconciliées avec G0.4) ; d_{\mathfrak r} (S3) ; indice \mathfrak r pour l'application globale de S4, symbole en G0.5d ; aucun remplacement global de ρ ; X022–X026 inchangées ; macro sémantique en G0.6 ; COL-RHO-01 N3 historique |
| C2 | 30/11/2026 | Option A : \mathfrak X conservé (domaine déclaré de réalisations soumises à comparaison observationnelle), \mathcal X conservé ; quatre déclarations doubles alignées sur une définition de référence en annexe G ; livre III l. 132 conforme à S1, non modifié ; spécialisations locales préservées ; X043, X044 UNK, X010, X011, X026 conditionnelles ; C4 non anticipé ; macro en G0.6 ; COL-X-01 N4 historique ; complément C1 : « résolution d'observation » désignation de référence, déclarations formelles et tables harmonisées sans remplacement lexical systématique |
| C3 | 30/11/2026 | Option A : \mathfrak B (volume I) et \mathcal B (volume II) conservés ; X016 ID candidate maintenue (ni non-identité déclarée, ni identité préjugée, domaines d'exécutabilité inchangés) ; monoïdes conservés (déjà notés \mathfrak M dans les deux volumes, X013 ID établie) ; aucune relation créée ni requalifiée ; compléments : C2, l. 132 et spécialisations locales validées ; C1, l. 356 et 1385 du livre III au contrôle éditorial de G0.7 |
| C4 | 30/11/2026 | Option A : « présentation état–loi » désignation de référence au volume I, qualification selon B1 (définitions, énoncés, titres, tables, passages à deux notions), terme seul en portée locale ; « présentation plastique », « à loi figée » préservées ; « équivalence de présentations état–loi » hors portée de K ; X042 DIST ; S1, S4, C2, R-G0-17 préservées ; 48 emplois classés (7 faux positifs) ; identifiants LaTeX préservés ; COL-PRES-01 N3 historique |
| Complément C4 | 30/11/2026 | Sens général de « présentation » conservé (annexe L l. 345, 348, 361, 518 ; livre III l. 50), sans restriction à l'état–loi ; trois usages distingués (général, état–loi, formel du volume II) ; déclarations de \mathfrak X (annexe G l. 47, 869) selon C2 sans mention des présentations, sans exclusion (catégorie mobilisée en annexe L l. 348–363, couverte) ; classement des 48 occurrences et 13 sites validés ; 7 faux positifs documentés |
| C5 | 30/11/2026 | Option B : « non-commutativité des Kairos » (livre I l. 1380, table des énoncés l. 27) ; prop:t1-historicite-structurelle conservé ; désignations du volume II préservées ; X033, X034 DIST ; aucune implication, équivalence ni spécialisation ; filiation admise dans les commentaires existants ; COL-HIST-01 N3 historique |
| C6 | 30/11/2026 | T1, V1, E1, L1 : « profondeur événementielle » pour k (volume II, comptée en nombre de Kairos, sans élargissement ; définition inchangée ; équivalence comportementale préservée) ; « profondeur de séparabilité » conservée (volume I) ; règle B1 ; k, r, ℓ_{c,𝔅,𝔯} conservés ; S6, X036, X037, R-G0-18 maintenues ; aucune relation entre profondeurs ; complément C4 : rédaction indicative de l'annexe L l. 348 validée ; COL-DEPTH-01 N3 historique |
| C8 et C10 | 30/11/2026 | S-B : paramètre de sonde \mathfrak u et domaine \mathfrak U (livre III : 53 u et 28 Ω ; livre II l. 1822–1827 : 4 u, rattachement établi par le livre III l. 333–339, signalé) ; R-B : cartes de réponse des annexes H–K notées \mathcal Q (72 occurrences, décorations préservées, indice \mathfrak r) ; \mathcal G_{Ω,ρ} rattaché au domaine des sondes ; u, u_max, u_1, u_⊥, Ω du volume II conservés ; trois niveaux S4 ; X020, X021, X026, X077 inchangées ; macros en G0.6 ; complément C6 : `main` l. 176 « profondeur de séparabilité » ; COL-OME-01 et COL-U-01 N3 historiques |
| Compléments C8–C10, C6 | 30/11/2026 | u du livre II l. 1822–1827 renommé \mathfrak u (périmètre définitif 57/105), renvoi anticipé vers le livre III ; COL-RESP-03 non résolue (G0.5d) ; \mathcal G_{Ω,ρ} → \mathcal G_{\mathfrak U,\mathfrak r} ; identifiants et autres usages conservés ; `main` l. 176 « profondeur de séparabilité » validé |
| C7 | 30/11/2026 | Option C : famille des frontières notée \mathcal F (34 occurrences, décorations et indice \mathfrak r, définitions par l'opérateur frontière conservées) ; Σ_ext supprimé sans nouveau symbole (6 occurrences examinées : aucune manipulation ensembliste, aucune dérogation) ; Σ conservé pour les coupes du volume II ; X076 DIST ; F-III.9, F-III.10 en G0.7 (régénération, correction graphique ou légende de raccord), R-G0-04 ouverte ; COL-SIG-01 N3 historique |
| Complément C7 | 30/11/2026 | Suppression de Σ_ext validée définitivement (rédactions indicatives) ; entrée de table de l'annexe H retirée en G0.7 ; Z_ext conservé sans identification ; R-G0-04 ouverte |
| C9 | 30/11/2026 | Option B : θ_D pour la composante scalaire commune de la trace dans la réduction diagonale de l'annexe C (18 occurrences sur 40) ; ϑ conservé au volume II et dans les compagnons ; Lean intégralement conservé, correspondance documentée ; ϑ de la dimension un (17) et des points d'axe (5) hors décision, soumis à l'auteur ; annexe D (θ) renvoyée à COL-THETA-01 (G0.5d) ; X075 DIST ; COL-VTH-01 N3 historique |
| Complément C9 | 30/11/2026 | BC-1 : dimension un (17) → θ, renommage ϑ = θ supprimé ; points d'axe (5) → θ^* = (θ_1^*,0) ; aucune réservation de θ_1 ; Lean conservé, correspondances fichier par fichier ; annexe D → COL-THETA-01 (G0.5d) |
| C11 | 30/11/2026 | Option A : T = (ℝ^d)^N conservé (volume II) ; absence d'espace des traces au volume I documentée ; X049, X061 inchangées ; décomposition non généralisée ; COL-T-01 N1 |
| Clôture G0.5c | 30/11/2026 | C1 à C11 et compléments définitivement validés ; contrôles du § 25 acceptés ; points résiduels non bloquants, repris en G0.5d ; niveaux historiques, références figées, relations candidates et indéterminées, réserves ouvertes maintenus ; commit et push autorisés sur `harmonisation/g0`, sans fusion dans `main` ; ouverture de G0.5d (D-A, D-B, D-C) |
| D-A1 | 30/11/2026 | T-A enrichie : triplet (T^*, g_app, \mathcal A_∞) du livre II conservé comme réponse particulière, raccord au livre III (l. 333–344, 𝔲) documenté sans symbole de résolution, triplet non présumé résolution admissible ; G-A : \mathcal R^{𝔅,𝔯} : 𝔛 → (\mathcal Y_𝔯)^{𝔅}, X ↦ (\mathcal R_X^𝔯(\mathcal H))_{\mathcal H∈𝔅}, codomaine sans symbole ni structure ; distinctions S4 et statuts X026, X027, X080 préservés ; R-G0-17 ouverte ; COL-RESP-03 non déclarée intégralement résolue (contrôle de typage, dossier G0.5d § 7, soumis à l'auteur) |
| Complément D-A1 | 30/11/2026 | P1 : constats du typage validés ; triplet conservé comme écriture particulière historique ; lectures d'exécution et quantités sur familles d'expériences distinguées ; raccord du livre III l. 333–344 à reformuler en G0.7 sans identité mathématique ; 𝔲 maintenu sans identité de rôle ; P2–P3 : R-G0-23 ouverte (typage incomplet, g_app et \mathcal A_∞ non définis, rôle de 𝔲, piste par restriction de l'application globale, contact soutenu, dépendance du verdict d'appropriation à l'état de référence) ; P4 : COL-RESP-03 volet notationnel arbitré, volet sémantique « documenté, non résolu — R-G0-23 », N2 historique ; G-A confirmée ; X026, X027, X080, R-G0-17 inchangées |
| D-A2 | 30/11/2026 | Θ-2 : θ_D conservé dans l'annexe C (C9), θ dans D, E, F et le livre II (114 occurrences, dont 45 indicées) ; conventions vectorielle / scalaire documentées ; construction diagonale identique, correspondance des variables scalaires (identité exacte conditionnelle), équations identiques pour le seul système forcé continu ; systèmes autonome, forcé continu et R2 distingués ; Θd-2 : (x_d, v_d, θ_d) conservé, d = découplage ; Θh-1 : θ trace et horloge (68 occurrences, dont 7 vectorielles) conservés, S2 préservée, qualifications G0.7 dans l'annexe F l. 740–744, 862 et près de l'annexe H l. 63 ; Θ0-1 : θ_∞ ≡ θ_0(g) documentée (B au repos, gw/β), égalités conditionnelles distinguées, θ_0 et θ_∞^± préservés ; niveaux N2 maintenus |
| D-A3 | 30/11/2026 | X-1 : χ conservé dans R2, H–K, livre III et volume II (χ_{ij}) ; convention scalaire / vectorielle de R2 documentée ; χ R2 ↔ χ H–K candidate (S2) ; \vec\chi sans correspondance nouvelle ; S-1 : usages de s conservés, distinctions S2 préservées (mécanisme, contenu, représentation, lenteur, persistance) ; S-2a : \mathbf s référence pour la synonymie livre II ≡ annexe F (6 \boldsymbol s de l'annexe F en G0.7), H–I et livre III préservés, harmonisation locale ; S-3 : s conservé aux deux volumes, B9.7 préservée ; Σc-1 : \mathcal S de l'annexe H → \mathcal C (l. 203, 293, 594, G0.7), désigné en toutes lettres, rôles préservés, aucune structure nouvelle ; contrôle G0.7 de l'hypothèse topologique de la l. 594 ; niveaux N2 maintenus ; aucune réserve nouvelle |
| D-A4 | 30/11/2026 | N-1b : désignations « Nerode » conservées dans les deux volumes ; classe complète = classe des continuations admissibles ; fibre, ρ_int, égalité des domaines et distinction équivalence / quotient / congruence préservées ; G0.7 : qualification au volume II l. 1150, renvoi dans l'annexe G, vérification de l'encadré ; H-EXEC non assimilée à l'égalité des domaines ; X028, X029 SPEC candidates ; N2 maintenu |
| D-A5 | 30/11/2026 | K-1, Kj-1, Ke-1 : \mathcal K_i, \mathcal K, K, K^*, \mathcal K (signatures, annexe J), K_e (annexe K) et matrices K_i (annexe A) conservés ; X007 GEN établie dans l'instanciation du noyau, sans identité universelle ; X008 DER candidate ; Lean : jumpStep, cascadeState, pas de définition nodale, aucun renommage ; N1 maintenu |
| D-B1 à D-B4 | 30/11/2026 | D-B1 : D, \mathcal D, Δ conservés ; annexe J D → D_r (12 sites, G0.7), non assimilé à l'ensemble de saut ; D conservé dans l'annexe K ; délais non unifiés ; D-B2 : dérogations Φ-1, k, r (raccord Lean de r par ScalarSystem, rP = r_P) ; C = b/(2a) → R_∞ (9 sites), niveau asymptotique sans statut de limite effective ; A, ε, X conservés ; correction x_A / X_A pour G0.5e ; hypothèse sur le graphe A au livre II retirée ; D-B3 : conservation groupée, \mathcal P contact / sonde sans correspondance candidate, X079 préservée ; D-B4 : ρ (R1), q, P / p, ≡ conservés, motif de COL-RHO-02 éteint par C1 ; a_1, a_2 du développement → a_g, a_x (7 sites), Routh–Hurwitz et Lean conservés ; niveaux N2 maintenus |
| D-C | 30/11/2026 | Conservations groupées COL-RHO-03, COL-RHO-04, COL-V-01, COL-E-01, COL-SYN-07, COL-LAB-01, COL-LOC-01, COL-LOC-03 ; Rb-1 : \widehat R référence de l'enveloppe, R_b → \widehat R au livre I (14 sites, G0.7), distinguée de R_∞ ; COL-SYN-04 : \mathcal G_N → \mathfrak G_N (livre I l. 764), correction typographique ; Ap-1 : def:D-appropriation référence documentaire (Lean), \mathcal A → \mathcal A_1 au livre II (3 sites), définition du livre II conservée, R001 et E6 non généralisées ; niveaux N0–N1 maintenus |
| Clôture G0.5d | 30/11/2026 | D-A, D-B, D-C définitivement validés ; contrôles des §§ 18–20 acceptés ; renvoi COL-OME-01 → D-A1 (sans décision nouvelle, N3 inchangé) ; dix ajouts dérivés acceptés ; anomalies A-G02-03, -09 à -13 « arbitrée, à appliquer ; non corrigée » ; R-G0-23 ouverte et non bloquante ; commit et push sur harmonisation/g0 |
| Clôture G0.5e | 30/11/2026 | Architecture de consolidation validée (champs historiques conservés, bloc consolidation_G05, états historique / cible / appliqué) ; statuts AMBIGUOUS et UNDEFINED maintenus jusqu'à G0.7 ; D-B4-COMPL (a_1, a_2 → a_g, a_x étendu au livre II, 12 occurrences) ; D-C-COMPL (relation interne de l'appropriation actualisée) ; X037 seule relation modifiée ; commit et push sur harmonisation/g0 ; G0.6 ouverte |
| Clôture G0.6 | 30/11/2026 | Architecture de génération validée (policy_G06.yaml + registre consolidé) ; canonical.yaml référentiel canonique ; notation_canonique du registre laissé vide (champ vide ≠ absence de notation canonique) ; cinq macros supplémentaires validées, rôle strictement notationnel ; conventions de nommage, de groupement et de classe des relations ; statut conservee_sans_arbitrage (128 objets, non présentés comme arbitrés) ; contrôles LaTeX validés (89 + 3, trois moteurs) ; commit et push autorisés ; préparation de G0.7 (plan, lot technique initial) sans transformation avant validation |
| Plan G0.7 | 30/11/2026 | Lots L0–L6, ordre et dépendances validés ; ρ : L1 306, L2 89 ; expressions conjointes dans un même lot ; contrôles intermédiaires propres à chaque lot ; macros dédiées pour les notations remplacées, macros de famille pour les écritures nouvelles de L5, écritures non concernées conservées, LaTeX direct pour les notations locales ; aucune refactorisation générale ; L0 mode (a) autorisé ; rétro-substitution par site pour les substitutions pures, contrôle différentiel du sens ailleurs ; L5 : compléments définitionnels et corrections mathématiques distingués, site de S5 à confirmer, A-G02-15 exclue ; LuaLaTeX : R-G0-24, non bloquante ; pdflatex moteur de référence |
| Clôture L1 | 01/12/2026 | Résultat de L1 validé sans compensation de mise en page (317 sites, 306 ρ, 3 écritures nouvelles, 17 sites rédactionnels, 89 ρ réservés à L2, volume II 41 → 42 pages) ; `main.tex` l. 171 conservée ; E11–E13 vérifiés (§ 10.5) ; correction du générateur G0.4 validée ; trois niveaux de référence documentés (g0-baseline, commit de départ du lot, état courant) ; commit et push autorisés ; L2 engagé sur le commit de L1 |
| Clôture L2 | 01/12/2026 | Résultat de L2 validé intégralement (312 sites, décomptes positifs, motifs de L1–L2 nuls, 10 sites rédactionnels, annexe H −4 lignes, H.3 en page 255), sans compensation de mise en page ; contrôle des lots clos sur leur état de clôture validé ; hypothèse topologique de l'annexe H consignée pour L5 (sans réserve nouvelle, sans rattachement à R-G0-19 ; contrôle conjoint à présenter avant intervention) ; commit et push autorisés ; L3 engagé sur le commit de L2 |
| Clôture L3 | 01/12/2026 | Résultat de L3 validé (R_∞ / \widehat R conjoints, 12 coefficients a_{g}, a_{x}, qualifications D-A2, correction du contrôle hors sites et du décompte de l'annexe H) ; étoiles du groupe C confirmées ; renvoi de la l. 1398 conservé (contexte scalaire identifiable) ; pages 170–179 sans compensation ; § 12 validé, T-1 retenue pour L5 (rédaction proposée au § 14, non appliquée ; aucune réserve nouvelle) ; commit et push autorisés ; L4 engagé sur le commit de L3 |
| Clôture L4 | 01/12/2026 | Résultat de L4 validé intégralement (46 sites ; C4, C5, B1, B2, B3, B5, B7, B9) ; deux étiquettes de section nouvelles ; 544 labels historiques préservés ; caractère non établi de l'inclusion \Hyb_{G_0} ⊆ \Hyb_{G_1} préservé ; groupe C et l. 1398 confirmés ; T-1 validée sur le fond, typage à corriger (I paramètres, Λ contenus scalaires, réponse composée) ; commit et push autorisés ; L5 engagé : S5 et T-1 soumis avant application |
| Clôture L5 | 01/12/2026 | T-1 validée et appliquée (lectures binaires ; Λ distinct de I ; S_𝒜 : I → Λ, \mathcal Q : Λ → {0,1}, f = \mathcal Q ∘ S_𝒜 ; aucune topologie sur \mathcal C) ; S5 validée et appliquée (dernière phrase réduite à la précision « ni contrôlabilité ni accessibilité mutuelle ») ; 19 autres sites validés ; A-G02-14 et A-G02-16 corrigées, A-G02-02, -05, -08 appliquées ; R-G0-16, -17, -20, -23 maintenues ; A-G02-15 ouverte, exclue ; script `G0_07_controls/zeta_inf_check.py` versé ; commit et push autorisés ; inventaire L6 à présenter avant toute intervention graphique |
| Clôture L6 et G0.7 | 01/12/2026 | Légendes de raccord F-III.9, F-III.10 validées (indices de l'annexe I et de l'annexe J), transitoires ; complément F-III.6 (note de travail IWS_1, D délai d'oubli) ; 15 figures intactes ; constats G-01 à G-05 sans correction ; R-G0-04 actualisée (provenance retrouvée pour F-III.3, F-III.9, F-III.10, reproductibilité non vérifiée), ouverte ; A-G02-01, 03, 07, 09, 11, 12 actualisées ; 29 collisions « appliquée en G0.7 » (champ etat_G07) ; dix difficultés maintenues ; reports § 19.4 validés, contrôle éditorial de l'annexe H l. 816 reporté en G0.9 ; commit et push autorisés ; préparation de G0.8 ouverte |
| Plan G0.8 | 01/12/2026 | Clôture de G0.7 actée (`23acd16`) ; plan validé (quatre phases) ; références IWS `23acd16f00b3…`, iws-lean `e9fb1a6728e4…` (tag annex-d-certified-v4.36.0), identifiants complets dans les livrables ; deux dimensions combinables (statut : établie, conditionnelle, non formalisée, indéterminée ; écart : aucun, notation seule, différence de portée, divergence scientifique potentielle) et nature de l'élément Lean ; A-G02-15 ouverte, comparaison avec quad_cancel pour arbitrage distinct ; documentation Lean recensée sans écrasement ; annexe G recensée sans formalisation ; lecture seule |
| Clôture G0.8-a | 01/12/2026 | Inventaire validé (36 correspondances, 59 lignes, 51 éléments Lean distincts, 53 couples) ; certification antérieure et contrôles G0.8 séparés ; références Git vérifiées automatiquement ; LX-03 indéterminée ; LX-22 établie avec divergence potentielle ; LX-02 conditionnelle, portée limitée à la loi de réinitialisation (notation seule), restriction à C documentée ; A-G02-15 transmise à un arbitrage distinct (dossier en G0.8-b), ouverte ; trois propositions documentaires Lean pour G0.8-d ; copies tex/ conservées ; couverture de l'annexe G validée ; commit et push autorisés ; G0.8-b engagée |

## Réserves

| Id | Description | Statut | Échéance / décision |
|---|---|---|---|
| R-G0-01 | Plan § 2.3 : trois commits qualifiés d'« arbres » | Corrigée par erratum E1 (`ERRATA_PLAN_G0.md`) | — |
| R-G0-02 | Compilations de référence impossibles dans l'environnement initial | Clôturée | — |
| R-G0-03 | `latexmk` du `PATH` relève de MiKTeX | Traitée : chaîne de référence TeX Live 2026 documentée (manifeste § 3.4) | — |
| R-G0-04 | Provenance des figures : inconnue ou seulement candidate pour 4 figures de II et 5 de I (G0.0). **Actualisation G0.7 (01/12/2026, recherche par empreinte, lecture seule)** : provenance **retrouvée** pour 3 figures du volume I, identiques octet pour octet à des sorties versionnées de `IWS_1` (commit `4240233`) : F-III.3 `figure_separabilite_budgets.png` = `IWS_1/output_theory/fiii3_stabilite.png` (sha256 `a112cd8b…b5041`, générateur `fiii3_stabilite.py`, `savefig` l. 224 ; sortie et générateur versionnés au commit `9944ea8`) ; F-III.9 `figure_frontiere_reponse.png` = `output_theory/fiii9_frontiere.png` (`c22285ab…20a85`, `fiii9_frontiere.py`, l. 320 ; commit `1f11408`) ; F-III.10 `figure_raccord_frontiere.png` = `output_theory/fiii10_raccord.png` (`a24918f3…e4e27eb`, `fiii10_raccord.py`, l. 235 ; commit `652e37f`). **Reproductibilité non vérifiée** : générateurs non exécutés, aucune régénération en G0.7. Restent sans source : `figure_trois_seuils.pdf`, `figure_duree_appropriation.pdf` (volume I) ; `reachability_joint_N9.png`, `margin_first_crossing_N9.png` (volume II) ; candidats seulement pour 4 autres figures du volume II. Légendes de raccord transitoires pour F-III.9 et F-III.10 (L6) | **Ouverte** | régénération éventuelle hors G0.7 (dépôt `IWS_1`) |
| R-G0-05 | `make_fig_walls_control.py` l. 42 ; PNG de `make_fig_recursive.py` non produit | Reportée | G0.7 |
| R-G0-06 | `planche_I_sillon.tex` sans préambule | Reportée | G0.7 |
| R-G0-07 | Volume II : 8 avertissements hyperref | Conservée, cosmétique | — |
| R-G0-08 | README Lean : ventilation 901 pour 905 audités | Reportée, sans intervention Lean | G0.8 |
| R-G0-09 | Volume II : 19 labels seulement ; 37 % des occurrences sans label pertinent | Amélioration documentaire, non bloquante | G0.7 (B3) |
| R-G0-10 | Lecture partielle du volume I en G0.2 (couverture 35 %) | Levée en G0.2bis (lecture intégrale journalisée) | Validation G0.2bis |
| R-G0-11 | Motifs de fichier non ancrés dans les sélecteurs de G0.2 | Corrigés en G0.2bis, effet documenté | — |
| R-G0-12 | 50 clés à usage ambigu partiellement non rattachées | Instruite en G0.4 (50/50 rattachées à une collision) | Arbitrages G0.5 |
| A-G02-01 à 15 | Anomalies sémantiques (détail dans `RESERVES.md`) ; 01 instruite (C2), 03 et 08 instruites en G0.3 (R001, R002), 07 requalifiée, 14 instruite (D2), 15 nouvelle (annulation exacte en m₂) | Ouvertes, non corrigées | Auteur |
| R-G0-13 | Registre du volume II sans entrées pour Q, M, Γ, D cités par renvoi | Traitée (E5) | — |
| R-G0-15 | Appartenance du noyau à \Hyb (réserve de recherche du volume II) | Ouverte, recherche | Auteur |
| R-G0-16 | Reset de pression : portée R2 ; équivalence retenue seulement sur le cycle au repos de l'annexe E (S7) | Maintenue | Auteur |
| R-G0-17 | (P4) de l'annexe K semble supposer l'identité des exécutions établie par le lemme K (S4) | Consignée ; théorème non modifié | Auteur |
| R-G0-18 | Correspondance éventuelle entre complexité des histoires et nombre de Kairos traversés (S6) | Recherche ; aucune démonstration | Auteur |
| R-G0-19 | Raccord formel entre R2 et le cadre observationnel des annexes H–K (S2) | Recherche ; aucune démonstration | Auteur |
| R-G0-20 | Couverture des bords gauches de cascade par l'invariance d'admissibilité ; forme du domaine hybride et « phase de flot » non précisées (S5) | Ouverte ; faible | Auteur |
| R-G0-21 | Références LaTeX non résolues signalées dans le volume I (compilation locale, non vérifiée ici ; G0.0 : 0 non résolue) ; contrôle étendu aux renvois introduits par G0.5 (B2, B3) | Ouverte ; documentaire | G0.7 (compilation propre, comparaison avec G0.0) |
| R-G0-22 | Nature de la relation \Hyb_{G_0} / \Hyb_{G_1} (inclusion de catégories, foncteur, projection ou quotient) ; transfert de G_0 à G_1 de la condition de préservation des exécutions (B3) | Ouverte ; recherche | Auteur |
| R-G0-23 | Raccord entre lectures d'exécution et quantités expérimentales dérivées de familles de réponses (triplet T^*, g_app, \mathcal A_∞ ; rôle de 𝔲 ; contact soutenu ; état de référence du verdict d'appropriation) (D-A1) | Ouverte ; recherche ; non bloquante | Auteur |
| R-G0-24 | Point d'entrée LuaLaTeX du volume I en échec avant G0.7 (`selnolig` sans `fontspec`) ; non-régression constatée après L0 | Ouverte, technique, non bloquante | pdflatex moteur de référence ; non corrigée en L0 |
| R-G0-14 | 33 correspondances candidates et 3 indéterminées | Ouverte | Auteur (G0.3 → G0.5) |

Aucune réserve n'est bloquante en l'état. A-G02-03 (appropriation), A-G02-10 et A-G02-13 (variantes notationnelles) ainsi que R-G0-12 (usages ambigus) conditionnent la lecture de G0.3.

## Prochaine action

G0.8-b : classement détaillé des écarts et dossier A-G02-15 (`G0_08_lean_report.md` § 10, `G0_08_dossier_A-G02-15.md`), à présenter avant toute intervention corrective. G0.8-d non engagée ; aucune modification de `iws-lean`. G0.9 non ouverte.
