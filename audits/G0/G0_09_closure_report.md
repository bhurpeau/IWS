# G0.9 — Rapport d'audit final et de clôture

**Plan :** `G0_09_plan.md` (validé le 01/12/2026, § 8).

**Phase G0.9-a : état de départ et inventaire des reports** (01/12/2026, lecture seule) — **validée et clôturée** (§ 6). Aucun fichier du corpus, du registre ni d'iws-lean n'a été modifié. G0.9-b engagée (préparation).

## 1. État de départ vérifié [CTRL]

État contrôlé : IWS `b4461e899de1f48b0e6e2cba4210d98852618562` (`harmonisation/g0`, plan G0.9 validé). Il ne diffère de `7bdacd5` (clôture de G0.8) que par `G0_09_plan.md` et `STATUS.md`.

### 1.1 Références

| Référence | Constat |
|---|---|
| `g0-baseline` | tag (local et `origin`) → `c74fa047171ff51e308f1855d8f636add2ac33ca` ; `main` (local et `origin`) = `c74fa04` |
| `harmonisation/g0` | `origin` = HEAD = `b4461e8` ; arbre propre ; `7bdacd5` ancêtre |
| Références figées | `reference_95` (`2588875`), `reference_301` (`3e837cb`), `reference_305` (`fcf132a`), `reference_E` (`fcf132a`), `reference_F` (`2703b44`) : **un commit chacune**, aucune modification ultérieure |
| États de clôture | L1 `c163919`, L2 `ee610fc`, L3 `86589f0`, L4 `e9cd7a7`, L5 `02edfd9`, L6 `23acd16`, A15 `3bb8103` : tous ancêtres de HEAD |
| Figures | 0 fichier modifié depuis `g0-baseline` (`Volume_I/fig`, `Volume_II/fig`) |
| iws-lean | HEAD `5aac567` (`g0.8-d/documentation`, local = `origin`) ; `main` et tag `annex-d-certified-v4.36.0` (local et `origin`) → `e9fb1a6` ; arbre propre |
| IWS_minimality_package | `b1a9738` (`main`), propre |
| IWS_1 | `4240233` (`main`), propre |

### 1.2 Contrôles reproductibles (exécutés à `b4461e8`)

| Contrôle | Résultat |
|---|---|
| `build_crosswalk.py`, `build_collisions.py` | code 0 ; aucun fichier modifié (arbre propre après exécution) |
| `consolidate_G05e.py --check` | OK : 177 objets consolidés, 320 éléments, 51 entrées du journal |
| `render_registry.py --check` | OK : 305 objets (42 cible arbitrée, 135 conservée arbitrée, 128 conservée sans arbitrage) ; 16 macros ; 20 motifs |
| `check_macros_latex.py` | conforme (pdflatex, lualatex, xelatex) |
| `check_notations.py` | conforme : 20 motifs à 0 |
| `check_notations.py --inventaire --ref c74fa04` | conforme. Sans `--ref`, l'inventaire « attendu » (avant G0.7) est comparé au manuscrit appliqué et donne 20 écarts : c'est le comportement prévu du mode, pas une régression |
| `etat_G07.py --check` | à jour : 65 collisions, 29 appliquées |
| `apply_G07.py --controler` | L1–L5 sur leurs clôtures, L6 sur `23acd16`, A15 : conformes |
| `audit_G07.py`, `zeta_inf_check.py` | conformes |
| `a15_check.py`, `lean_doc_check.py --applique` | sorties identiques aux sorties de référence |
| `build_lean_crosswalk.py --check` | à jour : 36 correspondances, 59 lignes |
| Tests unitaires | 106, OK |

Non exécutés en G0.9-a, et relevant de G0.9-g : la réextraction de l'inventaire lexical (`extract_symbols.py`, `check_coverage.py`, `check_regression.py`), qui écrit dans `G0_01_inventory/`. Elle sera faite sur le manuscrit final, dans un répertoire distinct.

### 1.3 Compilations de départ (copie hors dépôt de `b4461e8`, pdflatex, `SOURCE_DATE_EPOCH` fixé)

| Document | Codes | Pages | Erreurs | Non définis | Multiples | Over / Under | Avertissements | Labels |
|---|---|---|---|---|---|---|---|---|
| Volume I | 0 0 0 0 | 309 | 0 | 0 | 0 | 2 / 8 | 0 | 525 |
| Volume II | 0 0 0 | 42 | 0 | 0 | 0 | 0 / 0 | 8 (hyperref, R-G0-07) | 21 (19 historiques + 2 de G0.7) |
| `certification_huit_episodes_V2` | 0 0 | 5 | 0 | 0 | 0 | 0 / 3 | 1 | 11 |
| `transmission_profondeur_finie_V2` | 0 0 | 4 | 0 | 0 | 0 | 0 / 0 | 0 | 9 |

- Le PDF du volume II est identique octet pour octet à celui de l'état A15.
- Pages des compagnons conformes au manifeste G0.0 (5 et 4).
- Le détail des avertissements des compagnons par rapport à G0.0 relève de G0.9-g.

## 2. Couverture des 18 reports

**Légende :**
- *appliqué* : présent dans le manuscrit ;
- *à consolider* : à reporter dans le registre ou le référentiel ;
- *à faire* : aucune action engagée.

| # | Report | État réel au départ | Sous-phase |
|---|---|---|---|
| 1 | audit final (couverture, motifs, références, intervolumes, compilation, figures) | contrôles de départ exécutés (§ 1) ; audit final à refaire sur l'état final | G0.9-g |
| 2 | synthèse de l'annexe H l. 816 | **à faire** ; constat préliminaire au § 4.2 | G0.9-d |
| 3 | R-G0-08 (124 → 128) | cause identifiée ; branche `g0.9/documentation` validée, non créée | G0.9-e |
| 4 | raccord Lean avec l'état final ; référence de version au début de G | tableau historique à jour ; vérification des sites finaux à faire | G0.9-e, G0.9-i |
| 5 | classement des réserves maintenues | R-G0-04 à 06 : non bloquantes acceptées (décision du plan § 8) ; reste à classer | G0.9-f |
| 6 | sort des branches | à décider à la clôture | G0.9-i |
| 7 | T-1 (Λ, point de bascule, \mathcal Q(s), S_𝒜 : I → Λ, f = \mathcal Q ∘ S_𝒜, ∂A descriptif) | **appliqué** (L5 `02edfd9`, annexe H l. 581–622, table de notation l. 861) ; **à consolider** ; homonymie de Λ (§ 4.1) | G0.9-b |
| 8 | S5 (`II.EFF.REACH`, `II.EFF.SUPPORT`) | **appliqué** (L5) ; registre AMBIGUOUS, **à consolider** | G0.9-b |
| 9 | S4 / D-A1 (`I.K.CLASS_RESPONSE`) | **appliqué** (L5, annexe G) ; notation canonique déjà cible (\mathcal R^{𝔅,𝔯}) ; registre AMBIGUOUS, désignation « cas d'étude », **à consolider** | G0.9-b |
| 10 | désignations C4, C5, B1, B9 | **appliquées** (L4) ; registre et canonique encore sur les désignations antérieures (B1 « désignation provisoire », C4, C5), **à consolider** ; B9 : désignation du registre déjà conforme | G0.9-b |
| 11 | A-G02-14 | **appliqué** (L5) ; canonique de `I.D.RESISTANT_BRANCH` déjà sur −w/α et 0,3220 ; trace de décision absente (`decisions: []`), **à consolider** | G0.9-b |
| 12 | A-G02-15 | **appliqué** (A15 `3bb8103`) ; **à consolider** (`I.D.BRANCH_EXPANSION_COEFFS`, `I.D.RESISTANT_BRANCH`) | G0.9-b |
| 13 | A-G02-16 (ζ_min → ζ_inf) | **appliqué** (L5) ; registre, canonique et `NOTATIONS.md` encore en ζ_min(k) (`I.D.EFFECTIVE_WRITE_RATE`), **à consolider** | G0.9-b, G0.9-c |
| 14 | régénération du référentiel et de `NOTATIONS.md` | **à faire** (`render_registry --check` conforme à l'état actuel, non actualisé) | G0.9-c |
| 15 | reports sémantiques (R-G0-16, 17, 20, 23 ; topologie de \mathcal C) | ouverts, sans action ; à classer | G0.9-f |
| 16 | collisions et anomalies | collisions : `etat_G07` (29 appliquées, 36 documentaires) ; anomalies A-G02-01, 03, 07, 09, 11, 12 actualisées en G0.7 (§ 20.4), A-G02-14, 15, 16 corrigées ; **état final à consigner** (`etat_G09`) | G0.9-f |
| 17 | R-G0-05, 06, 07, 09 | R-G0-05, 06 : non bloquantes acceptées ; R-G0-07, 09 : à classer ; aucune régénération | G0.9-f |
| 18 | rapport de clôture, registre final, README, tag proposé | à faire | G0.9-i |

[CTRL] Reports validés en G0.7 (§ 19.4) déjà traités avant G0.9, et donc non repris comme actions :
- état des 29 collisions : champ `etat_G07`, l'historique `etat_G05e` étant conservé ;
- statut des six anomalies appliquées (§ 20.4) ;
- R-G0-04 actualisée (§ 20.3).

Aucun report validé n'est absent du tableau.

## 3. Entrées du registre à créer ou actualiser (proposition pour G0.9-b ; rien d'appliqué)

**Mécanisme proposé :**
- un bloc `etat_final_G09` par objet ;
- les champs historiques et le bloc `consolidation_G05` ne sont pas modifiés ;
- chaque élément cite sa décision, son lot de clôture et son site final ;
- aucun identifiant n'est dupliqué ;
- aucune macro n'est créée : Λ, ζ_inf, \mathcal Q(s) restent des écritures LaTeX directes.

### 3.1 Création effective (1)

| Identifiant proposé | Objet | Définition appliquée | Origine |
|---|---|---|---|
| `I.H.ALIGNED_SCALAR_DOMAIN` | domaine scalaire des contenus alignés Λ | Λ = {s ∈ ℝ : s𝐮_1 ∈ \mathcal C}, topologie induite par ℝ (annexe H, `cor:H-localisation-bascules` ; table de notation) | T-1, L5 `02edfd9` |

Création **subordonnée à la décision sur l'homonymie de Λ** (§ 4.1). C'est le seul objet constitutif nouveau.

Ne sont pas des créations :
- le point de bascule (objet existant, voir § 3.2) ;
- \mathcal Q(s), ∂_Λ et la trace \mathcal Q^{-1}(1) (représentations, § 3.4) ;
- \Reach^{flow} (déjà recensé dans `II.EFF.REACH` ; S5 : « aucun nouvel objet constitutif »).

### 3.2 Précision ou correction d'une définition existante (10)

| Objet | Champ final proposé | Origine |
|---|---|---|
| `I.H.WRITING_MAP` | codomaine **S_𝒜 : I → Λ** (au lieu de I → ℝ) ; réponse préfixée f = \mathcal Q_{𝒫,𝔯} ∘ S_𝒜 | T-1 |
| `I.H.SWITCH_POINT` | définition du point de bascule : s_0 ∈ I tel que f n'est constante sur aucun voisinage relatif à I ; le cas S_𝒜(b) = s^⋆ (commutation unique) est conservé | T-1 |
| `I.H.APPROPRIATION_SET` | ∂A_{𝒫,𝔯} : statut **descriptif**, sans topologie sur \mathcal C ; corollaire T-1 restreint aux familles alignées et aux lectures binaires | T-1 (G0.7 § 18.9) |
| `I.K.CLASS_RESPONSE` | désignation « application globale de réponse » ; définition dans l'annexe G (\mathcal R^{𝔅,𝔯} : 𝔛 → (\mathcal Y_𝔯)^𝔅, sous H-EXEC et H-COMP) ; **requalification AMBIGUOUS → EXPLICIT proposée** | S4, D-A1, L5 |
| `II.EFF.REACH` | accessibilité définie existentiellement (union sur les exécutions admissibles issues de I sous \mathcal B, \mathcal B ∩ \Madm_x, G_1 seulement) ; **AMBIGUOUS → EXPLICIT proposé** | S5, L5 |
| `II.EFF.SUPPORT` | \Supp^{G_1}_{\mathcal B}(I) = I ∪ \Reach^{G_1}_{\mathcal B}(I), défini avant usage ; **AMBIGUOUS → EXPLICIT proposé** | S5, L5 |
| `I.D.BRANCH_EXPANSION_COEFFS` | A c₁ + B = 0 ; annulation exacte des termes en m₂ ; c₂ = −ζc₁²/(3m₁A), sous m₁A ≠ 0 ; c₁ = −2,1779 ; raccord LX-22 | A-G02-14, A-G02-15 (A15 `3bb8103`) |
| `I.D.RESISTANT_BRANCH` | trace des décisions A-G02-14 et A-G02-15 ; c₂ = 0,3220 noté comme évaluation numérique de la forme close | A-G02-14, A-G02-15 |
| `I.K.PRESENTATIONS` | désignation de référence « présentation état–loi » ; trois usages distingués (C4-COMPL) | C4, C4-COMPL, L4 |
| `I.CORE.STRUCTURAL_HISTORICITY` | désignation « non-commutativité des Kairos » ; les désignations du volume II restent inchangées | C5, L4 |

Les désignations (C4, C5, B1) sont rangées ici : elles précisent le nom de référence sans changer le contenu mathématique.

Sont aussi concernés, sans changement de contenu :
- `II.PRES.OPACITY_FIBRE_READOUT` et `II.OPAC.OPACITY_FIBRE` : « fibre d'opacité complète » et « fibre d'opacité admissible au flot » (B1). La mention « désignation provisoire » est retirée des champs finaux, et les deux objets restent distincts.
- `II.HIST.ORDINAL_HISTORICITY` (B9) : déjà conforme, seule la trace est ajoutée.

### 3.3 Changement de notation (1)

| Objet | Notation finale | Origine |
|---|---|---|
| `I.D.EFFECTIVE_WRITE_RATE` | ζ_min(k) → **ζ_inf(k) = inf_{x>0} Ψ_k** ; existence d'une amplitude active pour ζ < 1 ⇔ ζ ≥ ζ_inf(k) ; raccord LX-30 (`zetaInf`) | A-G02-16, L5 |

### 3.4 Nouvelle représentation d'un objet déjà recensé (2)

| Objet | Représentation | Origine |
|---|---|---|
| `I.H.RESPONSE_MAP` | abréviation \mathcal Q_{𝒫,𝔯}(s) = \mathcal Q_{𝒫,𝔯}(s𝐮_1), s ∈ Λ (famille alignée) | T-1 |
| `I.H.APPROPRIATION_SET` | trace \mathcal Q_{𝒫,𝔯}^{-1}(1) ⊆ Λ et frontière relative ∂_Λ \mathcal Q_{𝒫,𝔯}^{-1}(1) | T-1 |

### 3.5 Entrée historique à qualifier, sans création ni suppression

`II.EFF.SUPPORT_REACH` (AMBIGUOUS, `conservee_sans_arbitrage`) a été décomposée en G0.2bis en `II.EFF.SUPPORT` et `II.EFF.REACH`, mais elle subsiste au registre et au référentiel canonique, avec les mêmes notations.

Proposition :
- champ final « décomposée en `II.EFF.SUPPORT`, `II.EFF.REACH` ; sans contenu propre » ;
- identifiant conservé, pour ne pas rompre `reference_305` ni les sélecteurs ;
- exclusion des tables de notation finales pour éviter le doublon.

**Bilan :** 1 création (sous condition), 10 précisions ou corrections (dont **3 requalifications AMBIGUOUS → EXPLICIT** proposées et 2 changements de désignation), 1 changement de notation, 2 nouvelles représentations, 1 entrée historique à qualifier. La qualification de l'entrée décomposée (§ 3.5) est distincte des requalifications : son statut définitionnel historique (AMBIGUOUS) n'est pas changé, seul son état final (« décomposée ») est indiqué. Les traces sur les fibres (B1) et sur `II.HIST.ORDINAL_HISTORICITY` (B9) s'y ajoutent, sans changement de contenu.

## 4. Incohérences relevées

### 4.1 Homonymie de Λ : bloque la seule entrée Λ de G0.9-b

[CONSTAT] Le symbole Λ introduit par T-1 dans l'annexe H (domaine scalaire des contenus alignés, l. 587 et table de notation l. 861) est déjà employé dans les annexes C et D pour le facteur d'amplitude Λ(h), Λ_q(x), Λ_q(x;k) (`I.C.AMPLITUDE_FACTOR`, canonique `conservee_arbitree`, D-B2, D-B4).

[CTRL] La note T-1 de G0.7 (§ 18) présente Λ comme « seul symbole nouveau », sans examiner cette homonymie, qui n'est pas inscrite au catalogue des 65 collisions.

- Les portées sont disjointes (annexes C–D d'un côté, annexe H de l'autre ; aucune occurrence croisée) : la lecture n'est pas ambiguë localement.
- L'homonymie empêche seulement de créer `I.H.ALIGNED_SCALAR_DOMAIN` sans décision. Elle ne bloque pas le reste de la consolidation.
- Options, sans rouvrir T-1 :
  - **(a) proposé** : consigner une collision documentaire à portées disjointes (nouvelle entrée du catalogue, « documentaire », sans édition du manuscrit), puis créer l'entrée Λ avec sa portée « annexe H » ;
  - (b) changer la notation de l'annexe H : cela modifierait la rédaction validée en T-1, donc rouvrirait un arbitrage. Ce n'est admissible que sur décision explicite.

### 4.2 Synthèse de l'annexe H l. 816 : constat préliminaire pour G0.9-d, sans effet sur G0.9-b

[CONSTAT] Le tableau de synthèse (l. 805–818) écrit encore « S_𝒜^{-1}(∂A_{𝒫,𝔯}) pour localiser les bascules générales ». Or, depuis T-1, le corollaire énonce S_𝒜^{-1}(∂_Λ \mathcal Q_{𝒫,𝔯}^{-1}(1)), pour une famille alignée et une lecture binaire. La synthèse en généralise donc la portée.

La table de notation décrit par ailleurs ∂A_{𝒫,𝔯} comme « frontière de commutation sur l'espace des contenus », sans précision de son statut descriptif.

Ce constat sera instruit en G0.9-d (texte cible présenté avant application). Il ne bloque pas G0.9-b.

### 4.3 Autres

- Aucune autre incohérence n'empêche la consolidation.
- Les décisions S4, S5, T-1, C4, C5, B1, B9, A-G02-14 à 16 sont mutuellement compatibles avec le registre, à condition de traiter § 3.5 (entrée décomposée) et § 4.1 (Λ).
- Aucun arbitrage n'est rouvert.

## 5. Décisions demandées

1. Valider l'état de départ (§ 1) et la couverture des 18 reports (§ 2).
2. Valider la liste du § 3 : catégories, identifiant proposé `I.H.ALIGNED_SCALAR_DOMAIN`, requalifications proposées (`I.K.CLASS_RESPONSE`, `II.EFF.REACH`, `II.EFF.SUPPORT`) et traitement de `II.EFF.SUPPORT_REACH`.
3. Homonymie de Λ (§ 4.1) : option (a), collision documentaire à portées disjointes (proposée), ou (b).
4. Autoriser l'engagement de G0.9-b : rédaction de `consolidation_G09.yaml` et du script, présentés avant application.

## 6. Validation et clôture de G0.9-a (01/12/2026)

- État de départ (§ 1), contrôles exécutés, compilations de départ et couverture des 18 reports (§ 2) **validés**.
- Réextraction de l'inventaire lexical maintenue en G0.9-g, dans un répertoire distinct des références historiques (`G0_01_inventory/` inchangé).
- **Mode d'emploi de `check_notations.py --inventaire`** : les comptes « attendus » des motifs sont ceux des manuscrits **avant** application de G0.7. Après application, ce mode doit être lancé avec la référence historique (`--ref c74fa04`, ou le commit de départ du lot contrôlé) : il compare alors l'inventaire attendu au manuscrit lu à cette référence. Sans `--ref`, il compare l'attendu historique au manuscrit appliqué et signale mécaniquement 20 écarts. Le contrôle de l'état appliqué est `check_notations.py` (sans option : 20 motifs à 0).
- **Λ : option (a) retenue.** Λ est conservé dans l'annexe H et dans les annexes C–D. `I.H.ALIGNED_SCALAR_DOMAIN` est créé (définition, portée locale, provenance T-1). Une nouvelle collision documentaire à portées disjointes est inscrite, distinguée des 65 collisions historiques, apparue après application de G0.7. `reference_F` et les contrôles historiques sont préservés ; aucun renommage, aucune macro, T-1 n'est pas rouvert.
- **Registre :** liste du § 3 et mécanisme `etat_final_G09` validés. Champs historiques et `consolidation_G05` préservés intégralement.
  - Requalifications AMBIGUOUS → EXPLICIT de `I.K.CLASS_RESPONSE`, `II.EFF.REACH` et `II.EFF.SUPPORT` validées. Elles portent sur le statut définitionnel, non sur la résolution des réserves scientifiques associées (R-G0-17, R-G0-20, R-G0-23 restent ouvertes).
  - S_𝒜 : le codomaine Λ est précisé dans le cadre aligné de T-1, sans restreindre les usages généraux existants.
  - ζ_inf : changement notationnel et correction définitionnelle (minimum → infimum) documentés ensemble, avec les hypothèses et conditions d'atteinte arbitrées en A-G02-16.
  - `II.EFF.SUPPORT_REACH` : identifiant et historique conservés ; décomposition en `II.EFF.SUPPORT` et `II.EFF.REACH` indiquée ; exclue des tables finales des objets actifs, entrée historique non supprimée.
- **G0.9-d :** contrôle conjoint de la synthèse de l'annexe H l. 816 et de l'entrée ∂A_{𝒫,𝔯} de sa table de notation ; rédactions cibles présentées avant toute modification du manuscrit.
- G0.9-a clôturée ; G0.9-b engagée (préparation : source, script, modifications calculées et décomptes présentés avant application). G0.9-c non engagée.

