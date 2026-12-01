# G0.9 — Plan détaillé : audit final et clôture du chantier G0

**Statut :** plan **validé le 01/12/2026** (§ 8). G0.9 ouverte ; G0.9-a engagée en lecture seule. Aucune modification du registre avant validation de la liste des entrées (G0.9-b).

Cadre : `PLAN_G0.md` § 13 (audit final et clôture). Ce plan le détaille à partir des reports validés pendant G0.7 et G0.8.

## 1. Références de départ

| Dépôt / référence | Identifiant | Rôle |
|---|---|---|
| IWS, base immuable | `c74fa047171ff51e308f1855d8f636add2ac33ca` (tag `g0-baseline`) | comparaison finale avec le manifeste G0.0 |
| IWS, départ de G0.9 | `7bdacd5d20711eb0ff71d1b7db44982b451af3a8` (`harmonisation/g0`, clôture de G0.8) | état contrôlé au début de G0.9 |
| Références figées IWS | `reference_95/`, `reference_301/`, `reference_305/`, `reference_E/`, `reference_F/` | champs historiques ; jamais modifiées |
| Clôtures de lots | L1 `c163919`, L2 `ee610fc`, L3 `86589f0`, L4 `e9cd7a7`, L5 `02edfd9`, L6 `23acd16` ; A15 `3bb8103` | contrôles historiques sur leurs états respectifs ; jamais réécrits |
| iws-lean, certification | `e9fb1a6728e458ab14aee37560633c27c5dbea03` (tag `annex-d-certified-v4.36.0`) | référence historique de certification |
| iws-lean, documentation | `5aac567b173f3f8cc7ce870b3553f19775cb4446` (branche `g0.8-d/documentation`) | actualisations documentaires G0.8-d |
| IWS_minimality_package | `b1a9738` | lecture seule |
| IWS_1 | `4240233` | lecture seule (provenance de figures) |

## 2. Contraintes

- **Aucune réouverture d'arbitrage**, sauf incohérence effective qui empêche la consolidation. Dans ce cas, l'agent consigne un dossier (constat, sites, décisions en conflit) et s'arrête, sans trancher.
- **Aucune question scientifique nouvelle** n'est résolue. Les réserves de recherche (R-G0-15 à 24, LX-03) sont classées, pas traitées.
- **Aucune régénération de figure.** Les figures sont contrôlées par empreinte contre `g0-baseline`.
- Aucune modification de Lean hors documentation (R-G0-08), aucune modification des preuves compagnons ni des dépôts connexes.
- Aucune fusion dans `main`, dans aucun dépôt. Aucun tag créé sans autorisation explicite.
- Champs historiques préservés : toute mise à jour d'état se fait dans un **champ nouveau** (sur le modèle de `etat_G07`, `consolidation_G05`, `resolution`), jamais en réécrivant un diagnostic antérieur.
- [CTRL] / [CONSTAT] / [HYP] distingués. Aucun résultat de contrôle non exécuté n'est marqué validé ; les résultats historiques reportés sont signalés comme tels.
- pdflatex reste le moteur de référence. Chaque sous-phase s'arrête à une porte de validation.

## 3. Reports à traiter

| # | Origine | Report | Sous-phase |
|---|---|---|---|
| 1 | G0.8 § 16 (1) | audit final : couverture, motifs interdits, références, intervolumes, compilation, figures | G0.9-g |
| 2 | G0.7 § 20.6 ; G0.8 § 16 (2) | contrôle éditorial de la synthèse de l'annexe H l. 816 (compatibilité avec la portée conditionnelle de T-1 ; S_𝒜^{-1}(∂A_{𝒫,𝔯}) → forme du corollaire) | G0.9-d |
| 3 | G0.8 § 16 (3) | R-G0-08 : sous-total de l'annexe D du README Lean, 124 → 128 | G0.9-e |
| 4 | G0.8 § 16 (4) | raccord Lean avec l'état final du manuscrit ; référence `iws-notations-v1.0` à reprendre au début de G | G0.9-e, G0.9-i |
| 5 | G0.8 § 16 (5) | classement des réserves maintenues (R-G0-04 à 07, R-G0-14 à 24, LX-03) | G0.9-f |
| 6 | G0.8 § 16 (6) | sort des branches `g0.8-d/documentation` (iws-lean) et `harmonisation/g0` (IWS) | G0.9-i |
| 7 | G0.7 § 19.4, T-1 | objets du cadre aligné de l'annexe H : Λ, « point de bascule », \mathcal Q_{𝒫,𝔯}(s) ; typage S_𝒜 : I → Λ, f = \mathcal Q ∘ S_𝒜 ; corollaire restreint aux lectures binaires ; statut descriptif de ∂A | G0.9-b |
| 8 | G0.7 § 19.4, S5 | `II.EFF.REACH`, `II.EFF.SUPPORT` définis dans le manuscrit (quantification existentielle, \mathcal B ∩ \Madm_x, G_1 seulement) ; \Reach^{flow} défini (sans entrée au registre) | G0.9-b |
| 9 | G0.7 § 19.4, S4 / D-A1 | `I.K.CLASS_RESPONSE` : « application globale de réponse », définition dans l'annexe G, codomaine (\mathcal Y_𝔯)^𝔅 | G0.9-b |
| 10 | G0.7 § 19.4, C4, C5, B1, B9 | désignations : présentation état–loi, non-commutativité des Kairos, fibres complète / admissible au flot, historicité structurelle ordinale | G0.9-b |
| 11 | A-G02-14 (G0.7, L5) | c₁ = −2,1779, c₂ = 0,3220 : valeurs appliquées à reporter dans le registre | G0.9-b |
| 12 | A-G02-15 (A15) | annulation exacte des termes en m₂, forme close c₂ = −ζc₁²/(3m₁A) : à reporter (I.D.BRANCH_EXPANSION_COEFFS, I.D.RESISTANT_BRANCH) | G0.9-b |
| 13 | A-G02-16 (G0.7, L5) | ζ_min → ζ_inf : 1 entrée au registre, 1 au canonique, 1 dans NOTATIONS | G0.9-b, G0.9-c |
| 14 | G0.7 § 19.4 | régénération du référentiel canonique et de `NOTATIONS.md` (non engagée en G0.7) | G0.9-c |
| 15 | G0.7 § 19.4, reports sémantiques | R-G0-20, R-G0-23, R-G0-17, R-G0-16, structure topologique de \mathcal C (non posée) : à classer, sans action scientifique | G0.9-f |
| 16 | G0.7 § 19.4 | état des 65 collisions (`etat_G07` : 29 appliquées, 36 documentaires) et des anomalies : état final à consigner | G0.9-f |
| 17 | STATUS (G0.0–G0.1) | R-G0-05, R-G0-06 (générateurs de figures), R-G0-07 (hyperref, volume II), R-G0-09 (labels du volume II) : à classer, sans régénération | G0.9-f |
| 18 | `PLAN_G0.md` § 13 | rapport de clôture, registre final, README synchronisé, tag proposé `iws-notations-v1.0` | G0.9-i |

## 4. Sous-phases

Chaque sous-phase produit un livrable, s'arrête à une porte de validation et ne commence qu'après la clôture de la précédente. Exception : G0.9-a, G0.9-d et G0.9-h sont en lecture seule et peuvent se faire en parallèle si l'auteur le demande.

### G0.9-a — État de départ et inventaire des reports (lecture seule)

- Vérifier les références du § 1 (identifiants complets, tags, ancêtres, arbres propres).
- Rejouer **tous** les contrôles existants à l'état `7bdacd5` : c'est l'état de départ de G0.9 (§ 5).
- Confronter le tableau du § 3 aux livrables, pour qu'aucun report validé ne manque ; noter pour chaque report son état réel (appliqué, partiellement appliqué, à appliquer). Exemple : les anomalies et les collisions ont déjà un état G0.7.
- Livrable : `G0_09_closure_report.md` §§ 1–2. Porte : validation de l'inventaire.

### G0.9-b — Consolidation finale du registre sémantique

- Nouveau bloc **`etat_final_G09`** par objet concerné, généré par un script `consolidate_G09.py` (`--apply` / `--check`) à partir d'une source rédigée (`consolidation_G09.yaml`). Chaque élément cite une décision du journal ou un lot appliqué (commit de clôture), et un site du manuscrit final.
- Contenu (reports 7 à 13) : définitions appliquées en T-1, S4 et S5 ; désignations C4, C5, B1, B9 ; valeurs et forme close (A-G02-14, A-G02-15) ; ζ_inf (A-G02-16). Le raccord Lean renvoie aux identifiants LX, sans recopie.
- Objets nouveaux (Λ, point de bascule, \mathcal Q_{𝒫,𝔯}, \Reach^{flow}) : ajout d'entrées au registre **seulement** pour des objets définis dans le manuscrit final. Liste soumise à validation avant ajout.
- Contrôles : champs historiques inchangés (`designation`, `notations`, `statut_definition`, `notation_canonique`) par rapport à `reference_305` ; bloc `consolidation_G05` inchangé ; traçabilité de chaque élément ; sélecteurs du registre qui retrouvent leurs sites dans le manuscrit final.
- Statuts AMBIGUOUS / UNDEFINED : requalification proposée seulement là où une définition a été effectivement appliquée. Proposition présentée, jamais appliquée d'office.
- Livrable : registre consolidé (non appliqué avant validation de la source). Porte : validation des rédactions, puis de l'application.

### G0.9-c — Régénération du référentiel canonique et de `NOTATIONS.md`

- `render_registry.py` à partir du registre consolidé et de `policy_G06.yaml`. La politique n'est actualisée que pour les reports validés (par exemple ζ_inf).
- Sorties : `canonical.yaml`, `conventions.yaml`, `forbidden_patterns.yaml`, `latex/iws-notations.sty`, `latex/test_iws_notations.tex`, `NOTATIONS.md`. Différentiel présenté avant écriture.
- `iws-notations.sty` est chargé par le volume I (L0). Toute variation des macros est donc suivie d'une compilation intégrale (G0.9-g), avec contrôle des labels et de la pagination. Une macro dont la sortie changerait sans décision n'est pas admise.
- Contrôles : `render_registry.py --check` (reproductibilité), `check_macros_latex.py`, `check_notations.py`, vingt motifs historiques et motifs interdits à 0 sur le manuscrit final.
- Porte : validation du différentiel du référentiel.

### G0.9-d — Contrôle éditorial de la synthèse de l'annexe H (l. 816)

- Lecture de la synthèse contre la portée conditionnelle de T-1 (corollaire restreint aux lectures binaires, f = \mathcal Q ∘ S_𝒜, ∂A descriptif).
- Constat [CTRL], puis, si un écart est confirmé, **proposition de rédaction** (texte historique, texte cible, hypothèses), présentée avant toute application. Une correction validée passe par un lot dédié (série distincte, sur le modèle d'A15), avec rétro-substitution et compilation.
- Aucune hypothèse topologique nouvelle (structure de \mathcal C non posée).
- Porte : validation du constat, puis de la rédaction éventuelle.

### G0.9-e — Raccord Lean final et R-G0-08

- `lean_crosswalk.csv` : le tableau historique (état IWS `23acd16` contre `e9fb1a6`) est **conservé**. Une vérification finale (mode à ajouter au générateur, ou tableau dérivé distinct) contrôle que chaque site du manuscrit cité existe toujours dans l'état final et met à jour, dans un champ séparé, le site final et la résolution. Le diagnostic historique n'est pas réécrit.
- **R-G0-08** : correction documentaire du README d'iws-lean (sous-total de l'annexe D 124 → 128), sur une branche documentaire dédiée. Le choix de la branche est soumis à décision (§ 7).
  - Contrôles : `lean_doc_check.py` étendu (seul le README est touché, aucune ligne de code, tag inchangé) et recomptage par module (`Ventilation.lean`), qui doit donner 438 + 14 + 35 + 12 + 2 + 276 + 128 = 905.
  - R-G0-08 est clôturée après correction et contrôle.
- Aucun énoncé, aucune définition, signature ou preuve n'est modifié ; aucun nouveau tag de certification n'est créé.
- Porte : présentation du différentiel avant application dans iws-lean, puis des résultats avant commit.

### G0.9-f — État final des collisions, anomalies et réserves

- Collisions : nouveau champ **`etat_G09`** (65 entrées) : appliquée (lot, commit), documentaire, ou difficulté maintenue. `etat_G05e`, `etat_G07` et `reference_F` restent inchangés.
- Anomalies A-G02-01 à 16 : état final (corrigée, appliquée, documentaire, ouverte) avec ses références. Les cellules historiques sont conservées en tête.
- Réserves R-G0-01 à 24, ainsi que LX-03 : classement selon `PLAN_G0.md` § 13 en **bloquante**, **non bloquante acceptée** ou **hors périmètre**, avec justification et responsable. Une ambiguïté qui touche un objet nécessaire à G ne peut pas être reportée silencieusement : elle est signalée comme bloquante potentielle et soumise à l'auteur.
- Porte : validation du classement (décision de l'auteur pour chaque réserve bloquante potentielle).

### G0.9-g — Compilations finales et contrôles reproductibles

- Compilation intégrale (pdflatex, `SOURCE_DATE_EPOCH` fixé) : volume I, volume II, preuves compagnons (compilées en lecture seule, sans modification). À relever : codes de retour, pages, erreurs, renvois et citations non définis, labels multiples, débordements, avertissements.
- Comparaison avec le manifeste G0.0 : labels (525 et 19 historiques, numéros), variations de pagination expliquées lot par lot (A15 : +1 page après D.9).
- Figures : empreintes SHA-256 des 15 fichiers comparées à `g0-baseline`, sans régénération.
- Contrôles : inventaire et couverture (`extract_symbols.py`, `check_coverage.py`), `check_regression.py`, `build_crosswalk.py` (intervolumes), `build_collisions.py`, `consolidate_G05e.py --check`, `render_registry.py --check`, `etat_G07.py --check`, `apply_G07.py --controler` (L1–L6, A15 et lots éventuels de G0.9, chacun sur sa référence), `audit_G07.py`, `zeta_inf_check.py`, `a15_check.py`, `build_lean_crosswalk.py --check`, `lean_doc_check.py --applique`, tests unitaires.
- Déterminisme : deux exécutions identiques pour les fichiers générés.
- Porte : validation des résultats.

### G0.9-h — Vérification des références historiques (lecture seule)

- `g0-baseline` = `c74fa04` ; release `g0-baseline` (4 PDF et `SHA256SUMS`) ; références figées `reference_95/301/305/E/F` : un commit chacune, aucune modification depuis.
- États de clôture des lots et fiches de G0.7 inchangés. Les trois niveaux de référence (base immuable, départ de lot, état courant) restent cohérents.
- Dépôts connexes : `iws-lean` (`main` et tag sur `e9fb1a6` ; branche documentaire), `IWS_minimality_package` `b1a9738`, `IWS_1` `4240233`. Arbres propres.
- Porte : constats intégrés au rapport de clôture.

### G0.9-i — Clôture générale et versionnement final

- `G0_09_closure_report.md` : conditions de clôture de `PLAN_G0.md` § 13, chacune avec sa preuve (contrôle exécuté, commit) ou sa réserve ; comparaison avec le manifeste initial ; résultats réellement observés.
- `STATUS.md` actualisé ; README d'IWS synchronisé avec l'état final (référentiel, contrôles, réserves).
- Versionnement **proposé, non exécuté** :
  - tag `iws-notations-v1.0` sur le commit de clôture, après validation humaine ;
  - plan d'intégration de `harmonisation/g0` et de `g0.8-d/documentation` (fusion, demande de fusion ou maintien en branche), soumis à décision ;
  - référence de cette version à reprendre dans Lean au début de G.
- Porte finale : acceptation du rapport de clôture et fixation de la version de référence.

## 5. Contrôles de départ (G0.9-a)

Tous les contrôles du § G0.9-g, exécutés à l'état `7bdacd5`, sans modification. Ils servent de point de comparaison pour chaque sous-phase. Résultats déjà observés à la clôture de G0.8, à reconfirmer et non reportés d'office :
- 106 tests ;
- lots conformes sur leurs références ;
- `etat_G07` 29 / 29 ;
- `lean_crosswalk.csv` à jour ;
- volume I 309 pages, 525 labels ;
- volume II identique à G0.7 (42 pages).

## 6. Livrables

- `audits/G0/G0_09_closure_report.md`, avec une section par sous-phase ;
- `notations/consolidation_G09.yaml` et `notations/scripts/consolidate_G09.py` (avec tests) ;
- registre consolidé, référentiel canonique et `NOTATIONS.md` régénérés ;
- `notations/collisions.yaml` (champ `etat_G09`), `RESERVES.md` et `STATUS.md` (état final), README d'IWS ;
- éventuel lot éditorial de l'annexe H ;
- différentiel et contrôles R-G0-08 (iws-lean, branche documentaire) ;
- aucune sortie de compilation dans les commits.

## 7. Décisions demandées pour valider le plan

1. Valider le découpage G0.9-a à G0.9-i, ainsi que ses portes.
2. R-G0-08 : branche iws-lean pour la correction 124 → 128, soit une **nouvelle branche documentaire `g0.9/documentation` issue de `5aac567`** (proposé, **retenu**, § 8), soit la poursuite de `g0.8-d/documentation`.
3. Annexe H l. 816 : traiter une correction éventuelle comme lot dédié (proposé), après validation du constat.
4. Objets nouveaux du registre (Λ, point de bascule, \mathcal Q_{𝒫,𝔯}, \Reach^{flow}) : ajout d'entrées autorisé en principe, liste à valider en G0.9-b.
5. Figures (R-G0-04 à 06) : classement sans régénération ni exécution des générateurs (proposé : non bloquantes acceptées, ou hors périmètre si l'auteur le juge).

## 8. Validation du plan (01/12/2026)

- **Clôture de G0.8** actée : IWS `7bdacd5`, iws-lean `5aac567`. Références historiques et tag `annex-d-certified-v4.36.0` préservés ; contrôles de clôture et reports validés.
- **Plan :** les neuf sous-phases et la couverture des 18 reports sont validées ; les sous-phases restent distinctes dans la documentation. Les portes peuvent être regroupées pour les opérations mécaniques dont les dépendances sont satisfaites (notamment G0.9-g et G0.9-h). En G0.9-b et G0.9-c, la liste des objets nouveaux et les choix de consolidation sont validés **avant** régénération. Aucun arbitrage rouvert, sauf incohérence effective empêchant la consolidation ; aucune investigation scientifique.
- **R-G0-08 :** branche `g0.9/documentation` issue de `5aac567` validée. Sous-total de l'annexe D 124 → 128, total 905 inchangé ; ventilation par module vérifiée ; fichiers Lean et copies `tex/` préservés. Pas de nouvelle compilation ni de nouvel audit des axiomes pour cette seule correction du README, à condition que l'intégrité du contenu formel soit contrôlée. Clôture de R-G0-08 après application et validation ; tag non déplacé.
- **Annexe H :** principe d'un lot éditorial dédié pour la synthèse de la l. 816 validé. Constat et texte cible éventuel présentés avant application. À préserver : portée conditionnelle du corollaire T-1, cadre des familles alignées, lecture binaire, frontière relative au domaine scalaire. Aucune topologie sur l'espace général des contenus survivants.
- **Registre final :** intégration des objets et constructions issus des décisions effectivement appliquées, validée dans son principe. Liste présentée en G0.9-b, en distinguant :
  - création effective d'un objet ;
  - précision ou correction d'une définition existante ;
  - changement de notation ;
  - nouvelle représentation d'un objet déjà recensé.
  Pas de duplication d'identifiants sémantiques ; champs historiques préservés ; état appliqué décrit dans les champs finaux ; pas de création systématique de macros.
- **Réserves :** R-G0-04 à R-G0-06 classées **non bloquantes acceptées** ; aucune régénération ni retouche graphique. Le bilan final distingue l'état de résolution, le caractère bloquant ou non pour G0 et le traitement futur éventuel. Les difficultés scientifiques non résolues restent ouvertes ; l'acceptation d'une réserve n'est pas sa résolution.
- **Versionnement :** principe du tag `iws-notations-v1.0` validé, à soumettre en G0.9-i. Ce tag identifie l'état harmonisé du corpus et du référentiel notationnel ; ce n'est **pas** un tag de certification mathématique. Plan d'intégration coordonné IWS / iws-lean à préparer. Aucun tag final ni aucune fusion avant validation explicite de la clôture générale.

