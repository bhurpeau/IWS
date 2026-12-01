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

## 7. G0.9-b — consolidation finale du registre (préparée, non appliquée)

### 7.1 Livrables

- `notations/consolidation_G09.yaml` : source rédigée (1 création, 16 objets existants, 1 collision post-G0.7).
- `notations/scripts/consolidate_G09.py`, en trois modes :
  - `--calculer DIR` écrit les fichiers calculés hors du dépôt ;
  - `--apply` applique (refuse si déjà consolidé) ;
  - `--check` contrôle l'état présent.
- `notations/scripts/tests/test_G09.py` : 8 tests, dont 5 négatifs (source inconnue, doublon, requalification invalide, ancre absente, champ historique modifié).
- `notations/scripts/consolidate_G05e.py` (adaptation du contrôle, § 7.4).

### 7.2 Modifications calculées (`--calculer`, hors dépôt) [CTRL]

Le différentiel compte **0 ligne retirée** dans le registre et le catalogue. La table intervolumes a **1 ligne remplacée**, et 481 lignes sont ajoutées au total.

| Fichier | Modification |
|---|---|
| `notations/registry.yaml` | bloc `etat_final_G09` ajouté à 16 objets ; objet `I.H.ALIGNED_SCALAR_DOMAIN` créé (position 235, après `I.H.SWITCH_POINT`) ; clé `_meta.consolidation_G09` |
| `notations/collisions.yaml` | section `collisions_post_G07` ajoutée en fin de fichier : COL-POST-G07-01 (Λ, portées disjointes, documentaire) ; 65 collisions et autres sections inchangées |
| `notations/crosswalk_relations.yaml` | `I.H.ALIGNED_SCALAR_DOMAIN` inscrit dans le bilan NEW « Mémoire, compression et conditionnalité (… annexe H) » ; aucune relation modifiée |

**Contenu de chaque bloc `etat_final_G09` :**
- `phase`, `categorie`, `statut_definition_final`, `requalification` (le cas échéant) et `actif` ;
- `elements` : nature, contenu, sources (décisions, sites de lots, anomalies, origine) et **site final** (fichier et lignes de l'ancre dans le manuscrit actuel).

**Objet créé :**
- définition dans l'annexe H, l. 582–606 (encadré `cor:H-localisation-bascules`), ancre l. 587 ;
- sélecteur restreint à l'annexe H ;
- provenance T-1 (L5-E20, L5-E21) ;
- statut EXPLICIT, confiance haute, `provenance_definition` LOCAL.

### 7.3 Décomptes

| Catégorie (objets) | Nombre | Objets |
|---|---|---|
| création | 1 | `I.H.ALIGNED_SCALAR_DOMAIN` |
| précision ou correction | 13 | les 10 du § 3.2, plus les traces de désignation B1 (`II.PRES.OPACITY_FIBRE_READOUT`, `II.OPAC.OPACITY_FIBRE`) et B9 (`II.HIST.ORDINAL_HISTORICITY`) |
| changement de notation | 1 | `I.D.EFFECTIVE_WRITE_RATE` (ζ_inf, avec la correction minimum → infimum dans le même bloc) |
| nouvelle représentation | 1 | `I.H.RESPONSE_MAP` |
| qualification | 1 | `II.EFF.SUPPORT_REACH` (inactive) |
| **Total** | **17 objets, 22 éléments** | registre : 305 → 306 objets |

- **Représentations :** 2 au total. L'une est la catégorie de `I.H.RESPONSE_MAP`. L'autre est un élément de nature « representation » dans le bloc « précision » de `I.H.APPROPRIATION_SET` (trace \mathcal Q^{-1}(1) et ∂_Λ), comme au § 3.4.
- **Requalifications AMBIGUOUS → EXPLICIT : 3**, à savoir `I.K.CLASS_RESPONSE`, `II.EFF.REACH` et `II.EFF.SUPPORT`. Elles figurent dans `statut_definition_final`, le champ historique `statut_definition` étant inchangé. Elles ne portent que sur le statut définitionnel : R-G0-17, 20 et 23 restent ouvertes.
- **Qualification de l'entrée décomposée : 1**, distincte des requalifications. Le statut final de `II.EFF.SUPPORT_REACH` reste AMBIGUOUS (historique), avec `actif: false`.
- Collisions : 65 historiques inchangées, plus 1 post-G0.7.

### 7.4 Contrôles

**Contrôles intégrés à `consolidate_G09.py`** — tous conformes :

| Contrôle | Contenu |
|---|---|
| Traçabilité | chaque élément cite une source ; décisions du journal, sites des fiches de lots (G07, G08) et anomalies de `RESERVES.md` existent ; toutes les ancres sont retrouvées dans le manuscrit final ; l'ancre de définition de l'objet créé est unique |
| Conservation | les 305 identifiants de `reference_305` sont présents, dans le même ordre ; champs historiques égaux à `reference_305` ; tout champ préexistant (dont `consolidation_G05`) inchangé ; sections historiques du catalogue inchangées ; table intervolumes modifiée seulement par l'inscription de l'objet créé |
| Doublons | identifiants uniques (registre, source, catalogue, découvertes post-G0.4) ; objet créé absent du registre ; désignation nouvelle ; un seul bloc par objet |
| Cohérence | catégories admises ; requalification seulement depuis le statut historique déclaré ; objets de la collision nouvelle présents au registre final |
| Reproductibilité | deux constructions identiques octet pour octet (registre, catalogue, table) |

**Test de compatibilité sur copie hors dépôt** (fichiers calculés substitués) :

| Script | Résultat |
|---|---|
| `consolidate_G09.py --check` | « état consolidé : conforme » |
| `consolidate_G05e.py --check` (adapté) | OK |
| `etat_G07.py --check` | 65 / 29 inchangés |
| `check_notations.py` | conforme |
| `build_collisions.py` | code 0 ; sorties `G0_04_collisions/` inchangées |
| `build_crosswalk.py` | code 0 ; `crosswalk.csv` inchangé ; `coverage_by_object.csv` reçoit 1 ligne (l'objet créé, bilan « sans correspondant identifié ») ; `crosswalk_summary.json` passe de 139 à 140 objets du volume I sans correspondant ; `reference_E` intacte |
| `render_registry.py --check` | `canonical.yaml` et `NOTATIONS.md` diffèrent : **attendu**, leur régénération relève de G0.9-c |

**Adaptation de `consolidate_G05e.py --check`** (présentée pour validation) :
- jusqu'ici, ce contrôle exigeait exactement les 305 objets de `reference_305` ;
- il exige désormais que les 305 objets soient présents dans leur ordre, et n'admet en plus que les objets de phase G0.9 portant un bloc `etat_final_G09` de catégorie « creation » (et sans `consolidation_G05`) ;
- les autres contrôles historiques (champs, journal, 65 collisions) sont inchangés ;
- il reste conforme sur l'état actuel.

**Tests :** 114, OK (dont 8 de G0.9-b).

### 7.5 Ordonnancement proposé

Après application de G0.9-b, `render_registry.py --check` et deux tests de `test_canonical.py` (fichiers générés à jour, identifiants stables) échoueront jusqu'à la régénération de G0.9-c.

Proposition :
1. appliquer G0.9-b (`--apply`, puis `build_crosswalk.py`) sans committer ;
2. préparer et présenter le différentiel du référentiel de G0.9-c ;
3. committer G0.9-b et G0.9-c ensemble après validation, pour qu'aucun commit ne laisse les contrôles en échec.

### 7.6 Décisions demandées

1. Valider la source de consolidation, les modifications calculées et les décomptes (§§ 7.2–7.3).
2. Valider l'adaptation de `consolidate_G05e.py --check` et l'inscription au bilan NEW de la table intervolumes, avec régénération de ses deux fichiers dérivés.
3. Valider l'ordonnancement du § 7.5 : application de G0.9-b sans commit, puis commit conjoint avec G0.9-c.

## 8. G0.9-b — validation et application (01/12/2026 ; appliquée dans l'arbre de travail, commit conjoint avec G0.9-c)

### 8.1 Validation

- Validés : `consolidation_G09.yaml`, `consolidate_G09.py`, les modifications calculées, la création de `I.H.ALIGNED_SCALAR_DOMAIN`, les 17 objets et 22 éléments, les 3 requalifications AMBIGUOUS → EXPLICIT, l'entrée décomposée `II.EFF.SUPPORT_REACH`, la collision COL-POST-G07-01, l'actualisation de la couverture intervolumes et les tests. Champs historiques et décisions antérieures préservés.
- **Contrôle G0.5e** : l'adaptation est validée, puis restreinte selon la décision.
  - Les 305 objets historiques restent contrôlés : présence, ordre et champs historiques.
  - Une entrée hors `reference_305` n'est admise que si elle figure dans la section `creations` de `notations/consolidation_G09.yaml` ; la seule présence d'un bloc `etat_final_G09` ne suffit pas.
  - Test négatif ajouté : un objet de phase G0.9 portant un bloc « creation » mais absent de la source est rejeté.

### 8.2 Compléments à la source après validation (signalés)

Trois compléments ont été apportés pendant la préparation de G0.9-c. Aucun ne change de catégorie, d'objet ni de décision.

1. **Champ structuré `notation`** (forme historique remplacée, ou ajout ; forme finale) sur 5 éléments, pour que le générateur exploite l'écriture finale :

   | Objet | Écriture finale |
   |---|---|
   | `I.D.EFFECTIVE_WRITE_RATE` | ζ_min(k) → ζ_inf(k) |
   | `I.H.WRITING_MAP` | S_𝒜 : I → Λ (ajout) |
   | `I.H.RESPONSE_MAP` | \mathcal Q(s) (ajout) |
   | `I.H.APPROPRIATION_SET` | ∂_Λ \mathcal Q^{-1}(1) (ajout) |
   | `I.D.BRANCH_EXPANSION_COEFFS` | c₂ = −ζc₁²/(3m₁A) (ajout) |

   Ces écritures figurent toutes dans le manuscrit final ; aucune notation nouvelle. Contrôles ajoutés au script :
   - forme historique connue de l'objet ;
   - forme finale présente dans le manuscrit, macros sans argument de `iws-notations.sty` développées pour la comparaison.
2. **Symboles de COL-POST-G07-01 mis entre guillemets.** Leur « : » interne était lu comme un dictionnaire, défaut révélé par le générateur. Contrôle ajouté : symboles, objets et natures doivent être des listes de chaînes.
3. **Notation de l'objet créé** écrite sous sa forme rendue, `\mathcal C`, et non par la macro `\IWSContents`, comme toutes les formes du registre.

G0.9-b a été réappliquée après chaque complément, à partir des fichiers de HEAD. Les trois fichiers sont restaurés puis consolidés : l'état intermédiaire n'est jamais committé.

### 8.3 Résultat de l'application [CTRL]

| Vérification | Résultat |
|---|---|
| Registre | **306 entrées** (305 + `I.H.ALIGNED_SCALAR_DOMAIN`) ; 17 blocs `etat_final_G09`, 22 éléments ; +471 lignes, 0 retirée |
| Entrée historique décomposée | **1** (`II.EFF.SUPPORT_REACH`, `actif: false`) |
| Collisions | **65 historiques inchangées** (`etat_G07` 65 / 29) ; **1** collision documentaire supplémentaire (COL-POST-G07-01, section distincte) |
| Couverture intervolumes | `crosswalk_relations.yaml` : 1 ligne (inscription au bilan NEW) ; `coverage_by_object.csv` +1 ligne ; `crosswalk_summary.json` : **140** objets du volume I sans correspondant (139 auparavant) |
| `crosswalk.csv`, références figées (`reference_95/301/305/E/F`), `G0_04_collisions/` | inchangés |
| `consolidate_G09.py --check` / `--apply` relancé | conforme / refus (« déjà consolidé ») : **protection** contre une seconde application (et non idempotence ; voir § 9.4) |

## 9. G0.9-c — référentiel canonique et `NOTATIONS.md` (régénérés, présentés pour validation)

### 9.1 Adaptation du générateur (`render_registry.py`)

Trois couches sont distinguées dans chaque enregistrement canonique :

| Couche | Contenu | Évolution |
|---|---|---|
| Historique | `designation`, notations du registre | inchangée |
| Arbitrage G0.5e–G0.6 | `statut`, `notations_canoniques`, `alias_historiques`, `designation_reference`, `decisions` | inchangé ; nouveau statut `creation_G09` pour l'objet créé |
| **État final G0.9** | `etat_final` (catégorie, statut définitionnel final, requalification, éléments avec sources et site final) ; `notations_finales` quand l'écriture appliquée diffère ; `actif: false` pour l'entrée décomposée | ajouté |

- `conventions.yaml` reçoit `collisions_post_G07` : les deux usages de Λ y sont documentés, sans notation nouvelle.
- `NOTATIONS.md` :
  - sections « État final appliqué (G0.9) » (17 objets) et « Collisions documentées après G0.7 » ;
  - tables d'objets avec les notations finales, sans `II.EFF.SUPPORT_REACH`, signalée dans la liste des entrées inactives.
- Macros et motifs : politique inchangée ; **16 macros, 20 motifs**.

### 9.2 Différentiel du référentiel [CTRL]

| Fichier | Différence | Nature |
|---|---|---|
| `canonical.yaml` | +455 / −5 | **attendue** : enregistrement de l'objet créé ; blocs `etat_final` (17) ; `notations_finales` (5 objets) ; `actif: false` (1) ; métadonnées (phase, 306 objets, statuts, décomptes de l'état final, règle) |
| `conventions.yaml` | +22 / 0 | **attendue** : section `collisions_post_G07` |
| `NOTATIONS.md` | +38 / −10 | **attendue** ; détail ci-dessous |
| `forbidden_patterns.yaml`, `latex/iws-notations.sty`, `Volume_I/iws-notations.sty`, `latex/test_iws_notations.tex` | identiques | macros et motifs conservés |

**Les 10 lignes retirées de `NOTATIONS.md`, toutes attendues :**
- 4 textes devenus inexacts après G0.7 :
  - titre ;
  - introduction (« n'est pas encore appliquée ») ;
  - explication des statuts ;
  - en-tête « Alias historiques (à remplacer en G0.7) », devenu « (remplacés en G0.7) » ;
- 5 lignes d'objets réécrites avec leur notation finale : `I.H.RESPONSE_MAP`, `I.D.BRANCH_EXPANSION_COEFFS`, `I.D.EFFECTIVE_WRITE_RATE` (ζ_inf), `I.H.APPROPRIATION_SET`, `I.H.WRITING_MAP` ;
- 1 ligne retirée des tables actives : `II.EFF.SUPPORT_REACH`.

**Effets de bord du générateur :** aucun constaté.
- Les autres lignes d'objets, les alias, dérogations, correspondances Lean et contrôles lexicaux sont inchangés.
- Les décomptes des statuts historiques sont identiques : 42 / 135 / 128, plus 1 `creation_G09`.

### 9.3 Prise en compte des décisions appliquées

| Décision | Référentiel final |
|---|---|
| T-1 | Λ (objet créé, portée annexe H) ; S_𝒜 : I → Λ ajouté sans retirer S_𝒜 : I → ℝ ; point de bascule (définition) ; ∂A descriptif et ∂_Λ \mathcal Q^{-1}(1) ; \mathcal Q(s) |
| S4 | `I.K.CLASS_RESPONSE` : application globale de réponse (annexe G), statut final EXPLICIT |
| S5 | `II.EFF.REACH`, `II.EFF.SUPPORT` : définitions existentielles, statut final EXPLICIT |
| C4, C5, B1, B9 | désignations de référence (arbitrées en G0.5e, présentes) et état final « precision » avec leurs sites L4 |
| A-G02-14 | c₁ = −2,1779 ; x_res avec 0,3220 comme évaluation |
| A-G02-15 | identité, annulation exacte, forme close c₂ = −ζc₁²/(3m₁A) (notation finale) |
| A-G02-16 | ζ_inf(k) (notation finale) ; correction minimum → infimum et conditions d'atteinte |

Portées et hypothèses reprises des éléments, sans modification des définitions ni des résultats.

### 9.4 Contrôles [CTRL]

| Contrôle | Résultat |
|---|---|
| Reproductibilité de la génération | deux régénérations identiques (copie de travail contrôlée, puis arbre de travail) |
| Idempotence des générateurs | relance de `build_crosswalk.py`, `build_collisions.py` et `render_registry.py` sur l'état appliqué : aucune différence |
| Protection du script de consolidation | `consolidate_G09.py --apply` sur un état déjà consolidé : refus, rien n'est écrit (le script n'est pas rejoué, il est bloqué) ; `--check` confirme que l'état présent est exactement le résultat de la consolidation |
| `render_registry --check`, `consolidate_G09 --check`, `consolidate_G05e --check`, `etat_G07 --check`, `check_macros_latex` (3 moteurs), `check_notations` (20 motifs à 0 ; `--inventaire --ref c74fa04` conforme), `build_lean_crosswalk --check` | conformes |
| Contrôles historiques | `apply_G07 --controler` L1–L6 et A15 sur leurs références ; `audit_G07.py` ; `zeta_inf_check.py` ; `a15_check.py` et `lean_doc_check.py --applique` identiques à leurs sorties de référence |
| Tests | **115**, OK (dont 9 de G0.9-b) |
| Compilations | volume I 0 0 0 0, volume II 0 0 0, compagnons : **PDF et `.aux` identiques octet pour octet** à ceux du départ de G0.9 |
| Intégrité | 0 fichier modifié dans `Volume_I/`, `Volume_II/` (figures et compagnons compris) ; 0 dans les références figées ; iws-lean propre |

La régénération a été faite d'abord sur une copie de travail contrôlée, puis dans l'arbre de travail (non committée), pour rejouer les contrôles sur l'état complet.

### 9.5 Commit conjoint proposé (après validation)

- **G0.9-b :** `consolidation_G09.yaml`, `consolidate_G09.py`, `test_G09.py`, `consolidate_G05e.py`, `registry.yaml`, `collisions.yaml`, `crosswalk_relations.yaml`, `coverage_by_object.csv`, `crosswalk_summary.json`.
- **G0.9-c :** `render_registry.py`, `canonical.yaml`, `conventions.yaml`, `NOTATIONS.md`.
- **Suivi :** ce rapport, `STATUS.md`.

Aucune modification de manuscrit, de figure, de compagnon ni de Lean. G0.9-d non engagée.

## 10. Validation et clôture de G0.9-b et G0.9-c (01/12/2026)

- **G0.9-b validée :**
  - application de la consolidation ;
  - écritures structurées `notation`, correction du typage YAML, forme rendue des macros ;
  - renforcement du contrôle G0.5e et son test négatif.

  [CTRL] Confirmé sur l'état appliqué :

  | Élément | Valeur |
  |---|---|
  | Entrées du registre | 306 |
  | Objets actifs | 305 |
  | Entrée historique décomposée | 1 |
  | Objets consolidés | 17 |
  | Collisions historiques préservées | 65 |
  | Collision documentaire supplémentaire | 1 |
  | Objets du volume I sans correspondant | 140 |

  Références historiques et décisions antérieures préservées.
- **G0.9-c validée :**
  - régénération de `canonical.yaml`, `conventions.yaml` et `NOTATIONS.md` ;
  - séparation des couches historique / arbitrage / état final ;
  - différentiels du § 9.2 ;
  - 16 macros, 20 motifs et deux copies de `iws-notations.sty` inchangés ;
  - exploitation des champs finaux (T-1, S4, S5, désignations, A-G02-14 à 16) ;
  - entrée décomposée hors des tables d'objets actifs.

  Aucune modification fonctionnelle supplémentaire.
- **Versionnement :** commit conjoint G0.9-b + G0.9-c (périmètre du § 9.5), poussé sur `harmonisation/g0` ; les deux sous-phases restent distinctes dans ce rapport (§§ 7–8 et 9). Tests et contrôles rejoués avant commit et sur l'état committé : § 10.1.
- G0.9-b et G0.9-c clôturées ; G0.9-d engagée.

### 10.1 Contrôles avant commit [CTRL]

- **Tests : 115 exécutés, 115 réussis.**
- Contrôles conformes :
  - `consolidate_G09 --check`, `consolidate_G05e --check`, `render_registry --check`, `etat_G07 --check` (65 / 29) ;
  - `check_macros_latex` ; `check_notations` (et `--inventaire --ref c74fa04`) ; `build_lean_crosswalk --check` ;
  - `audit_G07.py`, `zeta_inf_check.py` ;
  - `a15_check.py` et `lean_doc_check.py --applique`, identiques à leurs sorties de référence ;
  - lots L1–L6 et A15 sur leurs références.
- Générateurs idempotents.
- Le même jeu est rejoué sur l'état committé (§ 11.0).

## 11. G0.9-d — contrôle éditorial de l'annexe H (validée, appliquée et clôturée, § 11.6)

### 11.0 Contrôles sur l'état committé de G0.9-b–c [CTRL]

Le jeu complet du § 10.1 a été rejoué sur `1495d002b52062abcf16e8378a45244e1bea5daf`, poussé (`origin/harmonisation/g0` = HEAD ; `main` = `c74fa04`) :
- contrôles conformes ;
- générateurs idempotents ;
- **115 tests réussis** ;
- arbre de travail propre avant et après.

### 11.1 Texte historique et constat [CONSTAT]

**Synthèse des dépendances**, l. 814–817, troisième ligne de l'accolade (au départ de G0.9-d, `1495d00`) :

```latex
S_{\mathcal A}^{-1}(\partial A_{\mathcal P,\IWSRes}),
&\text{pour localiser les bascules générales}.
```

**Table des notations**, l. 863–864 :

```latex
$\partial A_{\mathcal P,\IWSRes}$
& frontière de commutation sur l'espace des contenus \\
```

**Constat :**
- Depuis T-1, le corollaire `cor:H-localisation-bascules` (l. 581–606) n'établit qu'une **inclusion** : l'ensemble des points de bascule est contenu dans S_𝒜⁻¹(∂_Λ \mathcal Q^{-1}(1)). Elle vaut pour une famille préfixée alignée et une lecture binaire, sous la continuité de S_𝒜 : I → Λ, les points de bascule étant définis par des voisinages relatifs à I et la frontière relative à Λ.
- La synthèse en élargit la portée sur trois points :
  1. elle parle de « bascules générales » ;
  2. elle emploie ∂A_{𝒫,𝔯} dans l'espace des contenus, sur lequel aucune topologie n'est posée ;
  3. elle ne marque pas l'inclusion.
- La table décrit ∂A comme frontière, sans en préciser le statut descriptif (G0.7 § 18.9).
- Les deux premières lignes de la synthèse et l'énumération qui suit restent exactes.

### 11.2 Lot éditorial H816 (`notations/G09/lot_H816_redactionnel.yaml`, généré `lot_H816.yaml`)

Lot dédié, série « H », répertoire `notations/G09`, base `1495d00`. Il compte trois sites, tous dans `Volume_I/Annexes/IWS_ANNEXE_H.tex`.

| Site | Texte historique | Texte cible | Lignes |
|---|---|---|---|
| H816-E01 (synthèse, l. 816–817) | `S_{\mathcal A}^{-1}(\partial A_{\mathcal P,\IWSRes})`, « pour localiser les bascules générales » | `S_{\mathcal A}^{-1}\bigl(\partial_\Lambda\IWSRespMap_{\mathcal P,\IWSRes}^{-1}(1)\bigr)`, « qui contient les bascules d'une famille alignée » | 0 |
| H816-E02 (après la synthèse) | — | paragraphe : « La troisième ligne reprend le corollaire~\ref{cor:H-localisation-bascules} : pour une famille préfixée alignée et une lecture binaire, lorsque $S_{\mathcal A}:I\to\Lambda$ est continue, l'ensemble des points de bascule, définis par des voisinages relatifs à $I$, est contenu dans cette préimage de la frontière relative à $\Lambda$. C'est une inclusion, non une égalité. Hors de ce cadre, aucune topologie n'étant posée sur $\IWSContents$, la frontière $\partial A_{\mathcal P,\IWSRes}$ garde un rôle descriptif. » | +8 |
| H816-E03 (table, entrée ∂A) | « frontière de commutation sur l'espace des contenus » | « frontière de commutation sur l'espace des contenus, au sens descriptif (aucune topologie n'est posée sur $\IWSContents$) ; pour une famille alignée, le corollaire~\ref{cor:H-localisation-bascules} emploie la frontière $\partial_\Lambda$ relative à $\Lambda$ » | +3 |

- **Hypothèses et portée de T-1 conservées** : famille alignée, lecture binaire, continuité de S_𝒜 : I → Λ, voisinages relatifs à I, frontière relative à Λ, inclusion et non égalité. Le statut descriptif de ∂A est conservé hors de ce cadre. T-1 n'est pas rouvert.
- **Aucun objet, aucune macro, aucune notation nouveaux** : Λ, ∂_Λ, \IWSRespMap^{-1}(1), \IWSContents et le renvoi `cor:H-localisation-bascules` figurent déjà dans l'annexe H. Aucune ligne de table ajoutée ; l'entrée Λ (L5-E21) est inchangée. Aucun résultat Lean (annexe H non formalisée, G0.8-c).
- **Contrôles positifs du lot** :
  - formulations historiques à 0 : « pour localiser les bascules générales », `S_{\mathcal A}^{-1}(\partial A` ;
  - nouveaux textes présents une fois : « qui contient les bascules d'une famille alignée », « garde un rôle descriptif », « au sens descriptif » ;
  - 20 motifs historiques à 0 ;
  - une occurrence de `\IWSRes` ajoutée, déclarée (E02).

### 11.3 Essai sur copie hors dépôt [CTRL]

| Contrôle | Résultat |
|---|---|
| `apply_G07.py --lot H816 --appliquer` puis `--controler` | 3 sites, 1 fichier, 7 lignes modifiées (+14 / −3) ; application identique à la fiche ; rétro-substitution exacte ; contrôles positifs conformes |
| Lots clos | L1–L6 et A15 conformes sur leurs états de clôture |
| `check_notations.py` | conforme |
| Volume I | codes 0 0 0 0 ; **309 pages (inchangé)** ; 0 erreur, 0 renvoi ou citation non définis, 0 label multiple ; overfull / underfull 2 / 8 (inchangés) ; **525 labels, aucun numéro ni aucune page modifiés** |
| Rendu (texte du PDF) | accolade : « S_𝒜⁻¹(∂_Λ \mathcal Q⁻¹(1)), qui contient les bascules d'une famille alignée » ; paragraphe de portée avec « corollaire H.5 » ; entrée de table sur 4 lignes |
| Dépôt | manuscrits non modifiés |

### 11.4 Ajustement d'outillage (signalé)

Comme L6 en G0.8-d, le lot A15 était contrôlé sur l'arbre de travail : il aurait signalé l'annexe H comme modifiée hors fiche après application de H816. Son état de clôture est désormais déclaré (`cloture` = `3bb8103c2f3eca0d6b9f61b862b045b51958de43`). Sa fiche est inchangée et il est conforme sur cet état. H816 est déclaré dans `apply_G07.py` (série distincte, répertoire `notations/G09`).

### 11.5 Décisions demandées

1. Valider le constat et les trois rédactions cibles de H816.
2. Autoriser l'application de H816 au manuscrit, puis la compilation intégrale, les contrôles et le commit du lot.

### 11.6 Validation, application et clôture de G0.9-d (01/12/2026)

- **Rédactions validées :** sites E01, E02 et E03.
  - La localisation reste une inclusion, et toutes les hypothèses de T-1 sont conservées (famille alignée, lecture binaire, continuité de S_𝒜 : I → Λ, voisinages relatifs à I, frontière relative à Λ).
  - Hors de ce cadre, ∂A reste descriptif.
  - L'énoncé et la démonstration du corollaire ne sont pas modifiés. **Le lot corrige la portée des formulations de synthèse ; il ne modifie pas le résultat T-1.**
  - Aucune généralisation, hypothèse, notation ni macro nouvelle.
- **Outillage :** l'ancrage du contrôle d'A15 sur `3bb8103` est validé, et sa fiche est inchangée.
  - Pour G0.9-g, deux choses sont à distinguer dans les contrôles finaux :
    - la **conformité historique** de chaque lot sur son état de clôture (`apply_G07.py --controler`) ;
    - la **persistance** de ses corrections dans le corpus courant.
  - Cette persistance est couverte par les contrôles existants : 20 motifs à 0 (`check_notations.py`), contrôles positifs des lots A15 et H816 relus sur l'arbre courant, `a15_check.py`, `consolidate_G09.py --check` (ancres dans le manuscrit final). Aucun dispositif nouveau n'est créé.
- **Application au manuscrit [CTRL] :** 3 sites, `Volume_I/Annexes/IWS_ANNEXE_H.tex` (+14 / −3 lignes) ; `apply_G07.py --lot H816 --controler` conforme.
- **Contrôles et tests [CTRL] :**
  - lots L1–L6 et A15 conformes sur leurs clôtures ;
  - `consolidate_G09`, `consolidate_G05e`, `render_registry --check` (référentiel canonique conforme après application) ;
  - `etat_G07`, `check_macros_latex`, `check_notations` (et `--inventaire --ref c74fa04`), `build_lean_crosswalk --check`, `audit_G07`, `zeta_inf_check` ;
  - `a15_check` et `lean_doc_check` identiques à leurs sorties de référence ;
  - générateurs idempotents ;
  - **115 tests réussis**.
- **Compilations intégrales [CTRL] :**

  | Document | Codes | Pages | Labels | Comparaison |
  |---|---|---|---|---|
  | Volume I | 0 0 0 0 | **309 (inchangé)** | 525, numéros et pages inchangés | 0 erreur, 0 renvoi ou citation non définis, 0 label multiple ; overfull / underfull 2 / 8 ; 0 avertissement |
  | Volume II | 0 0 0 | 42 | 21 | PDF identique octet pour octet |
  | Compagnons | — | 5 et 4 | — | PDF identiques |

  Aucune compensation de mise en page.
- **Préservé :** figures, macros (`iws-notations.sty`, deux copies), compagnons, références historiques.
- **Commit indépendant du lot H816**, poussé sur `harmonisation/g0`.
- **G0.9-d clôturée** ; G0.9-e engagée (préparation).

## 12. G0.9-e — raccord Lean final et R-G0-08 (validée, appliquée et clôturée, § 12.6)

### 12.1 Branche

`g0.9/documentation` est créée dans iws-lean sur `5aac567b173f3f8cc7ce870b3553f19775cb4446` (sans bascule d'arbre de travail). [CTRL] Références inchangées :
- `main` et tag `annex-d-certified-v4.36.0` → `e9fb1a6` ;
- arbre de travail d'iws-lean propre, sur `g0.8-d/documentation`.

### 12.2 Différentiel documentaire proposé (`audits/G0/G0_09_controls/iws-lean_G09e.patch`)

Un seul fichier est touché, `README.md` : 1 ligne remplacée, 11 lignes ajoutées.

| Point | Contenu |
|---|---|
| **R-G0-08** | sous-total de l'Annexe D : 124 → **128** ; total de 905 inchangé. Phrase datée : les quatre théorèmes ajoutés au commit `e9fb1a6` (`isBigO_tanhc`, `isBigO_pow_succ_of_hasDerivAt`, `marginality_expansion`, `isBigO_xRes`) n'avaient pas été comptés ; la ventilation somme désormais à 905 |
| **Références croisées** | ajout à la note de G0.8-d : le tableau historique est conservé ; les sites qu'il cite sont recalculés dans le manuscrit courant par `lean_sites_check.py` (IWS, `lean_sites_final.csv`) ; actualisations documentaires sur branches dédiées, sans modifier `main` ni le tag |

### 12.3 Sites finaux des correspondances (côté IWS ; `audits/G0/G0_09_controls/lean_sites_check.py`, `lean_sites_final.csv`) [CTRL]

Le tableau historique `lean_crosswalk.csv` (état `23acd16`) n'est pas modifié. Le fichier dérivé distinct recense 19 références de sites :
- **13 labels**, tous présents dans le manuscrit courant (`\label`, `\resultstep`, `\resultheading`) ;
- **6 plages de lignes**, reportées de `23acd16` vers l'état courant par les blocs du différentiel git :

| Correspondance | Plage (23acd16) | Plage courante | Statut |
|---|---|---|---|
| LX-02 | livre I l. 626 | 626 | inchangée |
| LX-10 | annexe C l. 71 | 71 | inchangée |
| LX-22 | annexe D l. 661–811 | 661–848 | modifiée dans la plage (A15) |
| LX-22 | livre II l. 434–490 | 434–490 | modifiée dans la plage (A15-E04, l. 490) |
| LX-22 | annexe F l. 319–337 | 319–337 | inchangée ; la phrase qui commence l. 337 se poursuit dans le passage réécrit par A15-E05 (l. 338 et suivantes) |
| LX-30 | livre II l. 816–861 | 818–863 | décalée (+2, A15-E04) |

### 12.4 Contrôle du différentiel (`lean_doc_check_G09e.py`, sortie `lean_doc_check_G09e_output.txt`) — conforme [CTRL]

- **Références :** tag et `main` → `e9fb1a6` ; branche issue de `5aac567`.
- **Périmètre :** `README.md` seul ; application à `5aac567` sans décalage ; 1 ligne retirée, conforme au remplacement déclaré.
- **Ventilation (R-G0-08)** : sous-totaux du README proposé comparés famille par famille au recomptage par module de G0.8-d (`ventilation_G08d.txt`) :

  | Famille | README | Recompté |
  |---|---|---|
  | Annexe A | 438 | 438 |
  | Interopérabilité | 14 | 14 |
  | Analyse spectrale | 35 | 35 |
  | Linéarisation et Chetaev locaux | 12 | 12 |
  | Unicité et troncature génériques + Annexe C | 2 + 276 | 278 |
  | Annexe D | 128 | 128 |

  Total : README 905 = somme 905 = recomptage 905 = audit des axiomes 905.
- **Intégrité Lean :**
  - entre `e9fb1a6` et `5aac567`, seuls `README.md` et `QuadraticTerm.lean` diffèrent, ce dernier avec des lexèmes hors commentaires, des déclarations et des signatures identiques ;
  - 66 fichiers `.lean`, aucun autre modifié ;
  - `tex/` identique (empreinte d'arbre) ;
  - le différentiel G0.9 ne touche aucun `.lean` ni `tex/`.
- **Pas de compilation ni d'audit des axiomes rejoués** (plan § 8) : la correction ne porte que sur le README, et l'intégrité du contenu formel est contrôlée.
- **Mode `--applique COMMIT`**, prêt pour le contrôle après commit : parent unique `5aac567`, `README.md` seul, contenu exact, tête de branche, `tex/` identique.

**Tests :** 117 (2 nouveaux : sites finaux, différentiel G0.9-e).

### 12.5 Décisions demandées

1. Valider le différentiel du README (R-G0-08 et références croisées) et les sites finaux recalculés.
2. Autoriser l'application dans iws-lean sur `g0.9/documentation` : bascule de branche, `git apply`, commit documentaire, contrôle `--applique`, push de la branche. Tag et `main` non modifiés.
3. Autoriser ensuite la clôture de R-G0-08 et le commit IWS des livrables de G0.9-e.

### 12.6 Validation, application et clôture de G0.9-e (01/12/2026)

- **Validés :**
  - le différentiel du § 12.2 : sous-total de l'Annexe D 124 → 128, total de 905 inchangé ;
  - l'explication datée et les quatre théorèmes nommés ;
  - les références croisées ;
  - aucune modification de fichier Lean ni de `tex/`.

**Sites actualisés : couverture de LX-22 dans l'annexe F** [CTRL]
- La plage reportée (l. 319–337) s'arrêtait au début de la phrase qui commence l. 337. Cette phrase se poursuit jusqu'à la l. 341, dans le passage réécrit par A15-E05 : **la couverture était incomplète**.
- `lean_sites_check.py` donne désormais, pour chaque plage :
  - la **plage prolongée au paragraphe complet** ;
  - le **label stable de la section** qui la contient, lorsqu'il existe ;
  - la mention d'une suite de paragraphe modifiée.
- Résultats :

  | Correspondance | Paragraphe complet | Section |
  |---|---|---|
  | LX-22, annexe F | l. 319–341 | `annexe-num-asymptotique-resistance` (l. 311–342), « suite du paragraphe modifiée (l. 338–341) » |
  | LX-22, annexe D | l. 661–854 | `annexe-resistance-second-ordre` (l. 650–860) |
  | LX-22, livre II | l. 434–494, suite modifiée l. 491–494 | aucune section unique ne contient la plage |
  | LX-30 | l. 818–864 | — |
  | LX-02 | l. 626–634 | `t1-relaxation-locale` |

- Le tableau historique reste inchangé ; aucun manuscrit n'est modifié. Le texte validé du README reste exact (« les plages de lignes y sont reportées ») et n'est pas changé.

**iws-lean** [CTRL, exécuté en G0.9-e] :
- bascule sur `g0.9/documentation` (issue de `5aac567`) et `git apply` : `README.md` seul (+12 / −1) ;
- commit documentaire **`ed3c5bd0fcb74874658c0d6f03c5bf61b5929b31`**, poussé (`origin/g0.9/documentation` = `ed3c5bd`) ;
- `lean_doc_check_G09e.py --applique`, sur le commit lui-même (sortie `lean_doc_check_G09e_output.txt`) : **conforme, 24 vérifications** ;
  - filiation : parent unique `5aac567` ; `README.md` seul modifié ; contenu exact du différentiel ; tête de branche ;
  - décompte : total 905 et ventilation par famille égaux au recomptage par module ;
  - intégrité : 66 fichiers `.lean`, seuls les commentaires de `QuadraticTerm.lean` diffèrent depuis `e9fb1a6`, lexèmes, déclarations et signatures identiques ; `tex/` identique ;
  - `main` et tag `annex-d-certified-v4.36.0` → `e9fb1a6` (local et `origin`) ; aucun nouveau tag ; arbre d'iws-lean propre.
- **Résultats historiques, non réexécutés** : compilation et audit des axiomes, repris de G0.8-d (905 théorèmes, trois axiomes standard, aucun `sorryAx`). Pour cette modification limitée au README, aucune recompilation n'est requise (décision G0.9 § 8 et § 12.6).

**R-G0-08 : résolue** (`STATUS.md`).
- Cause historique : le commit `e9fb1a6` a ajouté quatre théorèmes et porté le total à 905 sans relever le sous-total de l'Annexe D.
- Correction : 124 → 128 au README d'iws-lean, commit `ed3c5bd`, branche `g0.9/documentation`.
- Références : rapport G0.8 § 15, ce § 12.
- `e9fb1a6` reste la référence de certification historique.

**Tests IWS :** voir § 12.7. Livrables de G0.9-e committés et poussés sur `harmonisation/g0`. **G0.9-e clôturée** ; G0.9-f engagée (préparation).

### 12.7 Contrôles avant commit IWS [CTRL]

- **Tests : 117 exécutés, 117 réussis.**
- Contrôles du § 10.1 conformes, générateurs idempotents.
- `lean_sites_check.py --check` : à jour, 0 label absent.
- `lean_doc_check.py --applique` (G0.8-d) et `lean_doc_check_G09e.py --applique` : conformes.

## 13. G0.9-f — état final des collisions, anomalies et réserves (validé, appliqué et clôturé, § 13.6)

### 13.1 Méthode

- **Source :** `notations/etat_final_G09.yaml`.
- **Calcul et contrôles :** `notations/scripts/etat_G09.py --proposer`.
- **Tableau complet :** `audits/G0/G0_09_controls/etat_G09_proposition.md` (107 éléments).
- Chaque élément reçoit trois dimensions distinctes :
  - **état de résolution** ;
  - **caractère bloquant pour la clôture de G0** ;
  - **traitement futur éventuel**.
- Les diagnostics historiques (`etat_G05e`, `etat_G07`, cellules de `RESERVES.md` et `STATUS.md`) ne sont pas modifiés. L'état final ira dans des champs `etat_G09` distincts.
- Aucun arbitrage n'est rouvert. Une difficulté scientifique non résolue reste ouverte, et l'acceptation d'une réserve n'est pas sa résolution.

**Contrôles de cohérence intégrés — conformes [CTRL] :**
- 65 collisions historiques couvertes. « Appliquée » si et seulement si `etat_G07` l'est. Une surcharge pour chacune des 10 collisions à difficulté documentée (`etat_G05e`), et pour elles seules ; chaque difficulté est « maintenue », ou « levée » avec références.
- La collision post-G0.7 (Λ) est traitée à part.
- A-G02-01 à 16 couvertes. Une anomalie n'est « résolue » ou « corrigée » que si son statut historique mentionne l'application, ou si l'actualisation est déclarée et justifiée par des sites de lots existants.
- R-G0-01 à 24 couvertes. R-G0-04 à 06 restent « non bloquantes acceptées », et aucune réserve de recherche n'est déclarée résolue.
- Toutes les références (décisions, sites, réserves) existent.

### 13.2 Décomptes proposés

| Ensemble | Résolution | Bloquant G0 |
|---|---|---|
| 65 collisions historiques | 29 appliquées (G0.7), 36 documentaires ; 10 difficultés : **1 levée pour l'énoncé** (COL-SSTRUCT-01), **9 maintenues** | 0 |
| 1 collision post-G0.7 (COL-POST-G07-01, Λ) | documentaire, portées disjointes | 0 |
| 16 anomalies | 14 résolues ou corrigées ; **2 partiellement résolues** (A-G02-02 : R-G0-20 ; A-G02-07 : volet catégorique, R-G0-22, R-G0-15) | 0 |
| 24 réserves | 9 résolues ; 3 partiellement résolues (R-G0-04, 09, 14) ; 12 ouvertes ou maintenues (dont 8 de recherche : R-G0-15 à 20, 22, 23) | 0 ; **7 non bloquantes acceptées** (R-G0-04, 05, 06, 07, 09, 14, 24) |
| LX-03 | indéterminée | 0 |

**Aucun élément n'est proposé comme bloquant pour la clôture de G0.**

### 13.3 Points qui demandent une décision de l'auteur

1. **Statuts historiques en retard, à actualiser dans les champs finaux** [CTRL]. Ces applications n'avaient pas été reportées dans `RESERVES.md` à la clôture de G0.7 (§ 20.4 ne traitait que six anomalies) :
   - **A-G02-04** : S3 appliquée en L1 (L1-E10, annexe I l. 494 : distance déclarée d_𝔯 sur \mathcal Y_𝔯 ; clôture `c163919`) ;
   - **A-G02-06** : B7 appliquée en L4 (L4-E31, L4-E32, `NOTES_V5_17.md`) ;
   - **A-G02-10** : D-A2 Θ-2 appliquée en L3 (qualifications de θ, L3-E02 à E04) ; conventions documentées (`conventions.yaml`) ; identité exacte θ ↔ θ_D conditionnelle (COL-THETA-01) ;
   - **A-G02-13** : D-A2 Θ0-1 n'appelait qu'une documentation de la synonymie θ_∞ ≡ θ_0(g), qui est faite ; aucune édition requise.

   Les cellules historiques sont conservées ; l'actualisation figure dans l'état final avec sa justification.
2. **COL-SSTRUCT-01**, difficulté « hypothèse topologique de l'annexe H » : proposée **levée pour l'énoncé**. Le corollaire est restreint au cadre aligné et binaire (T-1), la synthèse est alignée (H816), et aucune topologie n'est posée. La question d'une structure topologique de \mathcal C reste ouverte, hors G0.
3. **R-G0-21** (références non résolues signalées sur une compilation locale) : proposée **résolue par constat**. Toutes les compilations de G0.9 donnent 0 référence ou citation non définie ; les fichiers locaux du 28/11/2026 ne sont pas reproduits.
4. **R-G0-12** (50 clés ambiguës) : proposée **résolue**, puisque les 50 clés sont couvertes par le catalogue (`collisions_summary.json`).
5. **R-G0-14** : partiellement résolue. X037 a été requalifiée ; 33 correspondances candidates et 2 indéterminées restent documentées, aucune convertie en identité. Proposée non bloquante acceptée.
6. **Signalement en entrée de G** (objets de l'annexe G nécessaires à la formalisation G ; `PLAN_G0.md` § 13). Ces éléments sont non bloquants pour la clôture de G0 mais explicitement signalés :
   - COL-RESP-03 et R-G0-23 (lectures et réponse) ;
   - COL-EQ-01 (rapport H-EXEC / égalité des domaines, X028, X029) ;
   - R-G0-17 (P4, application globale de réponse).

### 13.4 Application envisagée (après validation)

- **`collisions.yaml` :** champ `etat_G09` ajouté aux 65 collisions historiques, juste après `etat_G07` (insertion textuelle, comme `etat_G07.py`). `etat_G05e`, `etat_G07` et `reference_F` restent inchangés. COL-POST-G07-01 garde son champ `etat_G09` (G0.9-b).
- **`RESERVES.md` :** nouvelle section « État final G0.9 », avec les 16 anomalies, les 24 réserves (y compris R-G0-01 à 09, aujourd'hui suivies dans `STATUS.md`) et LX-03, sur trois colonnes distinctes. Cellules historiques inchangées.
- **`STATUS.md` :** renvoi vers cette section.
- Script `etat_G09.py` complété de `--apply` et `--check`, avec tests ; `etat_G07.py --check` et `consolidate_G05e.py --check` doivent rester conformes.

### 13.5 Décisions demandées

1. Valider le tableau final proposé (`etat_G09_proposition.md`) et ses décomptes.
2. Trancher les points du § 13.3 : actualisations, levée pour l'énoncé, R-G0-21, R-G0-12, R-G0-14, signalements pour G.
3. Autoriser l'application selon le § 13.4.

### 13.6 Validation, application et clôture de G0.9-f (01/12/2026)

- **Clôture de G0.9-e actée** :
  - iws-lean `ed3c5bd0fcb74874658c0d6f03c5bf61b5929b31`, IWS `fd24435` ;
  - R-G0-08 résolue ;
  - référence LX-22 de l'annexe F étendue au paragraphe complet et au label `annexe-num-asymptotique-resistance` ;
  - tableau historique et références de certification Lean préservés.
- **Tableau final et décomptes du § 13 validés.** Les trois dimensions sont distinguées (résolution / effet sur la clôture de G0 / traitement futur). Les diagnostics historiques sont préservés ; une réserve non bloquante n'est pas assimilée à une réserve résolue.
- **Les six points sont retenus** :
  1. **Statuts actualisés** dans l'état final, avec sites et commits :
     - A-G02-04 : L1-E10, `c163919` ;
     - A-G02-06 : L4-E31, L4-E32, `e9cd7a7` ;
     - A-G02-10 : L3-E02 à E04, `86589f0` ;
     - A-G02-13 : documentation D-A2.
  2. **COL-SSTRUCT-01** : « difficulté levée pour l'énoncé ». La question générale de la topologie de l'espace des contenus survivants reste ouverte, hors périmètre de G0.
  3. **R-G0-21** : « résolue par constat », **à confirmer lors des compilations finales** (G0.9-g).
  4. **R-G0-12** : « résolue » au sens de la couverture exhaustive des 50 clés ambiguës ; aucune unicité générale des notations n'en est déduite.
  5. **R-G0-14** : partiellement résolue, non bloquante acceptée. Les 33 correspondances candidates et les 2 indéterminées sont préservées ; LX-03 reste indéterminée.
  6. **Signalements documentaires en entrée de G** (COL-RESP-03, R-G0-23, COL-EQ-01, R-G0-17) : consignés dans `RESERVES.md` et dans la source, **sans modification du manuscrit**, qui n'est pas nécessaire.
- **Application [CTRL]** :
  - `etat_G09.py --apply` : champ `etat_G09` ajouté après `etat_G07` aux **65 collisions historiques** (+65 lignes, 0 retirée) ; COL-POST-G07-01 reste séparée, dans sa section ;
  - section générée « État final G0.9 » en fin de `RESERVES.md` (+90 lignes, entre marqueurs) : 16 anomalies, 24 réserves, LX-03, synthèse des collisions et signalements pour G ;
  - cellules historiques inchangées ;
  - `etat_G09.py --check` conforme ; relance de `--apply` sans effet.
- **Correctif du contrôle de cohérence**, révélé par le test négatif : le motif « corrigée » acceptait « non corrigée ». Les négations (« non corrigée », « à appliquer ») sont maintenant exclues. A-G02-04, 10 et 13 ne sont justifiées que par leur actualisation déclarée, et A-G02-07 reste partiellement résolue.
- **Contrôles [CTRL]** :
  - `etat_G07 --check` (65 / 29), `consolidate_G05e --check`, `consolidate_G09 --check`, `render_registry --check` (référentiel canonique inchangé), `build_collisions` (sorties inchangées), `check_notations`, lots sur leurs clôtures, `a15_check`, `lean_doc_check` (G0.8 et G0.9-e), `lean_sites_check` : conformes ;
  - **119 tests réussis** (2 nouveaux : état final appliqué ; détection d'incohérences) ;
  - 0 fichier modifié parmi les manuscrits, figures, compagnons, référentiel canonique et références figées.
- Commit et push sur `harmonisation/g0`. **G0.9-f clôturée** ; G0.9-g et G0.9-h engagées conjointement.

## 14. G0.9-g — audit final (exécuté sur `aabaeae` ; validé et clôturé, § 16.1)

Toutes les exécutions de ce § sont **nouvelles** (G0.9-g) ; les résultats historiques comparés sont signalés comme tels.

### 14.1 Compilations intégrales [CTRL]

Copies hors dépôt de `aabaeae` et de `g0-baseline` (`c74fa04`), pdflatex, `SOURCE_DATE_EPOCH` fixé.

| Document | `g0-baseline` | État final | Écart et explication |
|---|---|---|---|
| Volume I | 0 0 0 0 ; 306 p. ; 525 labels ; over / under 2 / 7 | 0 0 0 0 ; **309 p.** ; **525 labels, numéros identiques** ; 2 / 8 ; 0 erreur, 0 renvoi ou citation non définis, 0 label multiple, 0 avertissement | +3 pages : G0.7 (308) puis A15 (+1, débordement de D.9) ; underfull +1 : effet de page de L6-E03 (G0.7 § 20.5) ; aucune compensation |
| Volume II | 0 0 0 ; 41 p. ; 19 labels ; 8 avertissements hyperref | 0 0 0 ; 42 p. ; 21 labels (19 historiques aux numéros identiques, plus `sec:granularites-execution` et `sec:morphismes-dynamiques`, G0.7) ; 8 avertissements | attendus (G0.7, L4) ; R-G0-07 inchangée |
| `certification_huit_episodes_V2` | 5 p., 11 labels | identique | — |
| `transmission_profondeur_finie_V2` | 4 p., 9 labels | identique | — |

Les PDF finaux sont identiques octet pour octet à ceux de la clôture de G0.9-d : aucun manuscrit n'a changé depuis.

**R-G0-21 confirmée** : volume I à 0 référence ni citation non définie (« résolue par constat », G0.9-f).

### 14.2 Inventaire lexical final [CTRL]

- Réextrait dans **`audits/G0/G0_09_inventory/`**, répertoire distinct. `G0_01_inventory/` est intact : `check_regression.py` donne 0 différence sur les colonnes d'origine, et le répertoire n'a pas changé depuis l'addendum B2a de G0.2.
- **Extraction déterministe** : deux exécutions identiques.

| Corpus | G0.1 | Final | Écart |
|---|---|---|---|
| Volume I | 11 697 | 11 995 | +298 (A +9, B +14, C +2, D +108, E +10, F +4, G +28, H +91, I +4, J +10, K −4, L +1, livre I −10, livre II +9, livre III +22) |
| Volume II | 3 605 | 3 668 | +63 |
| Compagnons | 1 419 | 1 419 | 0 |

Les écarts portent sur les fichiers édités par les lots (macros sémantiques, compléments de G0.7, A15, H816).

**`check_coverage.py` sur l'inventaire final** :
- `crosscheck` : 391 couples commande × fichier contrôlés, **0 écart** (408 à l'origine, avant le remplacement de \rho et d'autres glyphes par des macros) ;
- audit ρ : **60 ρ restants**, tous hors résolution d'observation (R1 48, valeur propre modale 8, rayon spectral 4, une fois réattribués). Les 395 ρ de résolution sont remplacés par \IWSRes. Les deux ρ classés « lecture_resolution » par le découpage en plages historiques (livre II l. 985 : taux R1 ; annexe C l. 1843 : valeur propre modale) sont des écarts de plage dus aux décalages de lignes, **pas des résidus** ;
- labels : volume I, 525 labels, aucun absent ; volume II, les deux labels ajoutés en G0.7 sont absents de l'`.aux` de référence G0.0 lu par le script, mais présents dans la compilation finale ;
- `latin` : écart −2 de `IWS_PART_I.tex`, limite historique du contrôle, déjà présente en G0.1.

### 14.3 Contrôles reproductibles [CTRL]

| Contrôle | Résultat |
|---|---|
| 20 motifs historiques | 0 occurrence (`check_notations.py`) ; `--inventaire --ref c74fa04` conforme |
| Macros | 16 (`iws-notations.sty`) ; deux copies identiques ; `check_macros_latex` conforme (pdflatex, lualatex, xelatex) |
| Référentiel | `render_registry --check` conforme ; deux régénérations identiques aux fichiers committés |
| Registre et catalogue | `consolidate_G09 --check`, `consolidate_G05e --check`, `etat_G07 --check` (65 / 29), `etat_G09 --check` : conformes |
| Raccord Lean | `build_lean_crosswalk --check` ; `lean_doc_check --applique` (G0.8-d) ; `lean_doc_check_G09e --applique` ; `lean_sites_check --check` : conformes |
| Calculs | `a15_check.py` (identique à la sortie de référence), `zeta_inf_check.py`, `audit_G07.py` : conformes |
| Générateurs | idempotents |
| Tests | **119 réussis** |

### 14.4 Lots : conformité historique et persistance (distinguées)

- **Conformité historique** (`apply_G07.py --controler`, chaque lot sur son état de clôture) : L1 `c163919`, L2 `ee610fc`, L3 `86589f0`, L4 `e9cd7a7`, L5 `02edfd9`, L6 `23acd16`, A15 `3bb8103`, H816 `e40a243` : **8 / 8 conformes**.
  - H816, dernier lot de sa série, est désormais ancré sur `e40a243`, comme A15. Sa fiche est inchangée.
  - Les fiches de G0.7, G0.8 et G0.9 sont inchangées depuis leurs clôtures.
- **Persistance dans le corpus courant** (`audits/G0/G0_09_controls/persistance_lots.py`, lecture seule, ajouté parce que les contrôles existants ne couvraient pas les textes rédactionnels de façon exhaustive) :
  - **98 / 98 sites rédactionnels présents** (L1 17, L2 10, L3 4, L4 32, L5 22, L6 3, A15 7, H816 3) ; aucun remplacé, aucun absent ;
  - les 692 sites de substitution (L1 à L4) sont couverts par les 20 motifs historiques à 0 ;
  - total des sites : 780 (G0.7) + 7 (A15) + 3 (H816).

### 14.5 Écarts attendus et régressions

- **Écarts attendus**, tous expliqués : pagination du volume I (+3) et underfull +1 ; 2 labels ajoutés au volume II ; inventaire (+298, +63) ; audit ρ (60 restants, 2 écarts de plage) ; `crosscheck` 408 → 391 ; labels du volume II absents de l'`.aux` de référence G0.0 ; écart `latin` −2 historique.
- **Régression effective : aucune.**

## 15. G0.9-h — références historiques (validées et clôturées, § 16.1)

| Référence | Constat [CTRL] |
|---|---|
| `g0-baseline` | tag annoté (local et `origin`) → `c74fa04` ; `main` (local et `origin`) = `c74fa04` |
| `g0.1-inventaire-ref` | tag (local et `origin`) → `05afddd` |
| Release `g0-baseline` | 4 PDF et `SHA256SUMS` présents ; empreintes SHA-256 des 4 PDF égales à celles du manifeste G0.0 |
| `reference_95`, `reference_301`, `reference_305`, `reference_E`, `reference_F` | un commit chacune, aucune modification depuis |
| Inventaire G0.1 | intact sur les colonnes d'origine ; inchangé depuis G0.2 (B2a) |
| États de clôture des lots | ancêtres de HEAD ; fiches inchangées depuis leurs clôtures |
| Figures | 0 fichier modifié depuis `g0-baseline` (`Volume_I/fig`, `Volume_II/fig`) |
| Preuves compagnons | 3 fichiers, SHA-256 égales au manifeste G0.0 ; `NOTES_V5_17.md` modifié par L4 (B7, L4-E31, L4-E32 ; attendu) |
| iws-lean | `main` et tag `annex-d-certified-v4.36.0` → `e9fb1a6` (local et `origin`) ; `annex-c-certified-v4.36.0` → `a9b7fc1` (local et `origin`) ; `g0.8-d/documentation` = `5aac567`, `g0.9/documentation` = `ed3c5bd` (local et `origin`) ; arbre propre ; aucun tag créé par G0 |
| IWS_minimality_package | `b1a9738` (`main` = `origin/main`), propre, non modifié |
| IWS_1 | `4240233` (`main` = `origin/main`), propre, non modifié |
| Raccord Lean dans IWS | `lean_crosswalk.csv` lié à `e9fb1a6` et au tag (identifiants complets vérifiés) ; tableau historique (état `23acd16`) inchangé |

**Constat [CONSTAT]** : le tag `annex-a-certified-v4.33.1` d'iws-lean (tag annoté, `e1dcb10`, 26/11/2026) existe en local mais **n'est pas présent sur `origin`**.
- Il est antérieur à G0 et n'a pas été créé par le chantier.
- Le README d'iws-lean y renvoie comme référence de la version certifiée v4.33.1.
- Aucune action n'est prise : publier ce tag serait une action extérieure, à décider, par exemple en G0.9-i dans le plan d'intégration.

## 16. Décisions demandées (G0.9-g et G0.9-h)

1. Valider les résultats de l'audit final et des références historiques (§§ 14–15), avec les écarts attendus et l'absence de régression.
2. Valider l'ancrage de H816 sur `e40a243` et le contrôle de persistance `persistance_lots.py`.
3. Valider l'inventaire final `audits/G0/G0_09_inventory/` (7,2 Mo) comme livrable à versionner, ou indiquer s'il doit rester hors dépôt.
4. Décider du traitement du tag `annex-a-certified-v4.33.1` absent de `origin` : simple constat, ou publication à inscrire au plan d'intégration de G0.9-i.
5. Autoriser le commit et le push des livrables de G0.9-g–h, puis l'engagement de G0.9-i.

### 16.1 Validation et clôture de G0.9-g et G0.9-h (01/12/2026)

- **G0.9-g validée intégralement** :
  - compilations des deux volumes et des compagnons ; numéros des labels historiques conservés ; variations de pagination expliquées ;
  - 119 tests ; 20 motifs à 0 ; 16 macros inchangées ; référentiel reproductible ;
  - ancrage de H816 sur `e40a243`, fiche inchangée ;
  - `persistance_lots.py`, avec la distinction entre la conformité historique des huit lots et la persistance des 98 corrections rédactionnelles.
- **R-G0-21 confirmée résolue par constat** sur l'état final compilé (0 référence ni citation non définie ; `compilations_finales.txt`).
- **Audit ρ** : les deux occurrences classées « lecture_resolution » (livre II l. 985 ; annexe C l. 1843) sont des **faux positifs** dus au décalage des lignes par rapport aux plages historiques. Ni l'extracteur ni le manuscrit ne sont modifiés.
- **Inventaire lexical final versionné intégralement** (`audits/G0/G0_09_inventory/`) :
  - 18 fichiers générés et un `MANIFEST.md` (corpus `aabaeae`, conditions d'extraction, commandes de reproduction, décomptes, SHA-256 de chaque fichier) ;
  - aucun fichier temporaire ni cache ;
  - inventaire historique `G0_01_inventory/` intact ; les deux inventaires sont les références de début et de fin de G0.
- **G0.9-h validée** : références historiques, figures, preuves compagnons et dépôts connexes intègres.
  - Le tag `annex-a-certified-v4.33.1` d'iws-lean (local, absent de `origin`) est consigné comme **simple constat historique antérieur à G0**. Il n'est pas publié dans le cadre de G0, et aucun tag n'est déplacé.
- **Résultats reproductibles versionnés** :
  - `audits/G0/G0_09_controls/compilations_finales.txt` : pages, erreurs, renvois, labels, débordements, avertissements et SHA-256 des PDF, pour `g0-baseline` et l'état final. Les PDF de base y sont des recompilations de comparaison ; la référence de G0.0 reste la release `g0-baseline` ;
  - `persistance_lots_output.txt`, rejoué par le test `PersistanceLots`.
- Commit conjoint de G0.9-g et G0.9-h, poussé sur `harmonisation/g0`. **G0.9-g et G0.9-h clôturées** ; G0.9-i engagée.

## 17. G0.9-i — clôture générale (validée, § 17.1)

**Livrables préparés, non committés :**

| Livrable | Contenu |
|---|---|
| `audits/G0/G0_09_synthese_finale.md` | synthèse autonome : références ; bilans notationnel, scientifique, Lean, technique et de reproductibilité ; état final des anomalies, collisions et réserves ; questions de recherche ouvertes ; conditions de clôture du `PLAN_G0.md` § 13 |
| `audits/G0/G0_09_final_manifest.md` (généré par `audits/G0/G0_09_controls/manifeste_final.py`, `--check`) | références historiques et finales des deux dépôts et des dépôts connexes (seules les références immuables sont lues) ; SHA-256 des sources des manuscrits et compagnons, des figures, du référentiel et des PDF compilés ; commit de référence `a914774` |
| `audits/G0/G0_09_controls/README_G09i.patch` | mise à jour proposée du README général : état final de G0, référentiel, bilan Lean reproduit et branches documentaires, copie contrôlée de `iws-notations.sty`, compilations finales, organisation du dépôt, portée non certifiante du tag (24 lignes, s'applique à `README.md`) |
| `audits/G0/G0_09_integration_plan.md` | plan d'intégration coordonné : avances rapides (IWS `main` ← `harmonisation/g0` ; iws-lean `main` ← `g0.9/documentation`, option A), ordre (iws-lean puis IWS, puis tag), contrôles avant et après, procédure de retour, branches conservées ; tag `annex-a` exclu |

**Tag proposé `iws-notations-v1.0`** :
- tag annoté sur le commit de clôture intégré à `main` d'IWS ;
- il identifie le corpus harmonisé et le référentiel notationnel consolidé, **pas une certification mathématique intégrale d'IWS** ;
- aucun tag dans iws-lean ; la référence de certification reste `e9fb1a6`.

**Point technique identifié** : avec l'option A (avance rapide de `main` d'iws-lean), deux contrôles exigent aujourd'hui « `main` = `e9fb1a6` ». Leur adaptation est prévue avant intégration (plan § 3).

**Non engagé** : aucun tag, aucune fusion, aucun push vers `main`, aucun commit de G0.9-i avant validation.

### 17.1 Validation de G0.9-i (01/12/2026)

- **Synthèse finale validée.** Bilans, état final des réserves et douze axes de recherche ouverts préservés.
  - Le tableau des références distingue désormais la certification Lean historique (`e9fb1a6`, tag non déplacé) de la position de `main` après intégration (iws-lean `ed3c5bd` ; IWS, commit de clôture).
  - c₁ et c₂ sont présentés comme des évaluations approchées, et la forme close comme exacte.
  - G0 n'est pas présenté comme l'achèvement scientifique d'IWS.
- **Manifeste final et README validés.**
  - Le différentiel du README est appliqué, complété par deux précisions : les trois périmètres distincts (corpus harmonisé, référentiel notationnel, périmètre certifié par Lean) et l'intégration des branches documentaires d'iws-lean à `main` par avance rapide. La trace du différentiel est `README_G09i.patch`.
  - Le manifeste ne lit que des références immuables.
- **Intégration** :
  - **option A** pour iws-lean : `main` avance par `--ff-only` vers `ed3c5bd`, tag `annex-d-certified-v4.36.0` maintenu sur `e9fb1a6` ;
  - IWS : `main` avance par `--ff-only` vers `harmonisation/g0` ;
  - pas de demande de fusion ; toutes les branches de travail conservées ; aucun tag historique publié ni déplacé ;
  - message du tag `iws-notations-v1.0` validé ; release dans IWS seulement, avec les 4 PDF et `SHA256SUMS`.
- **Contrôles adaptés** (`lean_doc_check.py --applique`, `lean_doc_check_G09e.py`) : `main` d'iws-lean n'admet que les deux positions autorisées, `e9fb1a6` (avant) et `ed3c5bd` (après), vérifiées en local et sur `origin` par le contrôle G0.9-e. Les contrôles du contenu formel et de la référence de certification sont inchangés. Sorties de référence régénérées.

## 18. Procès-verbal final de publication et clôture du chantier G0 (01/12/2026)

Procédure exécutée dans l'ordre validé (plan d'intégration, option A). Chaque étape n'a été engagée qu'après la conformité de la précédente. **Aucun incident** ; aucune réécriture forcée, aucune suppression ; toutes les branches de travail sont conservées.

| Étape | Opération | Résultat [CTRL] |
|---|---|---|
| 1 | Conditions initiales | arbres propres ; local = `origin` dans les deux dépôts ; avances rapides possibles (`c74fa04` ancêtre de `6ec4905` ; `e9fb1a6` ancêtre de `ed3c5bd`) ; tag de certification sur `e9fb1a6` ; aucun tag `iws-notations` préexistant ; `main` sans protection de branche |
| 2 | iws-lean : `git merge --ff-only ed3c5bd0fcb74874658c0d6f03c5bf61b5929b31` sur `main`, push | `main` local = `origin` = `ed3c5bd0fcb74874658c0d6f03c5bf61b5929b31` ; tag `annex-d-certified-v4.36.0` → `e9fb1a6728e458ab14aee37560633c27c5dbea03` (local et `origin`), non déplacé ; seuls `README.md` et les commentaires de `IWS/AnnexD/QuadraticTerm.lean` diffèrent de `e9fb1a6` ; `lean_doc_check.py --applique`, `lean_doc_check_G09e.py --applique` (positions autorisées de `main`, local et `origin`), `build_lean_crosswalk --check`, `lean_sites_check --check` conformes, sorties identiques aux références |
| 3 | IWS : `git merge --ff-only 6ec49050040ff3d23cb7ca583a7059e736164cd2` sur `main`, push | `main` local = `origin` = `6ec49050040ff3d23cb7ca583a7059e736164cd2` (commit de clôture G0.9-i) ; `g0-baseline` inchangé ; contrôles complets, 8 lots sur leurs clôtures, **120 tests** conformes sur `main` ; manifeste régénéré sur `main` : seule la ligne du commit de référence change, toutes les empreintes sont identiques |
| 4 | Compilations depuis `6ec4905` (copie hors dépôt) | volume I 0 0 0 0, volume II 0 0 0, compagnons sans erreur ; **4 PDF aux empreintes du manifeste final** |
| 5 | Tag annoté `iws-notations-v1.0` (message validé), push | objet de tag `72a2054ea313ac8b8727dfbf66153f0dc90afd29` → commit `6ec49050040ff3d23cb7ca583a7059e736164cd2` (local et `origin`) |
| 6 | Release `iws-notations-v1.0` (IWS seulement) | **https://github.com/bhurpeau/IWS/releases/tag/iws-notations-v1.0** ; publiée (ni brouillon ni préversion) ; notes avec renvois vers la synthèse finale, le manifeste, `RESERVES.md` et le référentiel ; mention explicite : pas de certification mathématique intégrale d'IWS |
| 7 | Vérification des fichiers publiés (empreintes SHA-256 calculées par GitHub) | 5 / 5 identiques aux fichiers locaux ; 4 PDF égaux au manifeste final |

**Empreintes vérifiées des PDF publiés (SHA-256)** :

| Fichier publié | Pages | SHA-256 |
|---|---|---|
| `IWS_volume_I_iws-notations-v1.0.pdf` | 309 | `9e19cdf1d0d302591e469c6a3ee5fe9694d96a29ac12a34b5019f0446c78a362` |
| `IWS_volume_II_v5_17_iws-notations-v1.0.pdf` | 42 | `d4510bec5d2ddbcc7bfed309d46c601900a6048f65fa2fdfcdbae7f6fc124946` |
| `certification_huit_episodes_V2_iws-notations-v1.0.pdf` | 5 | `ba7c2df61a4d3fad0ec8ec2bb681ffb4fbcb5360d9ee6d9fd228fb3df79f09b7` |
| `transmission_profondeur_finie_V2_iws-notations-v1.0.pdf` | 4 | `bb045b47d517551a23cde169f9875edba0b6f9700dacacc9da327671f1fc746a` |
| `SHA256SUMS` | — | `c6f630f04722491917ddd12829cc4dced11b92e1877e36d63fcea052ce6ba32d` |

**Position finale des branches principales et des références :**

| Dépôt | Référence | Commit |
|---|---|---|
| IWS | `main` | `6ec4905` (clôture G0.9-i), puis ce complément par avance rapide |
| IWS | `harmonisation/g0` (conservée) | identique à `main` après intégration de ce complément |
| IWS | tag `iws-notations-v1.0` | `6ec49050040ff3d23cb7ca583a7059e736164cd2` (non déplacé par ce complément) |
| IWS | tags `g0-baseline`, `g0.1-inventaire-ref` | `c74fa04`, `05afddd` (inchangés, local et `origin`) |
| iws-lean | `main` | `ed3c5bd0fcb74874658c0d6f03c5bf61b5929b31` |
| iws-lean | `g0.8-d/documentation`, `g0.9/documentation` (conservées) | `5aac567`, `ed3c5bd` |
| iws-lean | tags `annex-d-certified-v4.36.0`, `annex-c-certified-v4.36.0` | `e9fb1a6`, `a9b7fc1` (inchangés, local et `origin`) |
| iws-lean | tag `annex-a-certified-v4.33.1` | local seulement (`e1dcb10`), constat historique, non publié |
| IWS_minimality_package | `main` | `b1a9738`, propre, non modifié |
| IWS_1 | `main` | `4240233`, propre, non modifié |

**Intégrité des références historiques** : `reference_95/301/305/E/F`, inventaire G0.1, release `g0-baseline`, figures et sources des compagnons inchangés (G0.9-h, reconfirmé).

**Derniers contrôles** : ensemble des contrôles conforme, lots L1–L6, A15 et H816 conformes sur leurs clôtures, persistance 98 / 98, générateurs idempotents, **120 tests**.

**Le chantier G0 est clos.** Aucune nouvelle phase G0 ni campagne d'harmonisation n'est ouverte. Les suites relèvent du programme de recherche :
- questions ouvertes : synthèse finale § 7 ;
- signalements en entrée de G : `RESERVES.md`, « État final G0.9 ».

