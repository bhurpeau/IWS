# Chantier G0 — Synthèse finale

**Statut :** document de clôture générale (G0.9-i), **validé le 01/12/2026**. Intégration selon `G0_09_integration_plan.md` (option A pour iws-lean) ; résultats au procès-verbal de publication (`G0_09_closure_report.md` § 18).

**G0 n'est pas l'achèvement scientifique d'IWS.** Le chantier a harmonisé les notations et consolidé un référentiel ; IWS reste un programme de recherche, avec les questions ouvertes du § 7.

**Objet du chantier.** G0 a harmonisé les notations des deux volumes d'IWS sous la primauté notationnelle du volume II (V5.17). Il a constitué un référentiel sémantique et notationnel versionné et raccordé ce corpus à la formalisation Lean, sans changement mathématique non autorisé.

**Le tag proposé `iws-notations-v1.0` identifie un corpus harmonisé et un référentiel notationnel consolidé. Il ne constitue pas une certification mathématique intégrale d'IWS.**

Pour le détail, ce document renvoie aux livrables de chaque phase : `PLAN_G0.md`, `STATUS.md`, rapports G0.0 à G0.9, `RESERVES.md`.

## 1. Références

| Référence | Identifiant | Rôle |
|---|---|---|
| IWS `g0-baseline` | `c74fa047171ff51e308f1855d8f636add2ac33ca` (tag ; release avec 4 PDF et `SHA256SUMS`) | base immuable ; position de `main` pendant tout le chantier ; après intégration, `main` avance par avance rapide jusqu'au commit de clôture G0.9-i (tag `iws-notations-v1.0`) |
| IWS `g0.1-inventaire-ref` | `05afddd8149d115a763dc72eb889c8aa607699ee` | inventaire lexical de début |
| IWS, clôture de G0.7 | `23acd16f00b3d86b1ad1973e7720682a12fbb1d6` | conventions appliquées (lots L0–L6) |
| IWS, lot A15 | `3bb8103c2f3eca0d6b9f61b862b045b51958de43` | correction scientifique A-G02-15 |
| IWS, lot H816 | `e40a243aa65c478664b997d0b5aa93e3a06a6b42` | dernière modification des manuscrits |
| IWS, état final contrôlé | `a914774ead64302fb38c9ef640387b320caa6851` (`harmonisation/g0`) | empreintes du manifeste final ; le commit de clôture G0.9-i s'y ajoute |
| iws-lean, certification | `e9fb1a6728e458ab14aee37560633c27c5dbea03` (tag `annex-d-certified-v4.36.0`) | référence de certification historique, inchangée ; le tag n'est pas déplacé |
| iws-lean, `main` | avant intégration : `e9fb1a6` ; après intégration (option A) : `ed3c5bd0fcb74874658c0d6f03c5bf61b5929b31`, par avance rapide | position de la branche principale, distincte de la certification : les commits postérieurs à `e9fb1a6` ne modifient que la documentation (README, commentaires) |
| iws-lean, documentation | `5aac567b…` (`g0.8-d/documentation`) ; `ed3c5bd0fcb74874658c0d6f03c5bf61b5929b31` (`g0.9/documentation`) | actualisations documentaires (README, commentaires) |
| IWS_minimality_package | `b1a9738` | lecture seule, non modifié |
| IWS_1 | `4240233` | lecture seule, non modifié |

Les empreintes des sources, des figures, du référentiel et des PDF compilés figurent dans `G0_09_final_manifest.md`.

## 2. Bilan notationnel

| Élément | Résultat |
|---|---|
| Inventaire lexical | début (G0.1) : volume I 11 697, volume II 3 605, compagnons 1 419 occurrences ; fin (G0.9-g) : 11 995 / 3 668 / 1 419 ; deux inventaires conservés (`G0_01_inventory/`, `G0_09_inventory/`) |
| Registre sémantique | 95 → 301 → 305 entrées (G0.2–G0.3), consolidé en G0.5e ; état final G0.9 : **306 entrées, 305 actives** (création de `I.H.ALIGNED_SCALAR_DOMAIN` ; `II.EFF.SUPPORT_REACH` décomposée, inactive) ; 17 objets avec état final appliqué ; 3 requalifications AMBIGUOUS → EXPLICIT (statut définitionnel seulement) |
| Table intervolumes | 88 relations (51 établies, 33 candidates, 2 indéterminées ; 2 relations intravolume) ; aucune identité intervolumes postulée |
| Collisions | 65 collisions historiques, toutes arbitrées (G0.5) : 29 appliquées (G0.7), 36 documentaires ; 1 collision documentaire supplémentaire après G0.7 (Λ, portées disjointes, COL-POST-G07-01) ; aucune bloquante |
| Décisions | journal de 51 entrées (S1–S7, B0–B9, C1–C11, D-A, D-B, D-C, A-G02-15-ARB…) |
| Référentiel canonique | 306 enregistrements, en trois couches (historique, arbitrage, état final) ; 16 macros sémantiques ; 20 motifs historiques de contrôle, tous à 0 dans le corpus final ; `NOTATIONS.md` régénéré |
| Application aux sources | 780 sites (G0.7, lots L1–L6) + 7 (A15) + 3 (H816) ; conformité de chaque lot sur son état de clôture et persistance des 98 corrections rédactionnelles vérifiées |
| Principe | primauté notationnelle et non mathématique du volume II ; aucune généralisation rétroactive d'un objet du volume I |

## 3. Bilan scientifique

**Corrections scientifiques appliquées.** Chacune a été arbitrée et contrôlée par recalcul ou par l'énoncé Lean correspondant.

| Anomalie | Correction | Lot |
|---|---|---|
| A-G02-14 | évaluations approchées c₁ ≃ −2,1779 et c₂ ≃ 0,3220 aux paramètres de référence ; résultat dépendant de l'annexe F | L5 |
| A-G02-15 | identité A c₁ + B = 0 ; annulation exacte des termes en m₂ ; forme close exacte c₂ = −ζc₁²/(3m₁A) (Lean : `quad_cancel`, `c2_eq_closed`) ; évaluations approchées 27,41 et −52,29 des contributions | A15 |
| A-G02-16 | seuil défini par un infimum ζ_inf(k), et non par un minimum ; énoncé d'existence aligné sur Lean | L5 |

**Corrections de portée et compléments définitionnels**, sans nouvelle hypothèse :
- **T-1** (annexe H) : corollaire de localisation des bascules restreint aux familles alignées et aux lectures binaires, frontière relative à Λ, inclusion ; synthèse alignée par H816 ; ∂A descriptif hors de ce cadre ;
- **S4** : application globale de réponse définie dans l'annexe G ;
- **S5** : définitions existentielles de Reach et Supp ;
- **S7** : écriture générale P⁺ = r_P P⁻ ;
- **D-A1** : raccord livre II / livre III sans identification du triplet ;
- **S3** : distance déclarée d_𝔯, locale.

Aucun arbitrage n'a été rouvert après sa validation.

## 4. Bilan de formalisation Lean

- **Certification inchangée** : `e9fb1a6`, tag `annex-d-certified-v4.36.0` ; annexes A, C et D formalisées.
  - Reproduit en G0.8-d : `lake build` réussi, **905 théorèmes** audités, axiomes `{propext, Classical.choice, Quot.sound}`, aucun `sorryAx`.
  - Sous-total documentaire de l'annexe D corrigé (124 → 128, R-G0-08) ; total inchangé.
- **Raccord** (`notations/lean_crosswalk.csv`) : 36 correspondances, 59 lignes, 51 éléments Lean distincts.
  - Statut : 26 établies, 3 conditionnelles, 6 non formalisées, 1 indéterminée (LX-03).
  - Écart : 18 aucun, 8 notation seule, 9 différence de portée, 1 divergence scientifique potentielle (LX-22), résolue dans le manuscrit par A15 (colonne `resolution`, diagnostic historique conservé).
  - Sites recalculés dans le manuscrit final (`lean_sites_final.csv`).
- **Annexe G** : aucune formalisation directe ; 4 couvertures partielles par des constructions du noyau ; aucune certification déduite (G0.8-c).
- **Iws-lean, modifications documentaires seulement** (README, docstrings de `QuadraticTerm.lean`) : contenu formel identique, contrôlé par lexèmes, déclarations et signatures ; copies `tex/` intactes ; aucun identifiant renommé.

## 5. Bilan technique et reproductibilité

- **Compilations finales** (pdflatex, TeX Live 2026, `SOURCE_DATE_EPOCH` fixé), toutes à 0 erreur et 0 renvoi ou citation non définis :

  | Document | Pages | Labels | Comparaison avec `g0-baseline` |
  |---|---|---|---|
  | Volume I | 309 | 525 | numéros identiques ; 306 pages à l'origine, +3 expliquées |
  | Volume II | 42 | 21 | 19 labels historiques aux numéros identiques |
  | Compagnons | 5 et 4 | — | identiques |

  Aucune compensation de mise en page.
- **Générateurs et contrôles** : toutes les sorties générées (registre consolidé, référentiel, catalogue, tables, état final) sont reproductibles (`--check`), et les générateurs sont idempotents.
  - Contrôles des lots sur leurs états de clôture ; contrôles numériques (`a15_check.py`, `zeta_inf_check.py`) ; contrôles du raccord Lean (`lean_doc_check*.py`, `lean_sites_check.py`).
  - **120 tests unitaires.**
- **Références historiques intègres** : tags, release (empreintes égales au manifeste G0.0), références figées `reference_95/301/305/E/F`, figures (0 modification), sources des compagnons (empreintes G0.0).
- **Constat historique** antérieur à G0 : le tag `annex-a-certified-v4.33.1` d'iws-lean existe en local mais pas sur `origin`. Il n'est pas publié dans le cadre de G0.

## 6. État final des anomalies, collisions et réserves

Le détail figure dans la section « État final G0.9 » de `RESERVES.md` et dans le champ `etat_G09` de `notations/collisions.yaml`. Chaque élément porte trois dimensions : état de résolution, effet sur la clôture de G0, traitement futur.

| Ensemble | État final | Bloquant pour G0 |
|---|---|---|
| 16 anomalies (A-G02-01 à 16) | 14 résolues ou corrigées ; 2 partiellement résolues (A-G02-02 : R-G0-20 ; A-G02-07 : volet catégorique) | aucune |
| 65 collisions historiques | 29 appliquées, 36 documentaires ; 10 difficultés : 1 levée pour l'énoncé (COL-SSTRUCT-01), 9 maintenues | aucune |
| Collision post-G0.7 | documentaire (Λ, portées disjointes) | non |
| 24 réserves (R-G0-01 à 24) | 9 résolues (dont R-G0-08 et R-G0-21) ; 3 partiellement résolues (R-G0-04, 09, 14) ; 12 ouvertes ou maintenues | aucune ; 7 non bloquantes acceptées (R-G0-04, 05, 06, 07, 09, 14, 24) |
| LX-03 | indéterminée | non |

Une réserve non bloquante acceptée n'est pas une réserve résolue.

**Signalements en entrée de G**, qui touchent des objets de l'annexe G nécessaires à la formalisation : COL-RESP-03 et R-G0-23 (lectures et réponse), COL-EQ-01 (équivalence observationnelle, X028, X029), R-G0-17 (application globale de réponse, P4).

## 7. Questions de recherche maintenues ouvertes

| Question | Référence |
|---|---|
| Apparition et nature des catégories hybrides ; relation \Hyb_{G_0} / \Hyb_{G_1} | R-G0-15, R-G0-22, A-G02-07, COL-HYB-01 |
| Équivalence des deux écritures du reset de pression hors du cycle au repos de R2 | R-G0-16, COL-SYN-08 |
| (P4) : deux présentations et application globale de réponse | R-G0-17 |
| Correspondance entre profondeur événementielle et profondeur de séparabilité | R-G0-18, COL-DEPTH-01 |
| Raccord formel entre R2 et le résumé lent H–K (χ, mémoires) | R-G0-19, COL-CHI-01, COL-S-01 |
| Compatibilité de l'invariance d'admissibilité et égalité Supp^{G_1}(C) = C | R-G0-20, COL-SUPP-01, A-G02-02 |
| Raccord entre les lectures d'une exécution et le triplet du livre II | R-G0-23, COL-RESP-03 |
| Rapport entre H-EXEC et l'égalité des domaines admissibles | COL-EQ-01 (X028, X029) |
| Identité exacte θ (D–F) ↔ θ_D (C) hors de la réduction homogène triviale | COL-THETA-01 |
| Structure topologique de l'espace des contenus survivants (aucune topologie posée) | COL-SSTRUCT-01 (hors G0) |
| Identité de `cascadeState` avec K^* (Lean) | LX-03 |
| 33 correspondances intervolumes candidates et 2 indéterminées | R-G0-14 |

Aucune de ces questions n'a été tranchée par G0. Aucune ne bloque la clôture du chantier notationnel.

## 8. Clôture proposée

- **Conditions du § 13 de `PLAN_G0.md`** : sources et commits de référence identifiés ; compilations initiales et finales documentées ; inventaire lexical et sémantique ; correspondances intervolumes justifiées ou inconnues explicites ; collisions arbitrées sous primauté du volume II ; registre, règles et documentation versionnés et cohérents ; corrections LaTeX vérifiées sans changement mathématique non autorisé ; figures conformes (réserves non bloquantes acceptées) ; raccord Lean et limites documentés ; aucun blocage pour G. Les éléments sont signalés, et aucun n'est bloquant.
- **Validés le 01/12/2026** : cette synthèse, le manifeste final, la mise à jour du README (`G0_09_controls/README_G09i.patch`, appliquée), le tag `iws-notations-v1.0`, la release et le plan d'intégration (`G0_09_integration_plan.md`, option A).
- **Trois périmètres distincts** : le corpus harmonisé (manuscrits des volumes I et II), le référentiel notationnel (`notations/`), et le périmètre certifié par Lean (annexes A, C, D ; `e9fb1a6`).
