# G0.8 — Raccord documentaire avec Lean : plan, inventaire préliminaire et contrôles

**Statut :** plan **validé le 01/12/2026** (§ 7) ; G0.8-a engagée en lecture seule. G0.9 n'est pas ouverte.

**Corpus de référence :** manuscrits harmonisés à la clôture de G0.7 (`harmonisation/g0`, commit `23acd16`) ; registre, référentiel et catalogue G0.5e–G0.7.

**Formalisation :** `iws-lean` au commit gelé `e9fb1a6`, tag `annex-d-certified-v4.36.0`, Lean 4.36.0. Dépôt propre, lu sans modification ni recompilation ; 64 fichiers `.lean` (`Core`, `AnnexC`, `AnnexD`, `Analysis`, `Interop`, `Vendor`).

## 1. Objectif et principes

Documenter, objet par objet, le rapport entre le corpus harmonisé et la formalisation existante. Le but est que le travail Lean futur emploie les bons objets, sans déstabiliser les annexes A, C et D.

- **Aucune bijection imposée :**
  - une construction Lean peut représenter plusieurs objets du manuscrit, ou une spécialisation ;
  - un objet du manuscrit peut n'avoir aucun équivalent.
- **Aucun renommage** de théorème ou d'identifiant Lean pour des raisons notationnelles. Les écarts de notation (ϑ contre θ_D / θ / θ₁, a₂ du développement contre a_x…) sont documentés, non corrigés.
- **Aucune extension du périmètre certifié :** un résultat démontré sous hypothèses (D⁺, P, restriction ζ < 1, ϑ* > 0, flot seulement…) reste énoncé avec ses hypothèses ; un énoncé numérique (`[PROP-NUM]`) n'est pas présenté comme démontré.
- **Lecture seule** de `iws-lean` dans toutes les phases ci-dessous. Toute proposition de modification (README, liens vers le registre) fera l'objet d'une validation distincte. En cas d'autorisation, il faudra : reconstruire avec les dépendances figées, refaire l'audit des axiomes, comparer signatures et définitions. Sans modification, on documente le bilan de référence sans revendiquer de nouveau build.

## 2. Catégories de correspondance

| Catégorie | Définition | Exemple attendu |
|---|---|---|
| **établie** | même objet, mêmes hypothèses, au changement de notation près | `IsAppropriated` ↔ def:D-appropriation (A₀, A₁) |
| **conditionnelle** | coïncidence sous une condition explicite (domaine, régime, représentation) | garde `P_i = Θ` ↔ `P_i ≥ Θ`, coïncidence sur `C` seulement |
| **non formalisé** | objet du manuscrit sans construction Lean | annexes B, E, F, G–L ; livre III ; volume II ; R2 |
| **différence de notation sans différence mathématique** | même objet, symbole ou nom différent | ϑ (Lean) ↔ θ_D (annexe C, groupe A) ; `rP` ↔ r_P ; `zetaInf` ↔ ζ_inf |
| **différence effective de portée** | Lean démontre un énoncé plus faible, plus fort ou restreint | Hopf : condition spectrale seule ; « transcritique » sans variété centrale ; ζ < 1 pour l'équivalence d'existence |
| **divergence scientifique éventuelle** | énoncés incompatibles ou correction en cours | annulation exacte des termes en m₂ (`quad_cancel`) contre « s'annulent presque » (A-G02-15, ouverte, exclue de G0.7) |

## 3. Inventaire préliminaire (lu dans le README et les sources, à confirmer en G0.8-a)

| # | Objet du corpus (registre) | Lean (fichier, identifiant) | Catégorie pressentie | Remarques et reports |
|---|---|---|---|---|
| 1 | Opérateur de Kairos \mathcal K, saut sélectionné (I.CORE.KAIROS_OPERATOR) | `Core/NonExplosion/JumpMechanics.lean` : `jumpNode` (l. 107), `jumpStep` (l. 468), `jumpStepV` ; `fullJumpStep` (`HybridContinuation.lean`, `WellPosedness.lean`) | conditionnelle | D-A5 : aucune définition nodale ; sélection `P_i = Θ` (Lean) contre `P_i ≥ Θ` (livre I), coïncidence sur `C` (README l. 127–131) |
| 2 | Reset de pression (I.CORE.PRESSURE_RESET) | `jumpStep z Θ rP` : pression du nœud sélectionné → `rP * Θ` | conditionnelle ; notation | S7 appliquée en L5 : r_P Θ est la spécialisation au seuil de r_P P⁻ ; la correspondance Lean est celle de la spécialisation ; R-G0-16 (R2) hors Lean |
| 3 | Cascade K^* (II.HYB.CASCADE_MAP, volume II) | `cascadeState` (l. 543), `thresholdSet_cascadeState_eq_empty_of_le_N` | conditionnelle | D-A5 : X008 candidate ; objet du volume II, cascade du noyau du volume I côté Lean |
| 4 | Exécution hybride, domaine hybride, unicité (annexe A) | `IsCaratheodoryExecution`, `hybridDomain`, `exists_unique_caratheodoryExecution` | portée | unicité pour les exécutions de Carathéodory et sur le domaine hybride valide ; `FlowAdmissible` (états de C) |
| 5 | Diagonale \mathcal D, θ = (θ_D, θ_D) (I.C.INTERNAL_DIAGONAL ; C9 groupe A) | `AnnexC/Reduction.lean` : `ιD` (l. 201), `field6_ιD`, `DiagonalInvariance.lean` | notation | C9 : correspondance θ_D ↔ ϑ établie **fichier par fichier**, non globale |
| 6 | Système scalaire réduit (x, v, ϑ) ; dimension un (C9 groupe B : θ) | `AnnexC/ScalarSystem.lean` (`ScalarParams`, `field`, `jac`), `BranchSlope.lean`, `ScalarSymmetry.lean` | notation ; portée | Lean ϑ ↔ θ (groupe B) ou θ_D (réduction diagonale) selon l'usage : **à établir par fichier** ; restriction ϑ* > 0 avec forçage |
| 7 | Points d'axe θ^* = (θ₁^*, 0) (C9 groupe C) | `AnnexC/PlanarSystem.lean`, `Symmetry.lean` : `unstable_axisPt_of_transverse` | notation | θ₁^* (manuscrit) ↔ première composante `ϑ` (Lean) |
| 8 | r = ‖τ‖, k = α/β, Λ_q (I.C.AMPLITUDE_FACTOR, I.C.PARALLEL_STIFFNESS) | `ScalarSystem.lean` ; `AnnexC/FrozenTrace.lean` : `LambdaQ lam k q x` (l. 44), appelé avec α/β | établie ; dérogations D-B2 | dérogations k et r conservées (COL-K-01, COL-R-01) ; `rP` = r_P |
| 9 | Système forcé de l'annexe D, trace θ (D-A2) | `AnnexD/ForcedSystem.lean` (Lean : ϑ) | notation | D-A2 : θ (manuscrit) ↔ ϑ (Lean) ; identité θ (D–F) ↔ θ_D (C) conditionnelle (COL-THETA-01, difficulté maintenue) |
| 10 | Jacobien, jeu de Routh–Hurwitz a₂, a₁, a₀ (I.C.EQUILIBRIUM_JACOBIAN) | `AnnexD/ForcedBranch.lean` : `charCoeffs_pos_of_resistant`, `routhHurwitz_gap_eq` ; `ScalarSystem.lean` : `charCoeffs_jac_equilibrium` | établie | D-B4 : jeu conservé au manuscrit |
| 11 | Coefficients du développement a_g, a_x (I.D.BRANCH_EXPANSION_COEFFS) | `AnnexD/QuadraticTerm.lean` (docstring : `a₂ = m₁ A`, `a_xx`, `a_xg`, `a_gg`) ; `GxCrit`, `GgCrit` (`ResistantBranch.lean`) | notation | [CONSTAT] le commentaire Lean écrit **a₂** pour le coefficient noté a_x au manuscrit depuis L3, homonyme du a₂ de Routh–Hurwitz (COL-SYN-10) : différence documentaire, aucun renommage |
| 12 | Branche résistante, c₁ = −w/α, c₂ (A-G02-14) | `ResistantBranch.lean` : `hasDerivAt_xRes` (xRes' = −w/α) ; `QuadraticTerm.lean` : `c2`, `c2_eq_closed`, `c2_pos` | établie (valeurs exactes) ; numérique `[PROP-NUM]` | c₁ = −2,1779, c₂ = 0,3220 corrigés en L5 ; Lean ne certifie pas les décimales |
| 13 | Annulation des termes en m₂ (A-G02-15) | `quad_cancel` (A c₁ + B = 0) | **divergence éventuelle** | Lean démontre l'annulation exacte ; le manuscrit dit « presque » (annexe D l. 793, 819 ; livre II l. 488–490 ; annexe F l. 337). A-G02-15 ouverte, exclue de G0.7 : à documenter, non à corriger en G0.8 |
| 14 | Seuil de compétition ζ_inf (A-G02-16) | `AnnexD/CompetitionThreshold.lean` : `zetaInf`, `psiComp`, `exists_amplitude_iff`… | établie depuis L5 | le manuscrit suit désormais Lean (infimum, ζ < 1). [CONSTAT] le README Lean (« Écarts et corrections signalés ») décrit encore l'état antérieur du manuscrit : **report documentaire** |
| 15 | Appropriation, T^* (I.D.APPROPRIATION ; livre II \mathcal A_1) | `AnnexD/Appropriation.lean` : `IsAppropriated` (l. 64), `minExposure`, `HasAutonomousOmega` | établie (définitions) | D-C : def:D-appropriation référence ; livre II écrit \mathcal A_1 depuis L2 ; R001 et E6 (équivalence conditionnelle) ; la notion d'attracteur reste une hypothèse |
| 16 | Perte de stabilité, Hopf, g_H (annexe D) | `Analysis/HopfSpectral.lean` : `hopf_spectral_condition` | portée | condition spectrale seule ; g_H = 0,1285 `[PROP-NUM]` |
| 17 | Bifurcation transcritique (annexe D) | `ExchangeStability.lean` : `transcritical_bifurcation` | portée | au sens de la structure locale et de l'échange de stabilité, sans variété centrale |
| 18 | Extinction globale, ζ < 1 (annexe C) | `GlobalExtinction.lean`, `NetworkExtinction.lean` | portée | λ = 0, ζ < 1 ; transport au flot homogène |
| 19 | Application globale de réponse, cadre observationnel G–L, livre III, volume II | — | non formalisé | annexes G–L non formalisées (C1, C2) |
| 20 | Annexes B, E, F (bornitude, R2, mémoire vectorielle) | — | non formalisé | R2 non formalisé (S7, R-G0-16) |

**Constats transversaux préliminaires :**
- **Copies `tex/` de `iws-lean`.** Copies des annexes A–L, datées du commit `4bebae9` (23/09/2026), qui diffèrent déjà de `g0-baseline` (par exemple 896 lignes pour l'annexe D). Le README y renvoie par numéro de section. Ce sont des instantanés antérieurs : la correspondance documentée en G0.8 portera sur le **corpus harmonisé**, et la dérive des copies sera consignée, sans mise à jour.
- **ϑ dans Lean.** Lean emploie ϑ pour plusieurs objets que le manuscrit distingue (θ_D, θ, θ₁^*, trace forcée). Conformément à C9, aucune identité d'objets n'est déduite de l'emploi d'un même nom.

## 4. Phases proposées

| Phase | Contenu | Livrable | Modification de `iws-lean` |
|---|---|---|---|
| **G0.8-a — inventaire** | Pour chaque objet formalisé, lire la définition réelle, la signature, les hypothèses et le statut au commit `e9fb1a6`. Rattacher l'objet à son identifiant sémantique du registre, à son symbole canonique (G0.6) et à son site dans le manuscrit harmonisé | `notations/lean_crosswalk.csv` : identifiant sémantique ; symbole canonique ; nom Lean qualifié ; fichier et ligne ; commit ; hypothèses ; catégorie (§ 2) ; site du manuscrit ; décision G0.5 ; remarque | aucune |
| **G0.8-b — classement et écarts** | Classer chaque correspondance (§ 2) ; documenter les reports D-A2, D-A5, D-B2, D-B4, D-C, C9, S7, A-G02-14, A-G02-15, A-G02-16 ; consigner les dérives documentaires (README, copies `tex/`, commentaires a₂) | `audits/G0/G0_08_lean_report.md` | aucune |
| **G0.8-c — objets de G** | Recenser les objets de l'annexe G (histoires, classes admissibles, résolution, lectures, équivalence, application globale de réponse), leurs dépendances sur le noyau et des conventions de nommage proposées, **sans écrire de formalisation** | section du rapport | aucune |
| **G0.8-d — propositions** (facultative) | Propositions documentaires pour `iws-lean` (lien vers la version du registre, mise à jour de la section « Écarts et corrections signalés », note sur les copies `tex/`) | texte soumis | **seulement après validation distincte** |

## 5. Contrôles

| Contrôle | Méthode |
|---|---|
| Existence des identifiants | chaque nom Lean du tableau est retrouvé dans les sources au commit `e9fb1a6` (fichier et ligne), par recherche textuelle sur `git show e9fb1a6:<fichier>` |
| Hypothèses | hypothèses relevées sur la signature réelle, non sur le README ; tout écart avec le README est signalé |
| Statuts | D, D⁺, P et N repris du README et vérifiés sur les énoncés ; aucun énoncé numérique classé « démontré » |
| Couverture | chaque objet du registre marqué « lean » (bloc `consolidation_G05`, catégorie `lean`) a une ligne dans `lean_crosswalk.csv` ; chaque report du § 20.4 de G0.5d et du § 7.3 de G0.5e est traité |
| Non-modification | `git -C iws-lean status` vide et HEAD `e9fb1a6` avant et après chaque phase ; aucun build revendiqué |
| Corpus | manuscrits, registre, catalogue et références figées inchangés par G0.8-a à c (G0.8 est documentaire) ; tests et non-régression rejoués |
| Reproductibilité | `lean_crosswalk.csv` produit par un script qui lit le commit gelé (`git show`), avec contrôle `--check` et test |

## 6. Points soumis à validation

1. Les six catégories du § 2 et leur emploi exclusif, une catégorie principale par ligne, plus des remarques.
2. Le champ `commit` du crosswalk fixé à `e9fb1a6`, toute évolution ultérieure de `iws-lean` relevant d'une nouvelle version du crosswalk.
3. Le traitement de A-G02-15 en G0.8 : documenter la divergence avec `quad_cancel` sans la corriger, puisque l'anomalie reste ouverte et hors G0.7.
4. Le traitement des copies `tex/` et du README de `iws-lean` : constat seulement en G0.8-b, propositions éventuelles en G0.8-d.
5. Le périmètre de G0.8-c : objets de G identifiés, sans formalisation.

## 7. Validation du plan (01/12/2026)

**Clôture de G0.7** actée au commit `23acd16` : contrôles finaux, actualisations de statut, provenance des figures et reports vers G0.9 validés ; réserves maintenues ; écart cosmétique de composition accepté.

**Plan.** Les quatre phases sont validées.

| Référence | Identifiant complet |
|---|---|
| IWS | `23acd16f00b3d86b1ad1973e7720682a12fbb1d6` |
| iws-lean (tag `annex-d-certified-v4.36.0`) | `e9fb1a6728e458ab14aee37560633c27c5dbea03` |

Les identifiants complets sont employés dans les livrables reproductibles. G0.8-a se fait en **lecture seule** de Lean : aucune modification, aucune recompilation.

**Catégories : deux dimensions combinables** (elles remplacent le § 2) :

| Dimension | Valeurs |
|---|---|
| Statut de la correspondance | établie ; conditionnelle ; non formalisée ; indéterminée |
| Nature de l'écart | aucun ; notation seule ; différence de portée ; divergence scientifique potentielle |
| Nature de l'élément Lean | définition (`def`, `abbrev`) ; structure ; fonction ; théorème ; lemme |

- L'existence d'une définition formalisée ne vaut pas démonstration d'une propriété.
- Aucune bijection n'est imposée : plusieurs correspondants Lean par objet sont admis, et réciproquement.
- La certification antérieure est distinguée des vérifications faites pendant G0.8.

**Points du § 6 :**
- **A-G02-15 :** reste ouverte. La comparaison avec `quad_cancel` est présentée pour un arbitrage scientifique distinct, sans modifier ni le manuscrit ni Lean.
- **Documentation Lean :** copies `tex/`, README (ζ_min / ζ_inf), commentaire a₂. Leur fonction est examinée avant toute proposition ; rien n'est écrasé ; les propositions documentaires sont séparées du code ; aucun renommage, aucune modification de preuve.
- **Annexe G :** les constructions sont recensées comme formalisées, partiellement couvertes ou non formalisées ; aucune certification n'est déduite de celle du noyau ; aucune formalisation n'est engagée.
