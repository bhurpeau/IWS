# G0.7 — Plan d'application des décisions aux manuscrits

**Statut : plan validé le 30/11/2026 (§ 8) ; L0 clôturé (§ 9) ; L1 en cours (§ 10).** G0.8 n'est pas ouverte.

**Sources :** journal `notations/decisions_G05.yaml` ; consolidation G0.5e (`G0_05e_consolidation.md` §§ 5–7, `consolidation_G05e.yaml`) ; référentiel G0.6 (`canonical.yaml`, `forbidden_patterns.yaml`, `iws-notations.sty`) ; `RESERVES.md` ; compilations de référence G0.0 (`G0_00_manifest.md` § 3.4).

## 1. Principes d'application

1. **Un lot = un commit**, validé avant le lot suivant. Chaque lot a sa fiche de sites (voir 5.1) et son rapport de contrôle.
2. **Sélecteurs sémantiques, pas de remplacement global.** Chaque substitution est rattachée à un site : fichier, borne de section (étiquette), expression avant, expression après, décisions. Un motif lexical sert à *contrôler* une portée, jamais à *appliquer* une substitution.
3. **Un seul passage par ligne.** Une ligne soumise à plusieurs décisions est transformée une seule fois, dans le lot qui porte la décision la plus tardive dans l'ordre de dépendance, puis contrôlée pour toutes ses décisions (G0.5e § 6).
4. **Notationnel et scientifique séparés.** Les lots L1 à L4 sont strictement notationnels ou terminologiques : le contenu mathématique doit être reconstitué à l'identique par rétro-substitution (5.2). Les corrections scientifiques et ajouts définitionnels déjà arbitrés sont isolés dans L5, avec leurs justifications et contrôles propres.
5. **Pas d'hypothèse nouvelle.** Une incohérence qui empêche l'application fidèle d'une décision est consignée et soumise à arbitrage, sans contournement rédactionnel. Les réserves ouvertes, dont R-G0-23 (non bloquante), restent ouvertes ; R-G0-04 et les contraintes sur les figures sans sources sont préservées.
6. **Emploi des macros (proposé, point 7.2).** Un glyphe remplacé dont la cible a une macro est écrit avec cette macro atomique : ρ → `\IWSRes`, u → `\IWSProbe`, Ω (livre III) → `\IWSProbeDom`, Ω (annexes H–K) → `\IWSRespMap`, Σ (annexes I–K) → `\IWSFront`, ϑ (annexe C, groupe A) → `\IWSDiag`, `\boldsymbol s` → `\IWSMem`, `\mathcal S` → `\IWSContents`. Le reste de l'écriture est conservé : `\mathcal Y_\rho` devient `\mathcal Y_{\IWSRes}` et non `\IWSObs`. Les macros de famille (`\IWSObs`, `\IWSResp`, `\IWSEquiv`, `\IWSSepDepth`, `\IWSSepDist`, `\IWSGlobResp`) sont réservées aux écritures nouvelles (L5). Les cibles sans macro (R_∞, \widehat R, a_g, a_x, D_r, \mathfrak G_N, \mathcal A_1, j_0) sont écrites littéralement. Les occurrences conservées (𝔛, 𝔅…) ne sont pas réécrites.

## 2. Documents et points d'entrée

| Document | Point d'entrée (référence G0.0) | Concerné par G0.7 | Macros |
|---|---|---|---|
| Volume I | `Volume_I/main.tex` : pdflatex, bibtex, pdflatex ×2 (306 p., 525 labels) ; livres I–III, annexes A–L et `TABLE_ENONCES.tex` inclus par `\input` | oui : L0–L6 | oui (L0) |
| Volume II | `IWS_volume_II_…_v5_17.tex` : pdflatex ×3 (41 p., 19 labels) | oui : L1 (C6, D-A4), L4, L5 (S5, à confirmer) | non : aucune cible du volume II n'a de macro |
| Compagnons | `certification_huit_episodes_V2.tex`, `transmission_profondeur_finie_V2.tex` : pdflatex ×2 | non (aucune notation cible) | non |
| Planches | `fig/planche_II_reste.tex`, `fig/planche_III_question.tex` (autonomes) ; `planche_I_sillon.tex` sans préambule (R-G0-06) | L6 (audit) | non |
| Figures scientifiques | images ; F-III.9, F-III.10 (Σ_P) ; figure `margin_first_crossing_N9` (B5-NOT) | L6 | — |

[CONSTAT] Le préambule du volume I prévoit une branche LuaLaTeX (`\ifLuaTeX … selnolig`). Sur la copie **non modifiée**, LuaLaTeX s'arrête sur une erreur `selnolig` (le paquet exige `fontspec`, non chargé), puis produit 306 pages en mode non interactif. Ce point d'entrée n'est donc pas fonctionnel avant G0.7 ; il n'est pas une référence et n'est pas corrigé ici (proposition d'enregistrement : 7.5).

## 3. Lots et dépendances

| Lot | Objet | Décisions | Dépend de |
|---|---|---|---|
| **L0** | Chargement de `iws-notations.sty` (volume I) | G0.6 | — |
| **L1** | Cadre observationnel : résolution 𝔯, domaine 𝔛, profondeur, vocabulaire du quotient | C1, C2, S3, S6, C6, D-A4 | L0 |
| **L2** | Sondes, cartes de réponse, frontières, contenus, appropriation (avec le ρ des lignes conjointes) | C1 (lignes conjointes), C8–C10, C8-C10-COMPL, C7, C7-COMPL, D-A3, D-B1, D-C (\mathcal A_1) | L0, L1 |
| **L3** | Noyau dynamique et réductions : enveloppe, borne asymptotique, coefficients du développement, diagonale interne | D-B2, D-C (R_b, \mathcal G_N), D-B4, D-B4-COMPL, C9, C9-COMPL, D-A2 | L0 (seulement pour \IWSDiag) |
| **L4** | Corrections locales et terminologiques (volumes I et II) | C4, C4-COMPL, C5, B1, B2, B3, B5-NOT, B7, B9 | — |
| **L5** | Compléments définitionnels et corrections scientifiques déjà arbitrés | S4/D-A1, D-A1-COMPL, S5, S7, D2 (A-G02-14), A-G02-16 | L1, L2 |
| **L6** | Figures et audit transversal | R-G0-04, R-G0-05, R-G0-06, B5-NOT (figure), contrôles manuels, R-G0-21 | L1–L5 |

- **Ordre proposé :** L0, L1, L2, L3, L4, L5, L6. L3 ne partage aucune ligne avec L1 et L2 [CTRL : 0 ligne commune entre les motifs de L3 et ceux de L1, L2] ; L4 porte sur le volume II, le livre I l. 1380 et `TABLE_ENONCES.tex`, hors des portées de L1 et L2 (le site C4, diffus, sera vérifié ligne à ligne). Ils peuvent donc être avancés sans risque, mais restent séquentiels : un lot à la fois.
- **Pourquoi L1 et L2 sont séparés malgré C1.** Sur 395 ρ, 89 (84 lignes) se trouvent sur des lignes qui portent aussi Ω, u, Σ, \mathcal S ou D. Ces lignes sont transformées en un seul passage dans L2. L1 traite les 306 autres.
- **Transformations conjointes préservées.** L'enveloppe et sa borne asymptotique (D-B2 et D-C : livre I l. 1063 et 1133, un passage chacune) et les coefficients du développement (D-B4 et D-B4-COMPL : 12 sites, annexe D et livre II dans le même lot) sont traités dans L3. Les lignes multi-décisions des annexes H et J (l. 203, 594 ; l. 121, 126, 128) le sont dans L2.

## 4. Contenu des lots et décomptes de référence

Les décomptes sont des occurrences de glyphes relevées par `check_notations.py` sur l'état actuel [CTRL] ; ils ne s'additionnent pas en nombre de modifications (G0.5e § 6). Le nombre réel de lignes modifiées sera établi par le différentiel de chaque lot.

### L0 — Chargement technique

Ajout d'une ligne `\usepackage{iws-notations}` dans le préambule de `Volume_I/main.tex`, après `\usepackage{amsmath,amssymb}` ; aucune expression mathématique modifiée. Résultat : § 6.

### L1 — Cadre observationnel

| Intervention | Portée | Référence |
|---|---|---|
| ρ → `\IWSRes` (C1), hors lignes conjointes de L2 | annexe G 109 ; annexe L 58 ; livre III 77 ; annexe H 25 ; annexe I 17 ; annexe K 17 ; annexe J 2 ; main.tex 1 | **306** ρ (les autres ρ des volumes sont préservés : 48 / 8 / 4) |
| déclarations doubles de \mathfrak X alignées sur S1 ; libellé de l'annexe G l. 46 (C2) | annexe G | contrôle manuel |
| d_𝔯 : distance déclarée, locale, non canonique (S3) | annexe I | inclus dans les ρ |
| désignations complètes de la profondeur (C6, C8-C10-COMPL) | volume I ≈ 10 sites, main.tex l. 176 ; volume II l. 318–320 | motif P-C6-PROF : **1** ; reste manuel |
| « dans une fibre » au volume II l. 1150 ; renvoi dans l'annexe G (clause de domaine) ; encadré « Vocabulaire » (D-A4) | volume II, annexe G | contrôle manuel |

### L2 — Sondes, cartes de réponse, frontières, appropriation

| Intervention | Référence |
|---|---|
| ρ des lignes conjointes → `\IWSRes` (C1) | **89** (84 lignes : annexe H 31, annexe I 29, annexe K 12, livre III 10, annexe J 7) |
| Ω → `\IWSProbeDom` (livre III) ; u → `\IWSProbe` (livre III ; livre II l. 1822–1827) ; renvoi anticipé du livre II (C8–C10, C8-C10-COMPL) | **28** ; **53** et **4** |
| Ω → `\IWSRespMap` (annexes H–K) | **72** (H 36, I 20, J 7, K 9) |
| Σ → `\IWSFront` (annexes I–K) ; suppression de Σ_ext et de l'entrée de la table de notation de l'annexe H (C7, C7-COMPL) | **34** (I 9, J 21, K 4) ; **6** |
| `\boldsymbol s` → `\IWSMem` (annexe F) ; `\mathcal S` → `\IWSContents`, désignation en toutes lettres (annexe H l. 203, 293, 594) ; contrôle de l'hypothèse topologique de la l. 594 (D-A3) | **6** ; **3** |
| D → D_r (annexe J, 12 sites, l. 65–253 ; partition D_r = K_κ ⊔ ⨆ C préservée) (D-B1) | **12** (11 lignes) |
| \mathcal A → \mathcal A_1 (livre II l. 644, 648, 651 ; énoncé conservé) (D-C, Ap-1) | **3** |

En tout, 193 lignes sont concernées. Les lignes multi-décisions de G0.5e § 6 (annexe H l. 203, 594 ; annexe J l. 121, 126, 128) sont traitées chacune en un seul passage.

### L3 — Noyau dynamique et réductions

| Intervention | Référence |
|---|---|
| C = b/(2a) → R_∞ (livre I l. 1057, 1063, 1117, 1133 ; annexe B l. 815, 824, 841, 857, 861) (D-B2) | **4** et **5** |
| R_b → \widehat R (livre I, 14 sites, l. 1049–1177) ; l. 1063 et 1133 conjointes avec D-B2 (D-C, Rb-1) | **14** |
| \mathcal G_N → \mathfrak G_N (livre I l. 764) (D-C) | **1** |
| a_1, a_2 → a_g, a_x : annexe D 7 sites (8 occurrences, la l. 721 en porte deux) et livre II 5 sites ; écrire `a_{x}x` (CONV-12) ; a_3 et le jeu de Routh–Hurwitz inchangés (D-B4, D-B4-COMPL) | **8** et **5** |
| annexe C : ϑ → `\IWSDiag` (groupe A, 18) ; θ direct (groupe B, 17 ; renommage ϑ = θ de la l. 976 et renvoi de la l. 1398 reformulés) ; θ^* = (θ_1^*, 0) (groupe C, 5) (C9, C9-COMPL) | **40** |
| qualifications de θ : composante de trace (annexe F l. 740–744, 862), horloge intermédiaire (près de l'annexe H l. 63) ; synonymie θ_∞ ≡ θ_0(g) documentée (D-A2) | contrôle manuel |

En tout, 77 occurrences sur 70 lignes.

### L4 — Corrections locales et terminologiques

| Intervention | Document | Référence |
|---|---|---|
| « présentation état–loi » (C4, C4-COMPL) | volume I | périmètre de ≈ 40 occurrences techniques (48 emplois), manuel |
| « non-commutativité des Kairos » (C5) | livre I l. 1380 ; `TABLE_ENONCES.tex` l. 27 | 2 sites |
| classement des 10 emplois de « fibre d'opacité » (B1) | volume II | 10 |
| « Supp = C » → Supp^{G_1}_{\M}(C) = C, renvoi et condition rappelée (B2) | volume II l. 300 | 1 |
| reformulation des l. 504–506 (granularités et exécutions), sans hypothèse supprimée ; R-G0-22 maintenue (B3) | volume II | 1 passage |
| q → j_0, nœud du bloc du premier franchissement ; q, q_0 conservés pour le paramètre de protocole ; rattachement de \operatorname{mar}_q^{(r)} (l. 1265) à vérifier (B5-NOT) | volume II l. 1262–1286 | **17**, aucun motif lexical sûr (fiche de sites) |
| désignation qualifiée de la famille d'hypothèses dans les renvois (B7) | volume II | manuel |
| titre l. 571 qualifié (B9.1) ; K = 7 → « jusqu'au septième Kairos » (B9.9) | volume II l. 571, 1286, 1291 | motif P-B9-K7 : **3** |

B2 et B3 sont éditoriaux mais à portée scientifique : le contrôle vérifie qu'aucune hypothèse nécessaire à un résultat ultérieur n'est supprimée.

### L5 — Compléments définitionnels et corrections scientifiques arbitrés (isolés)

| Intervention | Décision | Contrôle spécifique |
|---|---|---|
| définition de l'application globale de réponse \mathcal R^{𝔅,𝔯} : 𝔛 → (\mathcal Y_𝔯)^𝔅 dans l'annexe G ; annexe K l. 101 et 348 ; renvoi du livre II | S4, D-A1 | codomaine sans symbole ni structure ajoutés ; R-G0-17 maintenue |
| raccord du livre III l. 333–344 reformulé ; résolution binaire présentée (annexe G l. 293–297) | D-A1-COMPL | R-G0-23 ouverte, non bloquante ; aucune identification nouvelle |
| Reach^{flow}_{\mathcal B}(I) : définition validée (forme indicative du dossier G0.5a § 18) | S5, CLOTURE-G05a | site d'insertion à confirmer par l'auteur avant application ; R-G0-20 ouverte |
| reset : P⁺ = r_P P⁻ écriture générale, P⁺ = r_P Θ là où le déclenchement exact au seuil est établi ; gardes et domaines inchangés | S7 | fiche site par site avec justification |
| c₁ = −2,1779, c₂ = 0,3220 (livre II l. 482, 484 ; annexe D l. 809 ; annexe F l. 319) ; dépendant : annexe F l. 330, −0,1411 → −0,1412 | D2 (A-G02-14) | recalcul `G0_03_crosswalk/D2_resistant_branch.md` rejoué ; `D2_occurrences.csv` |
| ζ_min → infimum ζ_inf(k) comme définition générale ; hypothèses exactes des résultats Lean (ζ < 1 pour l'équivalence d'existence) | CLOTURE-G05a (A-G02-16) | aucune valeur numérique modifiée sans vérification préalable ; Lean non modifié |

**Exclu de L5 :** A-G02-15 (annulation exacte des termes en m₂), qui est ouverte et non arbitrée. Elle n'est pas appliquée.

### L6 — Figures et audit transversal

- **Figures :**
  - F-III.9 et F-III.10 (Σ_P) : régénération depuis les sources ; à défaut, correction strictement graphique ; sinon, conservation provisoire avec légende (R-G0-04 non levée avant résolution effective) ;
  - contenu de la figure `margin_first_crossing_N9` (B5-NOT) ;
  - inspection des inscriptions des figures (ρ, Ω, u, Σ, R_b, ϑ) ;
  - R-G0-05 et R-G0-06.
  
  Aucune reconstruction approximative.
- **Audit transversal :**
  - `check_notations.py` : 0 occurrence sur les 20 motifs ;
  - les 10 contrôles manuels ;
  - compilation de tous les points d'entrée ;
  - inventaire des labels (525 / 19) ;
  - références non résolues (R-G0-21) ;
  - signets hyperref (R-G0-07) ;
  - titres de section portant une macro (`\texorpdfstring`).
- **Mise à jour de l'état « appliqué »** (registre, catalogue, anomalies « arbitrée, à appliquer » → « corrigée ») : seulement sur autorisation explicite.

## 5. Contrôles d'application (chaque lot L1–L5)

### 5.1 Fiche de sites

Chaque lot reçoit une fiche `notations/G07/lot_Lk.yaml` : un site par entrée (fichier, borne d'étiquette ou de section, expression avant, expression après, décisions, nature notationnelle ou scientifique).

Un script `notations/scripts/apply_G07.py` applique la fiche en refusant tout site dont l'expression avant est absente ou ambiguë dans sa borne. Le script et `check_G07.py` seront écrits et testés au début de L1, avant toute transformation.

### 5.2 Contrôles

| Contrôle | Méthode | Automatisé |
|---|---|---|
| Réconciliation attendu / transformé | nombre de sites appliqués = fiche ; occurrences retirées par motif = décompte du § 4 | oui |
| Motifs interdits dans leur portée | `check_notations.py --motif` : 0 dans la portée du lot ; autres motifs inchangés | oui |
| Contrôle positif | occurrences introduites (`\IWSRes`, `\IWSProbe`, R_∞…) dans la portée = occurrences retirées | oui, pour les cibles lexicales |
| Compilation | séquence de référence G0.0 sur chaque document concerné : code 0, pages, 0 erreur, 0 référence ou citation non définie ; avertissements comparés au journal de référence | oui |
| Références et identifiants LaTeX | ensemble des `\label` du source inchangé ; `\newlabel` du `.aux` identiques hors numéros de page et lignes source | oui |
| Différentiel | `git diff --word-diff` relu ; toute ligne modifiée appartient à un site de la fiche | oui (appartenance) + relecture |
| Préservation du contenu mathématique | rétro-substitution contrôlée à partir des informations du site (expression avant et après de la fiche), pour les substitutions notationnelles pures ; contrôle différentiel explicite du sens pour les suppressions de symboles, les convergences notationnelles, les reformulations rédactionnelles et L5 (§ 8, point 5) | oui (sites inversibles) ; relecture motivée (autres sites) |

**L'annulation des compteurs de motifs interdits ne constitue pas à elle seule une preuve de conformité.** Elle ne vaut qu'accompagnée de la réconciliation, de la rétro-substitution et de la relecture du différentiel.

## 6. Résultat du lot technique initial (L0)

**Méthode** [CTRL] :
- deux copies isolées de `Volume_I/` dans le répertoire temporaire de session : l'une non modifiée, l'autre avec une seule ligne ajoutée, `\usepackage{iws-notations}`, après `\usepackage{amsmath,amssymb}`, et une copie de `iws-notations.sty` ;
- séquence de référence G0.0 (pdflatex, bibtex, pdflatex ×2), `SOURCE_DATE_EPOCH` fixé.

Le dépôt n'est pas modifié.

| Contrôle | pdflatex (référence) | lualatex (point d'entrée secondaire) |
|---|---|---|
| Codes de sortie, non modifiée / modifiée | 0 0 0 0 / 0 0 0 0 | 1 0 1 1 / 1 0 1 1 (erreur `selnolig` préexistante, § 2) |
| Pages | 306 / 306 (= référence G0.0) | 306 / 306 |
| Erreurs ; références non définies | 0 ; 0 / 0 ; 0 | 1 (préexistante) ; 0 / identique |
| Débordements (overfull / underfull) | 2 / 7, identiques (= référence G0.0) | 2 / 5, identiques |
| `.aux` (525 labels) | identiques, hors `srcline` des signets (décalage d'une ligne dû à la ligne ajoutée) | idem |
| `.bbl` | identiques | identiques |
| Texte extrait du PDF | identique | identique |
| PDF | **identiques octet pour octet** | identiques hors identifiant `/ID` du PDF |
| Chargement | `iws-notations.sty` lu (journal) ; aucune redéfinition, aucun conflit avec babel (français), hyperref, tcolorbox, natbib | idem |

**Conclusion [CTRL] :** le chargement de la feuille de style ne change rien au volume I compilé avec le point d'entrée de référence. La compatibilité avec le préambule du volume II (chargée avant ou après) est établie en G0.6. Le volume II et les compagnons ne sont pas concernés.

**Mode de mise à disposition de la feuille de style (point 7.3)** :
- **(a) recommandé :** `render_registry.py` génère aussi une copie identique `Volume_I/iws-notations.sty` (contrôlée par `--check`), et `main.tex` charge `\usepackage{iws-notations}`. Le volume reste compilable de façon autonome depuis son répertoire, comme pour une soumission. C'est la configuration testée.
- **(b) :** `\usepackage{../notations/latex/iws-notations}`. Le volume dépend alors de l'arborescence du dépôt, et LaTeX signale un écart entre le nom demandé et le nom déclaré du paquet. Non retenue.

## 7. Points soumis à validation

1. Le découpage L0–L6, l'ordre et les dépendances (§ 3), notamment le traitement du ρ des 84 lignes conjointes dans L2 plutôt que dans L1.
2. La règle d'emploi des macros (§ 1, principe 6) : macros atomiques pour les glyphes remplacés ; macros de famille réservées aux écritures nouvelles ; occurrences conservées non réécrites.
3. L0 : mode (a), copie générée dans `Volume_I/` et une ligne dans `main.tex`. Sur validation, L0 sera appliqué et committé seul, puis contrôlé comme en § 6.
4. L5 : application des corrections D2 et ζ_min et de la définition S5, dont le site d'insertion est à confirmer. A-G02-15 en est exclue.
5. [CONSTAT] Le point d'entrée LuaLaTeX du volume I échoue avant G0.7 (`selnolig` sans `fontspec`). Proposition : l'enregistrer comme réserve documentaire, sans correction en G0.7 sauf décision contraire.

## 8. Validation du plan (30/11/2026)

L'auteur valide :
1. **Lots et ordre :** L0 à L6, leur ordre et leurs dépendances ; la répartition des 395 ρ entre L1 (306) et L2 (89) ; les expressions conjointes traitées dans un même lot.
2. **Contrôles intermédiaires propres à chaque lot :** une occurrence dont le traitement est prévu dans un lot ultérieur ne constitue pas une non-conformité intermédiaire. Chaque lot est contrôlé sur sa propre portée ; les motifs des lots suivants doivent garder leur décompte de référence.
3. **Emploi des macros :**
   - macros dédiées pour les notations effectivement remplacées ;
   - macros de famille pour les écritures nouvelles de L5 ;
   - écritures existantes non concernées par les décisions conservées ;
   - LaTeX direct pour les notations locales sans macro.
   
   Aucune refactorisation générale des manuscrits.
4. **L0, mode (a) :** copie de `iws-notations.sty` dans `Volume_I/`, strictement générée par `render_registry.py`, couverte par `--check`, sans maintenance manuelle ; ajout de `\usepackage{iws-notations}` dans `main.tex` ; aucun autre préambule ni aucune expression modifiés.
5. **Contrôles des transformations ultérieures :**
   - fiches d'application site par site ;
   - pour les substitutions notationnelles pures, rétro-substitution contrôlée **à partir des informations propres à chaque site modifié**, sans supposer que les transformations sont globalement inversibles ;
   - pour les suppressions de symboles (Σ_ext), les convergences notationnelles (plusieurs écritures historiques vers une cible) et les reformulations rédactionnelles, contrôle différentiel explicite de la préservation du sens ;
   - contrôles positifs, motifs interdits, compilations et identifiants LaTeX maintenus.
   
   Le § 5.2 est précisé en ce sens : la rétro-substitution ne s'applique pas aux sites non inversibles, qui relèvent du contrôle différentiel.
6. **L5 :**
   - les fiches distinguent les **compléments définitionnels** (D-A1, D-A1-COMPL, S5) et les **corrections mathématiques** (S7, A-G02-14, A-G02-16) ;
   - le site d'insertion de S5 est confirmé avant application, en préservant les dépendances entre définitions, les domaines admissibles et les conditions sur les valeurs unilatérales ;
   - R-G0-20 et R-G0-23 restent ouvertes ;
   - les justifications et contrôles spécifiques de S7, A-G02-14 et A-G02-16 sont préservés ;
   - A-G02-15 est exclue ;
   - aucune nouvelle démonstration ni hypothèse scientifique.
7. **LuaLaTeX :** l'échec préexistant est documenté comme réserve technique non bloquante (R-G0-24), qualifiée de non-régression et non corrigée dans L0. pdflatex reste le moteur de référence des manuscrits.

## 9. Résultat effectif de L0 (30/11/2026)

**Validé définitivement sans ajustement le 30/11/2026 ; L0 clôturé.** L'état compilé de L0 sert de référence immédiate pour L1 ; les références figées de G0.0 sont préservées. R-G0-24 reste ouverte, technique et non bloquante.

**Modifications :**

| Fichier | Modification |
|---|---|
| `Volume_I/main.tex` | une ligne ajoutée après `\usepackage{amsmath,amssymb}` : `\usepackage{iws-notations} % macros sémantiques G0.6 ; copie générée par notations/scripts/render_registry.py` |
| `Volume_I/iws-notations.sty` | nouveau fichier, généré (sortie `sty_vol1`), identique octet pour octet à `notations/latex/iws-notations.sty` |
| `notations/scripts/render_registry.py` | sortie `sty_vol1` ajoutée ; même contenu que `sty` ; couverte par `--check` |
| `notations/scripts/tests/test_canonical.py` | test `test_copie_volume_I_identique` |

Aucune expression mathématique, aucun autre préambule, aucune figure ni preuve compagnon ne sont modifiés.

**Contrôles [CTRL]** — compilation de référence G0.0 (pdflatex, bibtex, pdflatex ×2, TeX Live 2026, `SOURCE_DATE_EPOCH` fixé) sur une copie du seul répertoire `Volume_I/` de l'arbre de travail, comparée à `Volume_I/` extrait de `HEAD` :

| Contrôle | Avant L0 (`HEAD`) | Après L0 |
|---|---|---|
| Codes de sortie | 0 0 0 0 | 0 0 0 0 |
| Pages | 306 | 306 (= référence G0.0) |
| Erreurs ; références ou citations non définies | 0 ; 0 | 0 ; 0 |
| Overfull / underfull | 2 / 7 | 2 / 7 (= référence G0.0) |
| Labels (`\newlabel`) | 525 | 525, identiques |
| `.bbl` | — | identique |
| Avertissements du journal | — | identiques |
| PDF | — | **identique octet pour octet** |
| Feuille de style lue | — | `./iws-notations.sty`, la copie locale : le volume compile sans accès au reste du dépôt |

**Écarts techniques attendus, et seuls constatés :**
- 18 entrées de signets du `.aux` ont leur numéro de ligne source (`srcline`) augmenté de 1, effet de la ligne ajoutée. Le `.aux` est identique une fois ce champ retiré.
- Le journal de compilation mentionne le chargement de `iws-notations.sty`.

**Contrôles de génération et de non-régression :**
- `render_registry.py --check` conforme. Témoin négatif : une copie altérée à la main est détectée (« fichier généré absent ou différent : Volume_I/iws-notations.sty »), puis la copie est restaurée par régénération.
- Conformes : `consolidate_G05e.py --check`, `build_collisions.py`, `build_crosswalk.py`, `check_regression.py` (inventaires G0.1 : 0 différence), `check_notations.py --inventaire` (20 / 20, décomptes de référence inchangés), `check_macros_latex.py` (trois moteurs).
- 60 tests passent.
- Les dépôts connexes sont propres (iws-lean `e9fb1a6`, IWS_minimality_package `b1a9738`, IWS_1 `4240233`).

**Commit envisagé (après validation) :** `Volume_I/main.tex`, `Volume_I/iws-notations.sty`, `notations/scripts/render_registry.py`, `notations/scripts/tests/test_canonical.py`, `audits/G0/G0_07_application_plan.md`, `audits/G0/RESERVES.md`, `audits/G0/STATUS.md`. Aucune sortie de compilation (elles sont toutes hors dépôt).

## 10. Lot L1 — cadre observationnel (30/11/2026 ; validé le 01/12/2026)

**Base :** état compilé de L0 (`6a637c8`). Résultat validé par l'auteur (§ 10.5), committé et poussé.

### 10.1 Fiche et application

**Fiche** (`notations/G07/`) :
- 17 sites rédactionnels rédigés (`lot_L1_redactionnel.yaml`) ;
- 300 sites de substitution générés depuis l'état de base ;
- au total, la fiche complète générée `lot_L1.yaml` compte 317 sites.

**Script** `notations/scripts/apply_G07.py` :
- il lit l'état de base par `git show`, construit et vérifie la fiche, puis applique le lot ;
- il refuse :
  - un texte « avant » absent ou non unique ;
  - un site rédactionnel qui change le nombre de lignes ;
  - un chevauchement de sites ;
  - un fichier différent de l'état de base ;
- options : `--controler` pour les contrôles, `--retro` pour la copie de rendu.

**Sélection des ρ :**
- **Motif :** P-C1-RHO.
- **Exclusions :**
  - les 84 lignes réservées à L2, c'est-à-dire les lignes portant un motif de L2 ;
  - les ρ situés dans un site rédactionnel, qui sont traités par ce site (un seul passage par ligne).
- **Réconciliation [CTRL] :** 300 sites de substitution et 6 ρ inclus dans 5 sites rédactionnels, soit les **306** ρ de L1.

| Fichier | Substitutions ρ | Sites rédactionnels (ρ inclus) |
|---|---|---|
| annexe G | 109 | 4 (0) |
| annexe L | 56 | 5 (2) |
| livre III | 73 | 3 (4) |
| annexe H | 25 | — |
| annexe I | 17 | 1 (0) |
| annexe K | 17 | — |
| annexe J | 2 | — |
| `main.tex` | 1 | 1 (0) |
| volume II | — | 3 (0) |

### 10.2 Sites rédactionnels (contrôle différentiel du sens)

Aucun de ces sites n'est une substitution pure. Pour chacun, le texte provient d'une proposition ou d'une décision du journal ; aucune hypothèse, définition ni relation nouvelle n'est introduite.

| Site | Décisions | Avant → après | Contrôle du sens |
|---|---|---|---|
| E01 annexe G l. 46–47 | C2, S1 | « l'ensemble des états complets ou, plus généralement, des présentations de systèmes admises dans le Tome III » → « le domaine déclaré de réalisations soumises à comparaison observationnelle. La comparaison des états complets d'un système fixé en est un cas particulier, sous les conditions d'exécutabilité et de comparabilité applicables. » | proposition G0.5c § 15.2 ; généralité S1 ; mention des présentations suspendue à C4 ; ni fibration, ni partition, ni identification 𝔛 ↔ \mathcal X |
| E02 table de l'annexe G | C2 | « Ensemble des états complets ou des présentations de systèmes » → « Domaine déclaré de réalisations soumises à comparaison observationnelle (définition, début de l'annexe) » | proposition § 15.2 |
| E03 encadré « Vocabulaire » | D-A4 | « … devient une congruence comportementale. » → « … congruence comportementale, lorsque la lecture est terminale ou de chemin compatible au suffixe (Proposition G.2). » | restitue la condition existante de la proposition G.2, sans la modifier |
| E04 encadré « Vocabulaire » | D-A4 | phrase ajoutée : le volume II emploie le terme pour une équivalence restreinte à une fibre d'opacité, sous la condition explicite d'égalité des domaines d'histoires admissibles ; cette clause n'est pas identifiée ici à l'exécutabilité des histoires de 𝔅 | renvoi N-1b ; H-EXEC non assimilée ; X028, X029 candidates |
| E05 annexe L l. 22 | C2 | « un ensemble de systèmes ou de conditions initiales 𝔛 » → « un domaine déclaré de réalisations 𝔛 (Appendice G), par exemple des systèmes ou des conditions initiales » | proposition § 15.2 ; spécialisation conservée comme illustration |
| E06 annexe L l. 24 | C1 | « une résolution de lecture ρ » → « une résolution d'observation 𝔯 » | désignation de référence (complément C1) |
| E07 table de l'annexe L | C2 | « systèmes ou conditions initiales comparés » → « réalisations comparées (domaine déclaré, Appendice G) » | proposition § 15.2 |
| E08 table de l'annexe L | C1 | « résolution de lecture » → « résolution d'observation » | complément C1 |
| E09 annexe L l. 348 | C6 (complément C4) | « deux présentations P et P′ telles que » → « deux présentations P et P′ d'un système, comparées comme réalisations du domaine 𝔛, telles que » | rédaction indicative validée (G0.5c § 17.2) ; aucune définition constitutive |
| E10 annexe I, « Extinction approchée » | S3, C1 | « Pour une observable pré-binaire, une borne… » → « Pour une observable pré-binaire, si l'espace de lecture \mathcal Y_𝔯 est muni d'une distance déclarée d_𝔯, une borne… » | placement S3 : distance déclarée, locale, non canonique ; borne toujours conditionnelle et soumise à « une régularité locale » |
| E11 livre III l. 300 | C1, C2 | « ρ désignera donc une *lecture*, ou de manière équivalente une résolution d'observation » → « 𝔯 désignera donc une *résolution d'observation* ; on parle aussi de la lecture 𝔯, en la distinguant des applications de lecture, terminales ou de chemin, de l'Annexe G » | harmonisation demandée (§ 15.2) ; les emplois « la lecture 𝔯 » des l. 335, 383 et 1740 restent licites |
| E12 livre III l. 356 | C1 (complément C3) | « et à la lecture ρ » → « et à la résolution 𝔯 » | définition alignée sur E11 |
| E13 livre III l. 1385 | C1 (complément C3) | « une lecture ρ » → « une résolution 𝔯 » | définition alignée sur E11 |
| E14 `main.tex` | C6 (complément) | « profondeur expérimentale » → « profondeur de séparabilité » | hauteur de l'ultramétrique de l'annexe L (§ 21.3) |
| E15 volume II, titre l. 318 | C6 | « Profondeur comportementale… » → « Profondeur événementielle et raffinement des fibres » | seul le nom change |
| E16 volume II l. 320 | C6 | « La profondeur k » → « La profondeur événementielle k » | définition inchangée ; décompte non élargi |
| E17 volume II l. 1150 | D-A4 | « l'équivalence de Nerode impose » → « l'équivalence de Nerode dans une fibre impose » | qualification N-1b |

**Non modifiés, conformément aux décisions :**
- livre III l. 132 (C2) ;
- emplois « la lecture 𝔯 » (l. 335, 383, 1740) ;
- `main.tex` l. 171, « une résolution de lecture (𝔯) » : introduction non formelle, hors périmètre selon le complément C1 ; seul ρ y est remplacé. **Signalé** pour décision éventuelle.

### 10.3 Contrôles [CTRL]

| Contrôle | Résultat |
|---|---|
| Réconciliation | 317 sites appliqués sur 317 ; 306 ρ remplacés ; aucune ligne modifiée hors des sites ; nombre de lignes de chaque fichier inchangé ; aucun autre fichier de `Volume_I/` ou `Volume_II/` modifié |
| Rétro-substitution par site | rétablir chaque site (texte « après » → texte « avant », à sa position) redonne l'état de base octet pour octet, dans les 9 fichiers |
| Contrôle de rendu des substitutions | copie où les sites rédactionnels sont rétablis et où `\IWSRes` est rendu par `{\rho}` : PDF du volume I **identique octet pour octet** à celui de L0. Les 300 substitutions sont donc purement notationnelles, et le groupement de la macro n'a aucun effet de composition |
| Contrôle positif | `\IWSRes` dans la portée de C1 : **309** = 306 remplacements + 3 écritures nouvelles (E10 : \mathcal Y_𝔯 et d_𝔯 ; E11 : « la lecture 𝔯 ») ; chaque texte « après » rédactionnel présent une fois |
| Motifs, résidus | P-C1-RHO : **89**, tous sur des lignes réservées à L2 ; P-C6-PROF : **0** ; les 18 autres motifs gardent exactement leur décompte de référence |
| Inventaire de référence | `check_notations.py --inventaire --ref 6a637c8` : 20 / 20 conformes |
| Étiquettes | ensemble des `\label` de chaque fichier inchangé |

**Compilations** (séquences de référence G0.0, pdflatex, `SOURCE_DATE_EPOCH` fixé, copies hors dépôt) :

| | Volume I L0 → L1 | Volume II L0 → L1 |
|---|---|---|
| Codes de sortie | 0 0 0 0 → 0 0 0 0 | 0 0 0 → 0 0 0 |
| Pages | 306 → 306 | **41 → 42** |
| Erreurs ; références ou citations non définies ; « Rerun » | 0 ; 0 ; 0 → identique | 0 ; 0 ; 0 → identique |
| Overfull / underfull | 2 / 7 → 2 / 7 | 0 / 0 → 0 / 0 |
| Avertissements | 0 → 0 | 8 hyperref (R-G0-07) → 8 |
| Labels | 525 → 525, **identiques avec leurs numéros de page** | 19 → 19 ; 14 changent de page |

**Écarts de composition (documentés, attendus) :**
- **Volume I :** une fois ρ et 𝔯 rendus identiques, le texte de 18 pages diffère (sites rédactionnels et largeurs de glyphe). Le début de page ne change qu'aux pages 281 et 303 (reflux local) ; aucune référence ne change de page.
- **Volume II :**
  - le paragraphe de la l. 320 (E16, « profondeur événementielle ») gagne une ligne en page 6 ;
  - la formule centrée qui terminait la page passe à la page suivante ;
  - le décalage se propage jusqu'à la fin et crée une 42ᵉ page ;
  - 14 des 19 labels changent de page.
  
  Aucun réglage de mise en page n'a été fait pour compenser : il sortirait du périmètre.

**Contrôles de non-régression :**
- `render_registry.py --check`, `consolidate_G05e.py --check`, `build_crosswalk.py`, `check_regression.py` (inventaires figés G0.1 : 0 différence), `check_macros_latex.py` (trois moteurs) : conformes.
- 65 tests passent.
- Lean, figures, preuves compagnons et dépôts connexes ne sont pas modifiés.

**Adaptations des outils au passage à l'état appliqué** (la référence reste l'état figé) :
- `build_collisions.py` compte désormais ses motifs texte sur les sources au tag `g0-baseline`. Lancé sur les manuscrits modifiés, il réécrivait trois fichiers dérivés du catalogue G0.4 : `propagation_cote_a_examiner` passait de 3769 à 3767. Ces fichiers ont été rétablis : le catalogue reste un diagnostic historique.
- `check_notations.py` accepte `--ref COMMIT`.
- Le test d'inventaire compare l'état de référence `6a637c8` aux décomptes « attendu » ; l'état courant est contrôlé par lot (`apply_G07.py --controler` et `tests/test_G07.py`).

### 10.4 Commit envisagé (après validation)

- 9 manuscrits :
  - `Volume_I/main.tex`, `IWS_PART_III.tex` ;
  - `Annexes/IWS_ANNEXE_G.tex` à `IWS_ANNEXE_L.tex` (G, H, I, J, K, L) ;
  - le volume II, V5.17.
- `notations/G07/lot_L1_redactionnel.yaml`, `notations/G07/lot_L1.yaml`.
- Scripts : `notations/scripts/apply_G07.py`, `check_notations.py`, `build_collisions.py`.
- Tests : `tests/test_G07.py`, `tests/test_canonical.py`.
- Audit : `audits/G0/G0_07_application_plan.md`, `audits/G0/STATUS.md`.

Aucune sortie de compilation.

### 10.5 Validation (01/12/2026) et vérifications finales

**Validation de l'auteur.** Résultat et contrôles du § 10 acceptés : les 317 sites réconciliés, les 306 remplacements de ρ, les trois écritures nouvelles de la résolution, les 17 interventions rédactionnelles, la conservation des 89 occurrences réservées à L2, le passage du volume II de 41 à 42 pages et les déplacements de pagination des labels. Aucune compensation de mise en page. `main.tex` l. 171 conserve « résolution de lecture ». Correction du générateur du catalogue G0.4 validée. Périmètre du § 10.4 validé ; commit et push autorisés sur `harmonisation/g0`, sans fusion dans `main`.

**Vérification de E11 à E13 [CTRL]** (résolution d'observation contre applications de lecture ; C1 non rouvert, aucune hypothèse modifiée) :
- annexe G l. 220–247 : une résolution 𝔯 associe à une exécution une observation dans \mathcal Y_𝔯 ; les lectures terminale et de chemin sont réalisées par les **applications** τ_𝔯 : 𝔛 → \mathcal Y_𝔯 et ω_𝔯 : Exec → \mathcal Y_𝔯, indexées par la résolution. La table de l'annexe G (l. 900, 904) donne le modèle : « Résolution d'observation » pour 𝔯, « Lecture d'une exécution à la résolution 𝔯 » pour ω_𝔯 ;
- E11 désigne 𝔯 comme résolution d'observation et la distingue des applications de lecture de l'annexe G, sans nier qu'une résolution soit de type terminal ou de chemin (l. 316–320 du livre III, inchangées ; annexe G l. 353 et 466 « Soit 𝔯 une lecture terminale ou une lecture de chemin compatible… », inchangées) : **conforme** ;
- E12 (l. 356) et E13 (l. 1385) : seule la désignation du paramètre des définitions de \sim_{𝔅,𝔯} et de Acc_{𝔅,𝔯} change, alignée sur E11 ; le contenu des définitions est inchangé : **conformes** ;
- correction documentaire : la source de E12 et E13 est le complément C1 formulé avec la décision C3 (G0.5c § 16.1) ; libellé de la fiche corrigé, sans effet sur les manuscrits.

**Références [CONSTAT]** — trois niveaux distincts, désormais documentés dans `apply_G07.py` :

| Référence | Rôle | Ce qui en dépend |
|---|---|---|
| `g0-baseline` (`c74fa04`) | référence historique **immuable** | inventaires figés G0.1 (`check_regression.py`) ; catalogue G0.4 et ses fichiers dérivés (`build_collisions.py` lit les sources à ce tag) ; diagnostics historiques |
| commit de départ du lot (`base` de `lot_<L>_redactionnel.yaml`) | référence **intermédiaire d'application** | construction de la fiche ; rétro-substitution par site ; état de comparaison des compilations du lot. Les décomptes « attendu » de `forbidden_patterns.yaml` valent pour le départ de G0.7 (`6a637c8`, `check_notations.py --inventaire --ref 6a637c8`) |
| état courant | corpus **en cours d'harmonisation** | contrôles du lot en cours (`apply_G07.py --controler`) |

Un lot clos est contrôlé sur son **état de clôture** : la base du lot suivant dès que la fiche de celui-ci existe (sinon l'arbre de travail). Ainsi le contrôle de L1 reste reproductible après l'application de L2, et les inventaires historiques comme les fichiers dérivés figés ne sont jamais recalculés sur un état modifié.

## 11. Lot L2 — sondes, cartes de réponse, frontières, contenus, appropriation (01/12/2026 ; validé le 01/12/2026)

**Base :** commit de clôture de L1 (`c163919`), référence immédiate du lot ; références figées de G0.0 préservées. Résultat validé par l'auteur (§ 11.5), committé et poussé.

### 11.1 Fiche et application

**Fiche** (`notations/G07/`) : 10 sites rédactionnels rédigés (`lot_L2_redactionnel.yaml`) et 302 sites de substitution générés depuis la base, soit **312 sites** (`lot_L2.yaml`). Chaque site de substitution porte son motif, sa ligne, sa colonne et son contexte.

**Un seul passage.** Toutes les occurrences des onze motifs de L2 sont traitées ensemble ; une occurrence située dans un site rédactionnel est traitée par ce site. Les lignes multi-décisions de G0.5e § 6 (annexe H l. 203, 594 ; annexe J l. 121, 126, 128) sont donc modifiées en une fois.

**Adaptations de `apply_G07.py`** (sans effet sur la fiche de L1, régénérée à l'identique) :
- réconciliation par motif (substitutions + occurrences traitées dans un site rédactionnel) ;
- écriture contextuelle : un D en indice nu (`\operatorname{int}_D`, `\partial_D`) devient `{D_{\mathrm r}}`, pour éviter un double indice ;
- variation du nombre de lignes déclarée par site (`lignes`), contrôlée ; lignes modifiées établies par alignement (difflib) ;
- décomptes de macros bornés au nom (`\IWSRes` n'est pas compté dans `\IWSRespMap`, ni `\IWSProbe` dans `\IWSProbeDom`) ;
- contrôle de portée des macros nouvelles ; copie de rendu générique (`rendu`).

**Réconciliation par motif [CTRL]** (310 occurrences) :

| Motif | Décision | Occurrences | Traitement | Nouvelle écriture |
|---|---|---|---|---|
| P-C1-RHO | C1 | **89** (H 31, I 29, K 12, livre III 10, J 7) | 89 substitutions | `\IWSRes` |
| P-C8-OMEGA-III | C8–C10 | **28** | 28 substitutions (dont \mathcal G_{Ω,ρ} → \mathcal G_{𝔘,𝔯}, ∂_Ω, \mathfrak B_Ω) | `\IWSProbeDom` |
| P-C8-OMEGA-HK | C8–C10 | **72** (H 36, I 20, J 7, K 9) | 71 substitutions + 1 dans E08 | `\IWSRespMap` (décorations `\widehat`, ^{(4)}, ^{(5)} préservées) |
| P-C8-U-III | C8–C10 | **53** | 53 substitutions (dont 8 en indice de \mathcal H_u) | `\IWSProbe` |
| P-C8-U-II | C8-C10-COMPL | **4** (livre II l. 1822–1827) | 4 substitutions | `\IWSProbe` |
| P-C7-SIGMA | C7 | **34** (I 9, J 21, K 4) | 34 substitutions | `\IWSFront` |
| P-C7-SIGMA-EXT | C7, C7-COMPL | **6** | E01–E06 (suppression) | aucun symbole |
| P-DA3-BOLDS | D-A3 | **6** (annexe F) | 6 substitutions | `\IWSMem` |
| P-DA3-CALS | D-A3 | **3** (annexe H l. 203, 293, 594) | 3 substitutions | `\IWSContents` |
| P-DB1-D | D-B1 | **12** (annexe J, 11 lignes) | 11 substitutions + E09 | `D_{\mathrm r}` (LaTeX direct, écriture existante) |
| P-DC-A | D-C (Ap-1) | **3** (livre II l. 644, 648, 651) | 3 substitutions | `\mathcal A_1` (LaTeX direct, écriture existante) |

| Fichier | Sites (substitutions + rédactionnels) | Lignes de la base modifiées | Variation du nombre de lignes |
|---|---|---|---|
| annexe H | 77 (69 + 8) | 49 | −4 (E01, E06) |
| livre III | 91 (91 + 0) | 61 | 0 |
| annexe I | 58 | 29 | 0 |
| annexe J | 47 (46 + 1) | 33 | 0 |
| annexe K | 25 | 13 | 0 |
| livre II | 8 (7 + 1) | 8 | 0 |
| annexe F | 6 | 6 | 0 |

### 11.2 Sites rédactionnels (contrôle différentiel du sens)

| Site | Décisions | Avant → après | Contrôle du sens |
|---|---|---|---|
| E01 annexe H l. 116–119 | C7, C7-COMPL | « On le note \[ Σ_ext = {(y,p,χ,θ,𝐬) \| p = χ = θ = 0}. \] » → « Ce régime d'extinction exacte est l'ensemble des états \[ {(y,p,χ,θ,𝐬) \| p = χ = θ = 0}. \] » | rédaction indicative validée (G0.5c § 22.2) ; type (ensemble d'états) et domaine ambiant préservés ; 2 lignes de moins |
| E02 théorème `thm:H-contenu-survivant` (l. 200) | C7 | « appartient à Σ_ext » → « est dans le régime d'extinction exacte (p = χ = θ = 0) » | hypothèse équivalente par définition ; énoncé inchangé par ailleurs |
| E03 démonstration (l. 222–223) | C7 | « appartienne à Σ_ext » → « soit dans le régime d'extinction exacte » | l'appel à (E2) est conservé tel quel |
| E04 l. 323 | C7 | « rejoint Σ_ext » → « conduit au régime d'extinction exacte » | atteinte du régime ; préservé |
| E05 l. 628 | C7 | « exact sur Σ_ext » → « exact dans le régime d'extinction exacte p = χ = θ = 0 » | portée du théorème préservée ; prépare l'extinction approchée |
| E06 table de l'annexe H | C7-COMPL | entrée « Σ_ext & régime d'extinction exacte p = χ = θ = 0 » retirée | complément C7 ; 2 lignes de moins |
| E07 annexe H l. 214 | D-A3 (Σc-1) | « où 𝐬_r est le contenu survivant à la regraine. » → « … à la regraine et \mathcal C l'espace des contenus survivants. » | désignation en toutes lettres à la première introduction du symbole (théorème de réduction, l. 203) ; ni ambiant, ni structure, ni topologie |
| E08 titre de l'annexe H l. 262 | C8–C10 | `\texorpdfstring{$\Omega$}{Omega}` → `\texorpdfstring{$\IWSRespMap$}{Q}` | le titre suit \mathcal Q (§ 21.2) ; étiquette `annexe-H-nature-Omega` conservée. [CONSTAT] le volume I ne produit pas de signets (`main.out` absent) : la chaîne de signet n'a pas d'effet visible |
| E09 annexe J l. 65 | D-B1 | « D := D_r, » → « D_r, » (« On travaillera désormais sur D_r, muni de sa topologie relative ») | convergence : l'abréviation n'a plus d'objet une fois D écrit D_r ; domaine, topologie relative et partition D_r = K_κ ⊔ ⨆ C inchangés ; non assimilé à l'ensemble de saut ; D de l'annexe K conservé |
| E10 livre II l. 1830 | C8-C10-COMPL | phrase ajoutée : « Ici, 𝔲 est le paramètre d'une famille de sondes, défini au Tome III (section \ref{t3-terrain-frontieres-reponse}). » | renvoi anticipé sans duplication ; aucune identité de rôle entre 𝔲 et une entrée ; COL-RESP-03 non résolue (R-G0-23) |

**Hors du lot, conservés :** u (entrée du noyau, livre I et annexes A–C, K), u_max, u_1, u_⊥ (annexe F ; F-III.3) ; Ω du volume II et des compagnons ; Σ des coupes du volume II ; Z_ext (annexe I) ; \vec s, \vec χ (livre III) ; \mathbf s des annexes H–I ; \mathcal U_4, \mathcal U_5 ; identifiants LaTeX (`eq:annexe-H-definition-omega`, `annexe-H-nature-Omega`, `eq:annexe-I-Sigma`, `eq:annexe-H-extinction`…). Le raccord du livre III l. 333–344 (D-A1, D-A1-COMPL) relève de L5 : seuls ρ et u y sont remplacés. Aucune figure modifiée (L6).

**Contrôle de l'hypothèse topologique de l'annexe H l. 594 (D-A3) [CTRL / CONSTAT]** :
- le corollaire `cor:H-localisation-bascules` et sa démonstration mobilisent une topologie sur \mathcal C (frontière ∂A_{𝒫,𝔯}, composantes de \mathcal C ∖ ∂A, intérieur, voisinage) ; l'annexe H ne déclare ni espace ambiant ni topologie pour \mathcal C ;
- la carte d'écriture est scalaire, S_𝒜 : I → ℝ, et le contenu s'écrit S_𝒜(s_0)𝐮_1 (famille alignée, l. 66–70, 322–327) : dans ce cadre, où le corollaire est appliqué, la topologie de ℝ transportée sur la droite s𝐮_1 est disponible, et la frontière relative de A ∩ {s𝐮_1} est contenue dans ∂A pour toute topologie de \mathcal C induisant celle de la droite ;
- pour une famille non alignée, la structure topologique de \mathcal C reste à déclarer (par exemple une partie de ℝ², comme \mathbf s ∈ ℝ² à l'annexe F, ou une partie de ℝⁿ munie de sa topologie relative, convention des annexes I et J) ;
- bilan : hypothèse **implicite, disponible dans le cadre aligné**, non déclarée en général. C'est une lacune de déclaration, non une difficulté scientifique établie. Elle ne relève pas du raccord R2 ↔ H–K et n'est donc pas rapprochée de R-G0-19. Aucune réserve nouvelle, aucune modification ; soumise à l'auteur (une déclaration éventuelle serait un complément définitionnel de type L5).

### 11.3 Contrôles [CTRL]

| Contrôle | Résultat |
|---|---|
| Réconciliation | 312 sites appliqués sur 312 ; 310 occurrences des onze motifs ; aucune ligne modifiée hors des sites ; variation du nombre de lignes égale à la déclaration (annexe H −4, autres 0) ; aucun autre fichier de `Volume_I/` ou `Volume_II/` modifié (volume II inchangé) |
| Rétro-substitution par site | rétablir chaque site à sa position redonne l'état de base octet pour octet, dans les 7 fichiers ; retouche d'un site détectée (test) |
| Contrôle de rendu | copie où les sites rédactionnels, les ρ et les écritures en LaTeX direct (D_r, \mathcal A_1) sont rétablis, et où `\IWSProbeDom`, `\IWSRespMap`, `\IWSProbe`, `\IWSFront`, `\IWSMem`, `\IWSContents` sont rendus par leur ancien jeton (Ω, Ω, u, Σ, \boldsymbol s, \mathcal S) : PDF du volume I **identique octet pour octet** à celui de L1. Les substitutions par macro sont donc purement notationnelles ; celles de ρ l'étaient déjà (§ 10.3) ; celles de D et \mathcal A sont contrôlées par rétro-substitution textuelle |
| Contrôle positif | `\IWSRes` **398** = 309 + 89 ; `\IWSProbeDom` **28** ; `\IWSRespMap` **72** ; `\IWSProbe` **58** = 57 + 1 (E10) ; `\IWSFront` **34** ; `\IWSMem` **6** ; `\IWSContents` **4** = 3 + 1 (E07) ; `D_{\mathrm r}` (annexe J) **15** = 4 + 11 ; `\mathcal A_1` (livre II) **4** = 1 + 3 ; macros nouvelles absentes hors de leur portée ; chaque texte « après » rédactionnel présent une fois |
| Motifs résiduels | **nuls** : les onze motifs de L2 et P-C6-PROF (L1) ; **inchangés** (lots ultérieurs) : P-C9-VTH 40, P-DB2-C-I 4, P-DB2-C-B 5, P-DB4-A12-D 8, P-DB4-A12-II 5, P-DC-RB 14, P-DC-GN 1, P-B9-K7 3 |
| Lot L1 | contrôlé sur son état de clôture (`c163919`) : conforme |
| Étiquettes | ensemble des `\label` de chaque fichier inchangé |

**Compilation du volume I** (séquence de référence G0.0, pdflatex, `SOURCE_DATE_EPOCH` fixé, copies hors dépôt) ; le volume II n'est pas modifié par L2 :

| | L1 → L2 |
|---|---|
| Codes de sortie | 0 0 0 0 → 0 0 0 0 |
| Pages | 306 → 306 |
| Erreurs ; références ou citations non définies | 0 ; 0 → identique |
| Overfull / underfull | 2 / 7 → 2 / 7 |
| Avertissements | 0 → 0 |
| Labels | 525 → 525 ; **un seul change de page** : `eq:annexe-H-etat-reduit` (H.3), 254 → 255 |

**Écarts de composition (documentés, attendus) :** le texte de 41 pages diffère (glyphes 𝔘, \mathcal Q, 𝔲, \mathcal F, \mathcal C, 𝔯, D_r, \mathcal A_1 et sites rédactionnels). Le découpage ne change qu'en page 254–255 : après E01, la phrase « Après application de la regraine… » et l'équation (H.3) passent en page 255 ; la page 255 absorbe ce report, et les pages suivantes commencent comme en L1. Aucun réglage de mise en page.

**Non-régression :** `render_registry.py --check`, `consolidate_G05e.py --check`, `build_crosswalk.py`, `build_collisions.py` (fichiers dérivés G0.4 non réécrits), `check_regression.py` (0 différence), `check_notations.py --inventaire --ref 6a637c8` (20 / 20), `check_macros_latex.py` (trois moteurs) : conformes. 72 tests passent. Lean, figures, preuves compagnons et dépôts connexes non modifiés. Réserves R-G0-04, R-G0-19, R-G0-20, R-G0-23 et R-G0-24 inchangées.

### 11.4 Commit envisagé (après validation)

- 7 manuscrits : `Volume_I/IWS_PART_II.tex`, `IWS_PART_III.tex`, `Annexes/IWS_ANNEXE_F.tex`, `H`, `I`, `J`, `K`.
- `notations/G07/lot_L2_redactionnel.yaml`, `notations/G07/lot_L2.yaml`.
- `notations/scripts/apply_G07.py`, `notations/scripts/tests/test_G07.py`.
- `audits/G0/G0_07_application_plan.md`, `audits/G0/STATUS.md`.

Aucune sortie de compilation.

### 11.5 Validation (01/12/2026)

Transformations et contrôles du § 11 validés intégralement : 312 sites réconciliés, décomptes positifs, annulation des motifs ciblés par L1 et L2, interventions rédactionnelles, suppression des quatre lignes de l'annexe H, déplacement de l'équation H.3. Aucune compensation de mise en page. Dispositif de contrôle des lots clos sur leur état de clôture validé ; trois niveaux de référence préservés. Périmètre du § 11.4 validé ; commit et push autorisés sur `harmonisation/g0`, sans fusion dans `main`.

**Hypothèse topologique de l'annexe H** : difficulté de déclaration **consignée pour L5**, sans modification à ce stade, sans réserve nouvelle et sans rattachement à R-G0-19 ; ne bloque pas L2. Un contrôle conjoint (topologie requise, portée du corollaire, hypothèses mobilisées, cas aligné et cadre général) est présenté avant toute intervention en L5 (§ 12).

## 12. Contrôle de l'hypothèse topologique de l'annexe H (01/12/2026, lecture seule, consigné pour L5)

Objet : `cor:H-localisation-bascules` (annexe H, état `ee610fc`, l. 581–607) et sa démonstration. Aucune modification ; aucune réserve nouvelle ; pas de rattachement à R-G0-19 ; ni topologie ni structure vectorielle attribuées à l'espace général des contenus \mathcal C.

### 12.1 Texte examiné

- **Première phrase** : « Sous les hypothèses du Théorème [de réduction], l'ensemble des points de bascule de la famille préfixée est contenu dans S_𝒜^{-1}(∂A_{𝒫,𝔯}). »
- **Seconde phrase** : « Si \mathcal Q_{𝒫,𝔯} est localement constante sur chaque composante de \mathcal C ∖ ∂A_{𝒫,𝔯} et si S_𝒜 est continue, les changements effectifs de réponse ne peuvent se produire qu'en ces antécédents. »
- **Démonstration** : si S_𝒜(s_0) est intérieur à une composante où \mathcal Q est constante, la continuité de S_𝒜 maintient l'image dans cette composante au voisinage de s_0 ; toute bascule correspond donc à un point dont l'image rencontre la frontière.

### 12.2 Constats [CTRL]

1. **Cadre effectif : la famille alignée.** La famille préfixée est une famille d'états initiaux alignés X_0(s_0), s_0 ∈ I (l. 316–320) ; la carte totale d'écriture est scalaire, S_𝒜 : I → ℝ, et le contenu survivant s'écrit S_𝒜(s_0)𝐮_1 (eq. `annexe-H-carte-ecriture`). La réponse préfixée est f(s_0) = \mathcal Q_{𝒫,𝔯}(S_𝒜(s_0)𝐮_1) (`cor:H-prediction-prefixe`) ; l'annexe écrit d'ailleurs \mathcal Q_{𝒫,𝔯}(s) pour un scalaire s (eq. `annexe-H-omega-seuil`, l. 549–552). **L'annexe H ne traite aucune famille préfixée non alignée** : le corollaire n'a pas d'objet hors du cas aligné.
2. **« Point de bascule » n'est pas défini dans l'annexe H** (employé l. 422, 448, 583). Le sens mobilisé par la démonstration est : s_0 ∈ I tel que f n'est constante sur aucun voisinage de s_0 dans I. Cela suppose la topologie de I ⊆ ℝ, disponible.
3. **Topologie requise.** ∂A_{𝒫,𝔯}, « composante », « intérieur » et « voisinage » supposent une topologie sur l'espace où vit A_{𝒫,𝔯} ; \mathcal C n'en reçoit aucune (ni ambiant, ni structure ; G0.5d § 11.4). La continuité de S_𝒜 est celle d'une application I → ℝ, disponible ; ce qui est requis en plus, c'est la continuité de s_0 ↦ S_𝒜(s_0)𝐮_1 dans \mathcal C, qui n'a de sens qu'avec une topologie sur \mathcal C.
4. **La première phrase requiert les conditions de la seconde.** Les deux phrases ont la même conclusion (bascules ⊆ S_𝒜^{-1}(∂A)). La démonstration n'établit que la version conditionnelle : elle invoque la continuité de S_𝒜 et la constance de \mathcal Q sur les composantes. Sans continuité, l'inclusion peut tomber : si S_𝒜 saute de l'intérieur de A à l'intérieur de son complémentaire, f change de valeur en un point dont l'image n'est pas sur ∂A. La première phrase est donc **énoncée sans les conditions dont sa preuve dépend**.
5. **Rôle de la condition de constance locale.** Pour une lecture binaire (\mathcal Q à valeurs dans {0, 1}, A = {\mathcal Q = 1}), \mathcal Q = 𝟏_A est automatiquement localement constante sur \mathcal C ∖ ∂A = int A ∪ int(\mathcal C ∖ A) : la condition est alors redondante, et seule la continuité est requise. Pour une lecture non binaire, A ne capte que la valeur 1 ; \mathcal Q peut varier hors de A, et la condition est nécessaire. Le paragraphe qui précède le corollaire (l. 554) se place dans le cas binaire, mais l'énoncé ne le dit pas.
6. **« Composante » n'est pas nécessaire.** \mathcal C ∖ ∂A est ouvert ; la constance locale de \mathcal Q sur cet ouvert suffit à la démonstration. Le passage par « l'intérieur d'une composante » requerrait en outre que les composantes d'un ouvert soient ouvertes (locale connexité), propriété qui n'est pas disponible sans structure déclarée.
7. **Cas aligné : formulation intrinsèque disponible.** Avec A_ℓ = {s ∈ ℝ : s𝐮_1 ∈ \mathcal C, \mathcal Q_{𝒫,𝔯}(s𝐮_1) = 1} et sa frontière dans ℝ, l'argument de la démonstration vaut sans aucune topologie sur \mathcal C : si S_𝒜 est continue et si s ↦ \mathcal Q_{𝒫,𝔯}(s𝐮_1) est localement constante hors de ∂_ℝ A_ℓ (automatique pour une lecture binaire), les points de bascule sont contenus dans S_𝒜^{-1}(∂_ℝ A_ℓ). Pour toute topologie de \mathcal C qui induirait sur la droite s𝐮_1 la topologie de ℝ, on aurait ∂_ℝ A_ℓ ⊆ {s : s𝐮_1 ∈ ∂A} : la version intrinsèque est au moins aussi précise. Les îles (l. 612–615) sont d'ailleurs définies « sur l'axe ou la section étudiée ».
8. **Cadre général.** Pour une famille non alignée, l'énoncé exigerait une topologie déclarée sur \mathcal C et une carte d'écriture continue à valeurs dans \mathcal C. Rien de cela n'est posé ; on ne l'attribue pas.
9. **Non concernés.** `cor:H-equation-seuil` (commutation unique sur un intervalle J ⊆ ℝ, raisonnement scalaire) et la remarque d'inclusion stricte (l. 605–607) restent exacts tels qu'énoncés. Le résultat principal (`thm:H-contenu-survivant`) n'est pas touché.

### 12.3 Bilan

- **Difficulté de déclaration et de formulation**, non scientifique au sens d'un résultat faux dans son cadre : dans le cas aligné, l'inclusion est démontrée sous continuité de S_𝒜, et sous constance locale de \mathcal Q hors de la frontière, cette dernière étant automatique pour une lecture binaire.
- **Défaut de l'énoncé** : la première phrase ne porte pas ces conditions ; la frontière et les composantes sont prises dans \mathcal C, non topologisé ; « point de bascule » n'est pas défini.

### 12.4 Options pour L5 (non appliquées, à arbitrer)

| Option | Contenu | Nature |
|---|---|---|
| T-1 | Énoncé conditionnel unique : « Sous les hypothèses du Théorème, si S_𝒜 est continue et si \mathcal Q_{𝒫,𝔯}(·𝐮_1) est localement constante hors de la frontière de A_ℓ (ce qui est le cas pour une lecture binaire), l'ensemble des points de bascule est contenu dans S_𝒜^{-1}(∂A_ℓ) », frontière prise dans ℝ sur la droite de la famille alignée ; définition du point de bascule ajoutée | correction d'énoncé : les conditions déjà présentes sont déplacées en hypothèse ; aucune hypothèse nouvelle ; aucune topologie sur \mathcal C |
| T-2 | T-1, en conservant ∂A_{𝒫,𝔯} dans \mathcal C et en déclarant l'hypothèse « \mathcal C est muni d'une topologie induisant celle de ℝ sur la droite s𝐮_1 » | ajoute une hypothèse de structure : à éviter selon la consigne, sauf décision expresse |
| T-3 | Énoncé conservé ; remarque signalant que l'inclusion requiert les conditions de la seconde phrase et se lit sur la droite de la famille alignée | documentaire ; laisse l'énoncé inexact |

Recommandation indicative : **T-1**, classée en L5 parmi les corrections d'énoncé (pas un complément définitionnel), car elle conditionne la conclusion d'un corollaire.

## 13. Lot L3 — noyau dynamique et réductions (01/12/2026 ; validé le 01/12/2026)

**Base :** commit de clôture de L2 (`ee610fc`), référence immédiate du lot ; références figées de G0.0 préservées. Résultat validé par l'auteur (§ 13.5), committé et poussé.

### 13.1 Fiche et application

**Fiche** : 4 sites rédactionnels (`lot_L3_redactionnel.yaml`) et 76 sites de substitution générés, soit **80 sites** (`lot_L3.yaml`) pour **77 occurrences**. Les expressions conjointes du livre I (l. 1063, 1133 : R_b et C) et de l'annexe D (l. 721 : a_1 et a_2) sont traitées en un seul passage.

**Adaptations de `apply_G07.py`** (fiches de L1 et L2 régénérées à l'identique) :
- `groupes` : écriture choisie selon la plage de lignes de l'état de base (groupes A, B, C de ϑ, G0.5c § 23.2), avec décompte par groupe contrôlé ;
- `table` : écriture choisie selon le texte apparié (a_1 → a_{g}, a_2 → a_{x}) ;
- contrôle « texte hors sites » remplacé par une comparaison exacte, segment par segment, entre sites : l'alignement par difflib signalait à tort une ligne vide voisine d'un site qui supprime une ligne. Le nombre de « lignes modifiées » rapporté est désormais celui des lignes de la base couvertes par un site. Pour L2, l'annexe H compte ainsi **52** lignes (49 au § 11.1 par alignement) ; les contrôles de L2 restent conformes sur son état de clôture.

**Réconciliation [CTRL]** :

| Motif | Décisions | Occurrences | Traitement | Écriture |
|---|---|---|---|---|
| P-C9-VTH, groupe A (réduction diagonale : l. 71, 836–839, 1343–1376, 1736–1806) | C9 | **18** | 18 substitutions | `\IWSDiag` (θ_D ; θ_D^* écrit `\IWSDiag^\ast`) |
| P-C9-VTH, groupe B (dimension un : l. 976–1142, 1398) | C9, C9-COMPL | **17** | 16 substitutions + E01 | θ |
| P-C9-VTH, groupe C (points d'axe : l. 1241–1273) | C9, C9-COMPL | **5** | 5 substitutions | θ_1 (θ^* = (θ_1^*, 0), θ_1^* = k tanh x^*) |
| P-DB2-C-I (livre I) | D-B2 | **4** | 4 substitutions | R_\infty |
| P-DB2-C-B (annexe B) | D-B2 | **5** | 5 substitutions | R_\infty |
| P-DC-RB (livre I) | D-C (Rb-1) | **14** | 14 substitutions | \widehat R |
| P-DC-GN (livre I l. 764) | D-C | **1** | 1 substitution | \mathfrak G_N |
| P-DB4-A12-D (annexe D, 7 lignes) | D-B4 | **8** | 8 substitutions | a_{g} (3), a_{x} (5) |
| P-DB4-A12-II (livre II l. 434–452) | D-B4-COMPL | **5** | 5 substitutions | a_{g} (2), a_{x} (3) |

S'y ajoutent les trois qualifications D-A2 du plan (E02–E04), sans motif lexical.

| Fichier | Sites | Lignes de la base modifiées | Variation du nombre de lignes |
|---|---|---|---|
| annexe C | 40 (39 + E01) | 40 | −1 (E01) |
| livre I | 19 | 17 | 0 |
| annexe D | 8 | 7 | 0 |
| annexe B | 5 | 5 | 0 |
| livre II | 5 | 5 | 0 |
| annexe F | 2 (E02, E03) | 2 | 0 |
| annexe H | 1 (E04) | 1 | 0 |

**Groupement LaTeX des coefficients [CTRL]** : toutes les écritures nouvelles sont a_{g} et a_{x}, avec accolades. On obtient a_{x}x (annexe D l. 663, livre II l. 436), a_{x}c_1, a_{x}c_2, jamais a_xx, qui se confondrait avec a_{xx}. Les coefficients a_{xx}, a_{xg}, a_{gg}, a_3 (livre II) et le jeu de Routh–Hurwitz (a_0, a_1, a_2 du polynôme caractéristique, annexe D l. 948 et suivantes, raccordé à Lean) sont hors de la portée du motif (bornée à la section du développement) et inchangés. Contrôle : dans l'annexe D, a_1 et a_2 ne figurent plus que sur 18 lignes, toutes postérieures à la section du développement (Routh–Hurwitz).

### 13.2 Sites rédactionnels et reformulations non bijectives (contrôle du sens)

| Site | Décisions | Avant → après | Contrôle du sens |
|---|---|---|---|
| E01 annexe C l. 972–976 | C9, C9-COMPL | « écrivons \[ x = h, \qquad ϑ = θ. \] » → « écrivons \[ x = h ; \] la trace θ est alors scalaire. » | rédaction indicative validée (§ 24.1) ; une ligne de moins |
| E02 annexe F l. 743 | D-A2 (Θh-1) | « les variables p, χ et θ restent fortement chargées » → « … et θ (composante de trace) restent… » | qualification seule ; aucune correspondance avec l'horloge des annexes H–K |
| E03 annexe F l. 857 | D-A2 | « Après ce délai : » → « Après ce délai, θ désignant la composante de trace : » | idem |
| E04 annexe H l. 63 | D-A2 | « les trois variables (p, χ, θ) doivent être éteintes » → « …(p, χ, θ), θ désignant ici l'horloge intermédiaire, doivent être éteintes » | cohérent avec la l. 57 (« θ désigne l'horloge ou la phase lente intermédiaire ») ; le parallélisme des triplets ne vaut pas correspondance terme à terme (S2) |

**Suppression du renommage de la trace scalaire en dimension un (contrôle explicite) :**
- avant L3, la section « Stabilité d'un équilibre en dimension un » (l. 968–1171) posait ϑ = θ, puis n'employait que ϑ ; [CTRL] θ n'y apparaissait nulle part ailleurs que dans ce renommage ;
- après L3, ses 16 occurrences de ϑ s'écrivent θ et l'égalité ϑ = θ disparaît. Le système (ẋ = v ; v̇ = −Γ(θ)v − m(θ)x + ζ tanh x ; θ̇ = α tanh x − βθ), m(θ) = (1 + θ²)/(1 + (1 + λ)θ²), l'équilibre θ^* = k tanh x^*, les coefficients et la démonstration sont donc les mêmes au nom de variable près. Aucune hypothèse, dimension ni équation n'est modifiée ;
- la reformulation n'est pas inversible site par site (l'égalité supprimée n'est pas reconstructible à partir des substitutions), mais la rétro-substitution par site (E01 compris) redonne exactement la base.

**Points d'axe (groupe C) :** θ^* reste le vecteur, θ^* = (θ_1^*, 0), et θ_1^* sa première composante. [CTRL] Dans cette section, θ n'est employé qu'à ce titre (θ^* l. 1241, M(θ^*) l. 1256) ; θ_1 n'avait aucun emploi dans l'annexe C. m(θ_1^*) (l. 1259) est la fonction scalaire de la dimension un évaluée en θ_1^*, comme avant (m(ϑ^*)). La décision n'impose pas de mention « l'indice 1 désignant la première composante » : le texte dit déjà « dans la première composante » (l. 1250), et aucun ajout n'a été fait.

**Renvoi de la l. 1398 (groupe B) :** « … non en |θ^*| comme dans la section en dimension un » (rédaction indicative). [CONSTAT] Dans la section où il figure, θ^* désigne le vecteur (θ_D^*, θ_D^*) (l. 1343) ; le renvoi explicite à la dimension un lève l'ambiguïté. Signalé, non modifié.

**Typographie de θ_D [CONSTAT] :** `\IWSDiag` est groupée ({{θ_D}}). θ_D^* se compose donc comme θ_D suivi d'un exposant, et non avec l'exposant superposé à l'indice ; le point de \dot\IWSDiag porte sur θ_D. Ce rendu est conforme à `canonical.yaml` (\dot{\theta_D}) ; il est sans ambiguïté.

**Hors du lot, conservés :** θ des annexes D–F et du livre II (D-A2, Θ-2 : pas d'extension de θ_D) ; (x_d, v_d, θ_d) (Θd-2) ; θ_∞, θ_0(g) (Θ0-1) ; épisode C, cellules C_k et constante C > 0 de l'annexe C ; \widehat R de l'annexe B ; \mathcal G pour la regraine et les graphes de voisinage. Aucune correction de L5 n'est anticipée.

### 13.3 Contrôles [CTRL]

| Contrôle | Résultat |
|---|---|
| Réconciliation | 80 sites sur 80 ; 77 occurrences ; décompte par groupe de ϑ : A 18, B 16 + 1 (E01), C 5 ; texte hors sites identique à la base ; variation du nombre de lignes conforme à la déclaration (annexe C −1) ; aucun autre fichier de `Volume_I/` ou `Volume_II/` modifié |
| Rétro-substitution par site | état de base redonné octet pour octet dans les 7 fichiers |
| Contrôle de rendu | sites rédactionnels et écritures en LaTeX direct rétablis, `\IWSDiag` rendu par ϑ : PDF du volume I **identique octet pour octet** à celui de L2. Les 18 substitutions θ_D sont purement notationnelles ; les autres sont contrôlées par rétro-substitution textuelle et relecture du différentiel |
| Contrôle positif | `\IWSDiag` **18** (annexe C seulement) ; θ dans l'annexe C **81** = 60 + 16 + 5 ; θ_1 **5** ; R_\infty **9** (livre I 4, annexe B 5) ; \widehat R **30** (livre I 14, annexe B 16) ; \mathfrak G_N **3** (livre I) ; a_{g} **5**, a_{x} **8** |
| Motifs | **19 motifs nuls** (L1, L2, L3) ; P-B9-K7 **3**, réservé à L4 |
| Lots clos | L1 (`c163919`) et L2 (`ee610fc`) conformes sur leur état de clôture |
| Étiquettes | inchangées dans chaque fichier |

**Compilation du volume I** (séquence de référence, pdflatex, `SOURCE_DATE_EPOCH` fixé) ; le volume II n'est pas modifié par L3 :

| | L2 → L3 |
|---|---|
| Codes de sortie | 0 0 0 0 → 0 0 0 0 |
| Pages | 306 → 306 |
| Erreurs ; références non définies ; avertissements | 0 ; 0 ; 0 → identique |
| Overfull / underfull | 2 / 7 → 2 / 7 |
| Labels | 525 → 525, **identiques avec leurs numéros de page** |

**Écarts de composition :** le texte de 25 pages diffère (glyphes). Le découpage change sur les pages 170 à 179 (annexe C), à partir de E01 : le contenu se décale d'une portion de page puis se recale, la page 180 finissant comme en L2. Aucun label ne change de page ; aucun réglage.

**Non-régression :** `render_registry.py --check`, `consolidate_G05e.py --check`, `build_crosswalk.py`, `build_collisions.py` (fichiers dérivés G0.4 non réécrits), `check_regression.py` (0 différence), `check_notations.py --inventaire --ref 6a637c8` (20 / 20), `check_macros_latex.py` : conformes. 79 tests passent. Lean, figures, preuves compagnons et dépôts connexes non modifiés ; réserves inchangées.

### 13.4 Commit envisagé (après validation)

- 7 manuscrits : `Volume_I/IWS_PART_I.tex`, `IWS_PART_II.tex`, `Annexes/IWS_ANNEXE_B.tex`, `C`, `D`, `F`, `H`.
- `notations/G07/lot_L3_redactionnel.yaml`, `notations/G07/lot_L3.yaml`.
- `notations/scripts/apply_G07.py`, `notations/scripts/tests/test_G07.py`.
- `audits/G0/G0_07_application_plan.md` (§§ 11.5, 12, 13), `audits/G0/STATUS.md`.

Aucune sortie de compilation.

### 13.5 Validation (01/12/2026) et confirmations

**Validation de l'auteur.** Transformations et contrôles du § 13 validés : transformations conjointes R_∞ / \widehat R, renommage des douze coefficients du développement, trois qualifications D-A2, correction du contrôle hors sites de L2 et du décompte des lignes de l'annexe H (52). Variations de composition des pages 170 à 179 acceptées, sans compensation. Périmètre du § 13.4 validé ; commit et push autorisés après confirmation du groupe C, sans fusion dans `main`.

**Groupe C : étoiles préservées [CTRL].** Les cinq expressions historiques portaient toutes `\vartheta^\ast` ; seul le jeton `\vartheta` a été remplacé :

| Ligne (base) | Historique | Après L3 |
|---|---|---|
| 1241 | `\theta^\ast=(\vartheta^\ast,0)` | `\theta^\ast=(\theta_1^\ast,0)` |
| 1247 | `\vartheta^\ast=k\tanh x^\ast` | `\theta_1^\ast=k\tanh x^\ast` |
| 1259 | `m(\vartheta^\ast)&0\\` | `m(\theta_1^\ast)&0\\` |
| 1271 | `\lambda\vartheta^\ast x^\ast` | `\lambda\theta_1^\ast x^\ast` |
| 1273 | `1+(1+\lambda)(\vartheta^\ast)^2` | `1+(1+\lambda)(\theta_1^\ast)^2` |

Conforme à C9 (θ^* = (θ_1^*, 0), θ_1^* = k tanh x^*).

**Renvoi de la l. 1398 : conservé.** Le contexte scalaire est explicitement identifiable : la phrase oppose la norme ‖θ^*‖ = r_* du vecteur à la valeur absolue |θ^*|, et renvoie expressément à « la section en dimension un », où θ est scalaire.

## 14. Annexe H — préparation de T-1 pour L5 (01/12/2026, rédaction proposée, non appliquée)

**Décision de l'auteur.** Résultat du § 12 validé ; **T-1 retenue** pour préparation en L5 : un énoncé conditionnel unique, dans le cadre des familles alignées, avec une frontière relative au domaine scalaire de la famille. Les conditions de continuité et de constance locale mobilisées par la démonstration sont explicitées. Aucune condition sur les composantes, aucune topologie ni structure attribuée à l'espace général \mathcal C. Aucune modification de ce passage en L3 ou en L4 ; aucune réserve nouvelle.

### 14.1 Notations du cadre aligné (toutes déjà présentes dans l'annexe H)

- famille préfixée alignée X_0(s_0), s_0 ∈ I (l. 316–320) ; carte totale d'écriture S_𝒜 : I → ℝ, contenu survivant S_𝒜(s_0)𝐮_1 (eq. `annexe-H-carte-ecriture`) ;
- réponse préfixée f(s_0) = \mathcal Q_{𝒫,𝔯}(S_𝒜(s_0)𝐮_1) (`cor:H-prediction-prefixe`) ; l'annexe note déjà \mathcal Q_{𝒫,𝔯}(s) pour un argument scalaire (eq. `annexe-H-omega-seuil`).

**Introduit pour la rédaction, sans structure nouvelle :**
- **domaine scalaire de la famille** Λ = {s ∈ ℝ : s𝐮_1 ∈ \mathcal C}, partie de ℝ munie de la topologie induite. [CTRL] Λ contient S_𝒜(I), puisque S_𝒜(s_0)𝐮_1 est un contenu survivant ;
- **carte scalaire** q(s) = \mathcal Q_{𝒫,𝔯}(s𝐮_1), s ∈ Λ ;
- **ensemble scalaire d'appropriation** A_ℓ = {s ∈ Λ : q(s) = 1}, et sa frontière ∂_Λ A_ℓ, relative à Λ.

Ces objets ne demandent que la topologie de ℝ ; \mathcal C n'est muni de rien.

### 14.2 « Point de bascule » : sens exact

[CONSTAT] Le terme n'est pas défini dans l'annexe H (l. 422, 448, 583). Les emplois portent sur le **paramètre** s_0 de la famille préfixée, non sur le temps. La réponse est en effet une lecture unique par histoire (\mathcal R_X^𝔯(𝒜·𝒫)), sans instant variable. Définition proposée :

> Un point s_0 ∈ I est un **point de bascule** de la famille préfixée si f n'est constante sur aucun voisinage de s_0 dans I.

**Distinguer :**
- **bascule locale** (définition ci-dessus) : propriété ponctuelle de f en s_0 ;
- **changement de réponse entre deux valeurs séparées** du paramètre, s_a < s_b avec f(s_a) ≠ f(s_b) : ce n'est pas une bascule. Si [s_a, s_b] ⊆ I, il en implique au moins une dans [s_a, s_b], car une fonction localement constante sur un intervalle y est constante. Si I n'est pas un intervalle (l'annexe écrit seulement I ⊆ ℝ, l. 69), un changement entre deux valeurs séparées peut ne s'accompagner d'aucune bascule (lacune de I) ;
- **changement de réponse entre deux instants séparés** : hors du champ du corollaire. Celui-ci ne compare que des réponses de systèmes différents de la famille, chacune lue en fin de sonde. Les comparaisons temporelles relèvent des lectures de chemin (annexe G) et ne sont pas visées.

Les corollaires `cor:H-equation-seuil` (« les points de bascule b … sont les solutions de S_𝒜(b) = s^⋆ ») et la section « Nombre de seuils » emploient le terme dans le même sens ; la définition les couvre sans les modifier.

### 14.3 Constance locale : vérification pour la réponse binaire [CTRL]

Pour une lecture binaire (\mathcal Y_𝔯 = {0, 1}), q = 𝟏_{A_ℓ} sur Λ. Or Λ ∖ ∂_Λ A_ℓ = int_Λ A_ℓ ⊔ int_Λ(Λ ∖ A_ℓ), réunion de deux ouverts de Λ sur lesquels q vaut respectivement 1 et 0. q est donc localement constante hors de la frontière : la condition est **automatique** dans le cas binaire. Elle n'est **pas** automatique pour une lecture à plus de deux valeurs, où A_ℓ ne capte que la valeur 1. Le corollaire suit la discussion binaire (l. 554) sans la restreindre ; la rédaction garde donc la condition et signale son caractère automatique.

### 14.4 Rédaction proposée du corollaire (T-1)

> **Corollaire — Localisation exhaustive des bascules.** Sous les hypothèses du Théorème~\ref{thm:H-contenu-survivant}, considérons la famille préfixée alignée (X_0(s_0))_{s_0∈I} et sa réponse f(s_0) = q(S_𝒜(s_0)). Supposons S_𝒜 continue et q localement constante sur Λ ∖ ∂_Λ A_ℓ ; pour une lecture binaire, cette seconde condition est automatiquement satisfaite. Alors tout point de bascule de la famille préfixée appartient à
> \[ S_𝒜^{-1}\bigl(\partial_Λ A_ℓ\bigr). \]

**Démonstration proposée.**

> Soit s_0 ∈ I tel que S_𝒜(s_0) ∉ ∂_Λ A_ℓ. L'ensemble Λ ∖ ∂_Λ A_ℓ est ouvert dans Λ et q y est localement constante : il existe un ouvert V de Λ, contenu dans Λ ∖ ∂_Λ A_ℓ, contenant S_𝒜(s_0), sur lequel q est constante. Par continuité de S_𝒜, il existe un voisinage U de s_0 dans I tel que S_𝒜(U) ⊆ V. Alors f = q ∘ S_𝒜 est constante sur U, et s_0 n'est pas un point de bascule. Par contraposée, tout point de bascule appartient à S_𝒜^{-1}(∂_Λ A_ℓ). □

**Remarque conservée** (l. 605–607, inchangée sur le fond) : l'inclusion peut être stricte. Une tangence à la frontière peut ne pas changer la valeur, et certaines parties de la frontière peuvent être inaccessibles à la carte d'écriture.

### 14.5 Contrôle du sens

| Point | Avant | Après (T-1) | Bilan |
|---|---|---|---|
| Hypothèses | énoncé inconditionnel, puis conditions dans une seconde phrase de même conclusion | une seule implication portant les deux conditions déjà présentes | aucune hypothèse ajoutée ; les conditions dont dépend la preuve passent en hypothèse |
| Frontière | ∂A_{𝒫,𝔯} dans \mathcal C, non topologisé | ∂_Λ A_ℓ, relative au domaine scalaire Λ ⊆ ℝ | aucune structure sur \mathcal C. [CONSTAT] Pour toute topologie de \mathcal C qui induirait celle de ℝ sur la droite, ∂_Λ A_ℓ ⊆ {s : s𝐮_1 ∈ ∂A} : l'énoncé est au moins aussi précis |
| Composantes | « localement constante sur chaque composante » | « localement constante sur Λ ∖ ∂_Λ A_ℓ » | condition plus faible, suffisante pour la preuve |
| Point de bascule | non défini | défini (§ 14.2) | complément définitionnel, conforme aux emplois existants |
| Résultats voisins | `cor:H-equation-seuil`, îles, nombre de seuils | inchangés | — |

**Classement pour L5 :**
- **correction d'énoncé** : reformulation du corollaire et de sa démonstration ;
- **complément définitionnel** : définition du point de bascule ; notations Λ, q, A_ℓ.

L'étiquette `cor:H-localisation-bascules` et l'équation `eq:annexe-H-preimage-frontiere` seraient conservées ; la table de notation de l'annexe H recevrait Λ, q et A_ℓ. Ces deux points sont soumis à validation avec la rédaction.

## 15. Lot L4 — corrections locales et terminologiques (01/12/2026 ; validé le 01/12/2026)

**Base :** commit de clôture de L3 (`86589f0`), référence immédiate du lot ; références figées de G0.0 préservées. Résultat validé par l'auteur (§ 15.5), committé et poussé ; le passage de l'annexe H visé par T-1 n'est pas touché.

### 15.1 Fiche et application

**Fiche :** 32 sites rédactionnels (`lot_L4_redactionnel.yaml`) et 14 sites de substitution générés, soit **46 sites** (`lot_L4.yaml`), répartis sur 8 fichiers.

**Adaptations de `apply_G07.py`** (fiches de L1 à L3 régénérées à l'identique) :
- **motif local** `LOC-B5-Q` : B5 n'a pas de motif lexical sûr dans `forbidden_patterns.yaml`. Le motif q isolé est donc borné aux lignes arbitrées 1262–1286 de la base, et son résidu est contrôlé dans cette plage, recalée de la variation nette des lignes en amont ;
- **étiquettes ajoutées** : déclarées site par site (`labels_ajoutes`) et contrôlées.

**Réconciliation [CTRL] :**
- **B5 :** 17 occurrences de q (nœud), réparties en 14 substitutions → j_0 et 3 occurrences traitées dans E28 et E29. q en indice (\operatorname{mar}_q^{(r)}) devient \operatorname{mar}_{j_0}^{(r)}.
- **Conservés :** q et q_0 du paramètre de protocole, hors du bloc (5 occurrences du volume II, dont l. 1796, 1827, 1831).
- **P-B9-K7 :** 3 occurrences, traitées dans E29 et E30.

| Décision | Sites | Fichiers |
|---|---|---|
| C4 | E01–E13 (13 sites à qualifier, § 17.2 de G0.5c) | annexes K (7), L (3), J (1) ; `TABLE_ENONCES.tex` (1) ; `main.tex` (1) |
| C5 | E14, E15 | livre I l. 1380 ; `TABLE_ENONCES.tex` l. 27 |
| B1 | E16–E21 | volume II l. 185, 194, 320, 865, 1137, 1831 |
| B2 | E22, E23 | volume II l. 300 ; étiquette de la section l. 459 |
| B3 | E24–E26 | volume II l. 504–508 ; étiquette de la section l. 545 ; l. 569 |
| B5 | E28, E29 et 14 substitutions | volume II l. 1262–1286 |
| B9 | E27 (B9.1), E29, E30 (B9.9) | volume II l. 571, 1286, 1291 |
| B7 | E31, E32 | `Volume_II/NOTES_V5_17.md` l. 15–16 |

**Variation du nombre de lignes :** volume II **+1** (E24 −3, E26 +4) ; autres fichiers 0.

### 15.2 Contrôle du sens (sites rédactionnels)

| Site | Avant → après | Contrôle du sens |
|---|---|---|
| **C4** E01–E13 | « équivalence de présentation » → « équivalence de présentations état–loi » (résumé, titres de sections, encadré « Convention de présentation état–loi », titre du théorème, registre, table des énoncés, titre de chapitre, annonce de l'annexe L, tableau de l'annexe L, annonce de l'annexe J) ; « les deux présentations du Théorème K » → « les deux présentations état–loi du Théorème K » | rédactions indicatives du § 17.2. **Préservés** : présentation état–loi (construction de K) distinguée du sens général ; « toute équivalence de présentation » (annexe L, corollaire), l. 345, 348, 518 et livre III l. 50 conservés au sens général (complément C4) ; désignations déjà discriminantes (« présentation plastique », « à loi figée ») et emplois locaux du corps de K non alourdis ; étiquettes (`thm:K-equivalence-plasticite`, `lem:K-identite-executions`, `annexe-equivalence-presentation-plasticite`, `cor:L-invariance-rebapteme`) conservées ; aucune démonstration touchée |
| **C5** E14, E15 | « sera appelée historicité structurelle » → « sera appelée non-commutativité des Kairos » ; table : « Non-commutativité des Kairos » | la désignation décrit exactement l'énoncé (famille des opérateurs non commutative) ; commentaire de filiation l. 1382–1386 conservé sans statut de relation ; `prop:t1-historicite-structurelle` conservée ; historicité structurelle du volume II non touchée |
| **B1** E16, E17 | « fibre d'opacité » → « fibre d'opacité complète » (définition l. 185, énoncé de partition l. 194) | objet ρ_X^{-1}(y) |
| **B1** E18 | « … d'une fibre d'opacité selon » → « … d'une fibre d'opacité admissible au flot \mathcal O_y (section \ref{sec:opacity-finite-depth}) selon » | objet confirmé à la clôture de G0.5b ; renvoi vers la définition ultérieure (l. 863) |
| **B1** E19, E20 | définition de \mathcal O_y et titre de la définition de Nerode : « fibre d'opacité admissible au flot » | distinction fibre / fibre admissible ; admissibilité au flot non confondue avec l'accessibilité |
| **B1** E21 | « d'une coupe de fibre d'opacité à lecture fixée » → « d'une coupe Σ ⊂ \mathcal O_y à lecture fixée » | objet identifié (coupe paramétrée par ϑ ∈ Ω, l. 873–876) ; contrôle de la l. 1831 maintenu par B1 |
| B1, emplois génériques | l. 856, 909, 1790, 1858 | inchangés (portée locale ou programme) |
| **B2** E22, E23 | « Par l'invariance d'admissibilité du socle, \Supp = C » → « Sous réserve de l'admissibilité des états retenus à granularité G_1, notamment des bords gauches des cascades, l'invariance d'admissibilité du socle donne \Supp^{G_1}_{\M}(C) = C (définition à la section \ref{sec:granularites-execution}). Indépendamment de cette égalité, on pose directement… » ; étiquette ajoutée à la section « Granularités d'exécution » | proposition indicative ; condition des bords gauches rappelée ; égalité conditionnelle (R-G0-20 ouverte) ; Rep^{max} défini indépendamment ; fermeture de C non imposée ; aucun support G_0 |
| **B3** E24–E26 | l. 504 : « elle induit donc une flèche G_1. On obtient provisoirement une inclusion de granularités [\Hyb_{G_0} ⊆ \Hyb_{G_1}] » → « elle induit donc une flèche G_1 au sens ci-dessus. La traduction de cette remarque au niveau des catégories ambiantes est discutée après leur construction (section \ref{sec:morphismes-dynamiques}) » ; après la construction (l. 569) : « La remarque de la section des granularités donne provisoirement [\Hyb_{G_0} ⊆ \Hyb_{G_1}] ; sa nature exacte, en particulier le passage de G_0 à G_1 de la préservation des exécutions, n'est pas établie ici » ; étiquette ajoutée à la section « Morphismes dynamiques… » | proposition indicative. L'inclusion et son caractère provisoire sont conservés ; seule la place change : les catégories ne sont plus employées avant leur construction. Aucune hypothèse supprimée : \Hyb_{G_0}, \Hyb_{G_1} n'ont aucun usage ultérieur (G0.5b § 13.2). L'inclusion n'est pas requalifiée en foncteur ni en projection ; portée locale des catégories hybrides préservée ; R-G0-22, R-G0-15 maintenues |
| **B9.1** E27 | « Transport attendu de l'historicité structurelle » → « … structurelle ordinale » | désignation exacte de H^{s,ord} (définition l. 259) ; concept général inchangé |
| **B5** E28 | « par la trace d'un nœud q » → « par la trace d'un nœud fixé j_0 (l'indice ne renvoie pas à la numérotation des nœuds) » | précision à la première déclaration ; j reste la variable liée (« τ_j, j ≠ j_0 ») ; i_r^*, m_r, d_r et indices des protocoles inchangés |
| **B5, B9.9** E29 | « avec q = 7 » → « avec j_0 = 7 » ; « que q devienne » → « que j_0 devienne » ; « poussés jusqu'à K = 7 », « non séparés jusqu'à K = 7 » → « jusqu'au septième Kairos » | K = 7 est la borne de l'exploration numérique comptée en Kairos (G0.5b § 23.2) ; sens préservé ; rangs effectivement rencontrés non confondus |
| **B9.9** E30 | légende : « jusqu'à K = 7 » → « jusqu'au septième Kairos » | image PNG non modifiée (L6, R-G0-04) |
| **B7** E31, E32 | `NOTES_V5_17.md` : « (H1)–(H5) » → « (H1)–(H5) de la note compagnon » ; « (H2) » qualifiée « (hypothèse de la note compagnon) » | désignation qualifiée hors de la portée locale ; aucune assimilation à H1–H4 du socle ; aucune renumérotation ; compagnons intacts |

**Non engagé :** aucun complément de L5 (application globale de réponse, raccord D-A1, T-1, S5, S7…).

### 15.3 Contrôles [CTRL]

| Contrôle | Résultat |
|---|---|
| Réconciliation | 46 sites sur 46 ; LOC-B5-Q 17 (14 + 3), P-B9-K7 3 (dans E29, E30) ; texte hors sites identique à la base ; variation des lignes conforme (volume II +1) ; étiquettes : seulement les deux ajouts déclarés (`sec:granularites-execution`, `sec:morphismes-dynamiques`) ; aucun autre fichier de `Volume_I/` ou `Volume_II/` modifié |
| Rétro-substitution par site | état de base redonné octet pour octet dans les 8 fichiers |
| Substitutions pures | les 14 q → j_0 : rétro-substitution textuelle ; écriture d'indice `{j_0}` contrôlée (test) |
| Contrôle positif | j_0 **17** ; « état--loi » **13** ; « non-commutativité des Kairos » **1** et « Non-commutativité des Kairos » **1** ; « d'opacité complète » **2** ; « admissible au flot » **3** ; « septième Kairos » **3** ; \Supp^{G_1}_{\M}(C) **1** |
| Motifs | **les 20 motifs nuls** dans leurs portées (`check_notations.py`, état courant : conforme) ; LOC-B5-Q nul dans sa plage. [CONSTAT] Ce résultat est nécessaire mais non suffisant : les sites rédactionnels de L4 n'ont pour la plupart aucun motif, et c'est le contrôle du sens (§ 15.2) qui les valide |
| Lots clos | L1 (`c163919`), L2 (`ee610fc`), L3 (`86589f0`) conformes sur leur état de clôture |

**Compilations** (séquences de référence, pdflatex, `SOURCE_DATE_EPOCH` fixé) :

| | Volume I L3 → L4 | Volume II L1 (dernier état modifié) → L4 |
|---|---|---|
| Codes de sortie | 0 0 0 0 → 0 0 0 0 | 0 0 0 → 0 0 0 |
| Pages | 306 → 306 | 42 → 42 |
| Erreurs ; références non définies | 0 ; 0 → identique | 0 ; 0 → identique (les deux nouveaux renvois sont résolus : sections 8 et 9) |
| Overfull / underfull | 2 / 7 → 2 / 7 | 0 / 0 → 0 / 0 |
| Avertissements | 0 → 0 | 8 hyperref (R-G0-07) → 8 |
| Labels | 525 → 525, **identiques avec leurs pages** | 19 → 21 (deux ajouts) ; les 19 existants **inchangés, pages comprises** |

**Écarts de composition :**
- **Volume I :** le texte de 13 pages diffère. Le découpage ne change qu'en page 280 (titres de l'annexe K allongés) et sur la dernière page de la table des énoncés ; aucun label ne bouge.
- **Volume II :** le texte de 16 pages diffère. Les débuts de page changent aux pages 4, 11–15 et 27–29 (reflux après B2, B3 et B1) ; le volume garde 42 pages et aucun label existant ne change de page.
- Aucun réglage de mise en page.

**Non-régression :** `render_registry.py --check`, `consolidate_G05e.py --check`, `build_crosswalk.py`, `build_collisions.py` (fichiers dérivés G0.4 non réécrits), `check_regression.py` (0 différence), `check_notations.py --inventaire --ref 6a637c8` (20 / 20), `check_macros_latex.py` : conformes. 85 tests passent. Lean, figures, preuves compagnons et dépôts connexes non modifiés. Réserves inchangées, notamment R-G0-04, R-G0-07, R-G0-15, R-G0-20, R-G0-21 (les deux renvois nouveaux sont résolus), R-G0-22, R-G0-23 et R-G0-24.

### 15.4 Commit envisagé (après validation)

- **Manuscrits (8 fichiers) :**
  - `Volume_I/main.tex`, `IWS_PART_I.tex`, `TABLE_ENONCES.tex` ;
  - `Annexes/IWS_ANNEXE_J.tex`, `K`, `L` ;
  - le volume II, V5.17 ;
  - `Volume_II/NOTES_V5_17.md`.
- `notations/G07/lot_L4_redactionnel.yaml`, `notations/G07/lot_L4.yaml`.
- `notations/scripts/apply_G07.py`, `notations/scripts/tests/test_G07.py`.
- `audits/G0/G0_07_application_plan.md`, `audits/G0/STATUS.md`.

Aucune sortie de compilation.

### 15.5 Validation (01/12/2026)

Interventions et contrôles du § 15 validés intégralement ; deux étiquettes de section nouvelles validées ; 544 labels historiques préservés (525 au volume I, 19 au volume II) ; variations locales de composition acceptées sans compensation. **B3 :** le caractère non établi de l'inclusion provisoire \Hyb_{G_0} ⊆ \Hyb_{G_1} est explicitement préservé (« sa nature exacte … n'est pas établie ici ») ; R-G0-22 et R-G0-15 maintenues. Confirmations du groupe C de l'annexe C et du renvoi de la l. 1398 validées définitivement. Périmètre du § 15.4 validé ; commit et push autorisés sur `harmonisation/g0`, sans fusion dans `main`. T-1 validée sur le fond, avec correction du typage demandée (§ 16).

## 16. Rédactions T-1 (annexe H) et S5 (volume II) (01/12/2026 ; validées et appliquées, § 17.4)

Rédactions soumises avant application, puis validées par l'auteur le 01/12/2026 (T-1 dans le cadre des lectures binaires, sans généralisation aux lectures multivaluées ; S5 sans sa dernière phrase redondante).

### 16.1 T-1 — typage corrigé

**Décision de l'auteur.** T-1 validée sur le fond. À corriger : distinguer le domaine des paramètres de la famille du domaine scalaire des contenus ; définir la bascule sur la réponse composée et non sur la carte de réponse ; obtenir l'inclusion sous la seule continuité de l'application de contenu ; rappeler la constance locale (automatique en binaire) dans la démonstration ; conserver une inclusion ; privilégier les notations existantes ; aucune topologie sur \mathcal C ; aucune condition sur les composantes ; distinguer bascule locale, changement entre paramètres séparés et évolution temporelle.

**Correction du typage [CONSTAT].** Au § 14, la condition de constance locale portait sur q, définie sur Λ, alors que la bascule est une propriété de f = q ∘ S_𝒜, définie sur I, et que la conclusion est une préimage par S_𝒜. Les deux niveaux sont désormais séparés :

| Schéma demandé | Notation retenue | Statut dans l'annexe H |
|---|---|---|
| I, domaine des paramètres | I (s_0 ∈ I, l. 316–320) | **existante** |
| Λ, domaine scalaire des contenus alignés | Λ = {s ∈ ℝ : s𝐮_1 ∈ \mathcal C}, topologie induite par ℝ | **seul symbole nouveau** (voir ci-dessous) |
| σ : I → Λ | S_𝒜 : I → Λ (carte totale d'écriture) | **existante** ; seul son codomaine est précisé |
| q : Λ → {0, 1} | \mathcal Q_{𝒫,𝔯}(s), abréviation de \mathcal Q_{𝒫,𝔯}(s𝐮_1) | **existante** (eq. `annexe-H-omega-seuil`), déclarée explicitement |
| b = q ∘ σ | f(s_0) = \mathcal Q_{𝒫,𝔯}(S_𝒜(s_0)) | **existante** (section « Décomposition des sources de non-monotonie ») |
| A_ℓ = q^{-1}({1}) | \mathcal Q_{𝒫,𝔯}^{-1}(1) ⊆ Λ, trace de A_{𝒫,𝔯} sur la droite | écrit sans symbole nouveau |
| B_b | « l'ensemble des points de bascule » | en toutes lettres, sans symbole |

**Pourquoi Λ est nécessaire.**
- [CTRL] L'annexe emploie I à la fois pour le paramètre (s_0 ∈ I) et pour les contenus scalaires de la famille alignée (« 𝐬 = s𝐮_1, s ∈ I ⊆ ℝ », l. 69).
- La carte d'écriture est déclarée S_𝒜 : I → ℝ ; ses valeurs sont des contenus survivants, qui peuvent sortir de I.
- Prendre ℝ comme domaine des contenus supposerait que \mathcal C contient la droite entière : ce serait une hypothèse nouvelle.
- Λ est la plus petite précision qui type correctement q sans rien poser sur \mathcal C. [CTRL] S_𝒜(I) ⊆ Λ, puisque S_𝒜(s_0)𝐮_1 = 𝐬_r est un contenu survivant (eq. `annexe-H-carte-ecriture`).

**Rédaction exacte proposée** (remplace l'encadré, la démonstration et la remarque des l. 581–607 ; étiquettes `cor:H-localisation-bascules` et `eq:annexe-H-preimage-frontiere` conservées) :

```latex
\resultstep{cor:H-localisation-bascules}
\begin{encadre}[title={Corollaire \theproposition{} --- Localisation exhaustive des bascules}]
Sous les hypothèses du Théorème~\ref{thm:H-contenu-survivant}, considérons
la famille préfixée alignée $(X_0(s_0))_{s_0\in I}$, pour une lecture binaire.
Notons
\[
\Lambda=\{s\in\mathbb R\mid s\mathbf u_1\in\IWSContents\},
\]
muni de la topologie induite par $\mathbb R$, le domaine scalaire des contenus
alignés, et $\IWSRespMap_{\mathcal P,\IWSRes}(s)$ l'abréviation de
$\IWSRespMap_{\mathcal P,\IWSRes}(s\mathbf u_1)$ pour $s\in\Lambda$.
La carte totale d'écriture prend ses valeurs dans $\Lambda$, et la réponse
préfixée est $f=\IWSRespMap_{\mathcal P,\IWSRes}\circ S_{\mathcal A}$.
Un paramètre $s_0\in I$ est un \emph{point de bascule} de la famille préfixée
si $f$ n'est constante sur aucun voisinage de $s_0$ relatif à $I$.
Si $S_{\mathcal A}:I\to\Lambda$ est continue, l'ensemble des points de bascule
est contenu dans
\begin{equation}
\label{eq:annexe-H-preimage-frontiere}
S_{\mathcal A}^{-1}
\bigl(\partial_\Lambda\IWSRespMap_{\mathcal P,\IWSRes}^{-1}(1)\bigr),
\end{equation}
où $\partial_\Lambda$ désigne la frontière relative à $\Lambda$ et
$\IWSRespMap_{\mathcal P,\IWSRes}^{-1}(1)$ la trace de
$A_{\mathcal P,\IWSRes}$ sur la droite des contenus alignés.
\end{encadre}

\paragraph{Démonstration.}
Soit $s_0\in I$ tel que $S_{\mathcal A}(s_0)\notin
\partial_\Lambda\IWSRespMap_{\mathcal P,\IWSRes}^{-1}(1)$. La lecture étant
binaire, $\Lambda\setminus\partial_\Lambda\IWSRespMap_{\mathcal P,\IWSRes}^{-1}(1)$
est la réunion des intérieurs relatifs de
$\IWSRespMap_{\mathcal P,\IWSRes}^{-1}(1)$ et de
$\IWSRespMap_{\mathcal P,\IWSRes}^{-1}(0)$, ouverts de $\Lambda$ sur lesquels
$\IWSRespMap_{\mathcal P,\IWSRes}$ vaut respectivement $1$ et $0$ : elle y est
localement constante. Il existe donc un ouvert $V$ de $\Lambda$ contenant
$S_{\mathcal A}(s_0)$ sur lequel $\IWSRespMap_{\mathcal P,\IWSRes}$ est
constante. Par continuité de $S_{\mathcal A}$, il existe un voisinage $U$ de
$s_0$ relatif à $I$ tel que $S_{\mathcal A}(U)\subseteq V$. Alors $f$ est
constante sur $U$, et $s_0$ n'est pas un point de bascule.
\hfill$\square$

Le corollaire n'énonce qu'une inclusion. Elle peut être stricte : une
tangence à la frontière peut ne pas changer la valeur binaire, et certains
points de la frontière peuvent n'être atteints par aucune valeur de la carte
d'écriture. Un point de bascule est une propriété locale de $f$ en un
paramètre ; que $f$ prenne des valeurs différentes en deux paramètres séparés
n'en fournit un entre eux que si l'intervalle qui les joint est contenu dans
$I$. Aucune évolution temporelle n'intervient : chaque valeur de $f$ est la
réponse, lue en fin de sonde, d'un système de la famille.
```

**Contrôle du sens :**
- **Hypothèses :** les hypothèses du théorème, la lecture binaire (cadre de la discussion qui précède, l. 554) et la continuité de S_𝒜. La constance locale n'est plus une hypothèse : elle est rappelée et justifiée dans la démonstration. Aucune condition sur les composantes, aucune topologie sur \mathcal C.
- [CONSTAT] **Lectures à plus de deux valeurs :** l'énoncé historique ne précisait pas binaire, mais sa démonstration supposait la constance de \mathcal Q sur des composantes. La version proposée restreint explicitement le corollaire au cas binaire, le seul où cette constance est acquise. Pour une lecture non binaire, l'inclusion vaudrait sous la condition de constance locale de \mathcal Q hors de la frontière, sans être automatique. Ce cas n'est pas énoncé : à confirmer par l'auteur.
- **Préservés :** `cor:H-equation-seuil`, la section « Nombre de seuils », les îles, `thm:H-contenu-survivant` et l'étiquette de l'équation.
- **Table de notation de l'annexe H :** ajout proposé de « Λ & domaine scalaire des contenus alignés ».

### 16.2 S5 — site d'insertion et texte exact

**Site confirmé [CTRL].** Volume II, sous-section « G_1 : flot et bords de cascade » (section « Granularités d'exécution », étiquette `sec:granularites-execution` posée en L4). Le texte proposé remplace le paragraphe « Le support G_1 doit contenir… » et ses deux formules (l. 480–489), placés **après** les définitions dont ils dépendent :
- \bar γ et \mathcal T_ev(γ) ;
- les valeurs unilatérales γ^±(t) et la convention γ^-(0) := x_0 ;
- K^* ;
- et, plus haut, γ_{x,\mathcal H} (l. 86–89), I ⊆ C et \mathcal B ⊆ \M (l. 165), \Madm_x.

Le renvoi de la l. 300 (posé en L4) pointe vers cette section : la définition précède donc sa première utilisation formelle, ou y est renvoyée.

**Défaut corrigé [CONSTAT].** Dans la formule actuelle de \Reach^{G_1}, l'exécution γ est libre, ni quantifiée ni rattachée à I et \mathcal B. \Reach^{flow} est employé sans être défini.

**Texte exact proposé :**

```latex
Pour un domaine initial $I\subseteq C$ et une classe $\mathcal B\subseteq\M$,
les ensembles suivants sont définis existentiellement : un état est retenu
s'il est visité par au moins une exécution $\gamma_{x,\mathcal H}$ issue d'un
état $x\in I$ sous une histoire $\mathcal H\in\mathcal B\cap\Madm_x$.
L'ensemble des états visités pendant les phases de flot est
\[
\Reach^{\mathrm{flow}}_{\mathcal B}(I)
=
\bigcup_{x\in I}\ \bigcup_{\mathcal H\in\mathcal B\cap\Madm_x}
\bigl\{\bar\gamma_{x,\mathcal H}(s):
s\notin\mathcal T_{\mathrm{ev}}(\gamma_{x,\mathcal H})\bigr\},
\]
où $s$ parcourt les temps externes où $\bar\gamma_{x,\mathcal H}$ est définie.
Le support $G_1$ doit contenir en outre les deux bords de chaque cascade :
\[
\Reach^{G_1}_{\mathcal B}(I)
=
\Reach^{\mathrm{flow}}_{\mathcal B}(I)
\cup
\bigcup_{x\in I}\ \bigcup_{\mathcal H\in\mathcal B\cap\Madm_x}
\bigl\{\gamma_{x,\mathcal H}^-(t),\gamma_{x,\mathcal H}^+(t):
t\in\mathcal T_{\mathrm{ev}}(\gamma_{x,\mathcal H})\bigr\},
\]
\[
\Supp^{G_1}_{\mathcal B}(I)=I\cup\Reach^{G_1}_{\mathcal B}(I).
\]
Les états intermédiaires d'une cascade, portés par des composantes de durée
nulle du domaine hybride, ne sont pas retenus à granularité $G_1$ ; aucun
support à granularité $G_0$ n'est défini. Dans le régime maximal, l'égalité
$\Supp^{G_1}_{\M}(C)=C$ résulte de l'inclusion de $C$ dans le support et de
l'invariance d'admissibilité des états retenus ; celle des bords gauches
$\gamma^-(t)$, $t>0$, n'est pas établie en général, et l'égalité reste
conditionnelle. Elle n'exprime ni une contrôlabilité ni une accessibilité
mutuelle.
```

**Contrôle du sens :**

| Point | Avant | Après |
|---|---|---|
| Quantification | γ libre | existentielle sur x ∈ I et \mathcal H ∈ \mathcal B ∩ \Madm_x (S5, § 18.1). L'intersection est écrite explicitement : \mathcal B_x n'est défini (l. 202) que pour la classe globale fixée |
| \Reach^{flow} | non défini | défini par la trajectoire G_1 hors des temps événementiels (forme validée à la clôture de G0.5a, § 19.2) |
| Granularités | G_1 implicite | états intermédiaires exclus à G_1 ; aucun support G_0 ; distinction G_0 / G_1 préservée |
| Valeurs unilatérales | γ^-(t) = lim_{s↑t} \bar γ(s), convention γ^-(0) := x_0 | inchangées : définitions conservées en amont, aucune existence de limite ajoutée |
| Domaines admissibles | I ⊆ C, \Madm_x | inchangés |
| Égalité Supp^{G_1}_{\M}(C) = C | « Supp = C » (corrigé en L4) | conditionnelle, sans fermeture de C imposée ; R-G0-20 ouverte |

[CONSTAT] La dernière phrase recoupe celle qu'a introduite B2 à la l. 300 : la condition y est rappelée là où l'égalité est employée, et justifiée ici où le support est défini. L'auteur peut préférer s'arrêter à « …n'est défini. ». Aucune autre modification ; aucun énoncé démontré ne dépend de l'admissibilité des bords gauches (G0.5a § 19.2).

## 17. Lot L5 — corrections scientifiques et compléments définitionnels (01/12/2026 ; validé et clôturé le 01/12/2026)

**Base :** commit de clôture de L4 (`e9cd7a7`) ; références figées préservées. **Appliqués :** S4/D-A1, D-A1-COMPL, S7, A-G02-14, A-G02-16 (19 sites rédactionnels, 10 fichiers, `lot_L5_redactionnel.yaml` / `lot_L5.yaml`). Puis, après validation de leurs rédactions, **T-1 et S5** (§ 17.4). A-G02-15 exclue. L6 n'est pas engagé (inventaire au § 18).

### 17.1 Fiches par intervention

Chaque site porte sa **catégorie** (complément définitionnel ou correction scientifique), contrôlée par un test.

**(a) S4 et D-A1 — application globale de réponse** *(complément définitionnel)*

| Site | Texte historique → texte cible | Hypothèses | Énoncés dépendants | Contrôles spécifiques |
|---|---|---|---|---|
| E01 annexe G, avant l'éq. `annexe-G-equivalence` | — → « Sous l'hypothèse de la section [Protocoles et classes admissibles], selon laquelle chaque histoire de 𝔅 possède une exécution et une lecture bien définies, on appelle application globale de réponse sur 𝔅 l'application \mathcal R^{𝔅,𝔯} : 𝔛 → (\mathcal Y_𝔯)^{𝔅}, X ↦ (\mathcal R_X^𝔯(\mathcal H))_{\mathcal H∈𝔅}, où (\mathcal Y_𝔯)^{𝔅} désigne l'ensemble des applications de 𝔅 dans \mathcal Y_𝔯, sans structure supplémentaire. Elle se distingue des réponses individuelles et des cartes de réponse. » | H-EXEC repris textuellement de l'annexe (l. 128–131) ; H-COMP implicite dans la lecture à valeurs dans \mathcal Y_𝔯 ; aucune structure | ∼_{𝔅,𝔯}, quotient, théorème K : inchangés | G-A : aucun symbole nouveau ([CTRL] macros de famille `\IWSGlobResp`, `\IWSObs`, `\IWSResp`) ; distinction des trois niveaux (S4) |
| E02 annexe G | ajout : « Autrement dit, X ∼_{𝔅,𝔯} Y si et seulement si \mathcal R^{𝔅,𝔯}(X) = \mathcal R^{𝔅,𝔯}(Y). » | — | définition de ∼ inchangée (S4 : égalité des images) | relation et étiquette inchangées |
| E03 annexe K, (P5) | « La lecture ω_𝔯 et la réponse \mathcal R^{𝔅,𝔯} dépendent de l'exécution produite, non de l'étiquette… » → « La lecture ω_𝔯 ne dépend que de l'exécution produite, non de la convention de factorisation entre état et loi, c'est-à-dire de l'étiquette… L'application globale de réponse \mathcal R^{𝔅,𝔯} (renvoi) est formée de ces lectures. (P5) ne suppose pas l'égalité des réponses des deux présentations : cette égalité résulte de l'identité des exécutions et de cette invariance de la lecture. » | (P5) allégée de la réponse : conforme à S4 ; **(P4) non modifiée, R-G0-17 ouverte** | théorème K : sa démonstration conclut déjà à l'égalité des cartes par l'identité des exécutions (G0.5a § 13.2) | proposition indicative § 13.4 |
| E04 annexe K, D-08 | « … un invariant de \mathcal R^{𝔅,𝔯} » → « … un invariant de l'application globale de réponse \mathcal R^{𝔅,𝔯} (renvoi) » | contenu de D-08 inchangé | — | — |
| E05 livre II, chapitre « Passage vers le Tome III » | ajout avant la phrase de L2 : « Cette écriture particulière rassemble une durée critique, un seuil d'intensité et un attracteur final ; son rapport avec la réponse observationnelle, qui lit une exécution, est situé au Tome III (renvoi). » | triplet conservé (T-A) ; aucune résolution déclarée (T-B non retenue) | — | R-G0-23 ouverte |

**(b) D-A1-COMPL** *(complément définitionnel)*

| Site | Texte historique → texte cible | Contrôle |
|---|---|---|
| E06 livre III l. 333–339 | « L'écriture employée à la fin du Tome II peut maintenant être précisée. […] l'expression \mathcal R_{\mathcal H_0}(𝔲) désigne la réponse obtenue… » → « …peut maintenant être située. […] on abrège en \mathcal R_{\mathcal H_0}(𝔲) la réponse obtenue… Cette abréviation reprend la forme de l'écriture du Tome II sans en identifier les composantes : la durée critique et le seuil d'intensité du triplet y sont des quantités construites sur des familles d'expériences, non des lectures d'une exécution, et l'attracteur final n'y est pas défini en général. La filiation est conceptuelle ; le paramètre 𝔲 n'y joue pas nécessairement le même rôle, et le raccord formel n'est pas établi. » | P1 : la réponse individuelle n'est plus présentée comme une identification du triplet ; l'identification n'est pas restreinte à \mathcal A_∞ ; 𝔲 sans identité de rôle. L'abréviation est conservée, car le livre III l'emploie l. 80–227. La formule développée (l. 341–344) et les définitions de lecture de l'annexe G sont inchangées |
| E07 annexe G l. 293–297 | « …par exemple repos ou appropriation. » → « …repos ou appropriation, l'attracteur de référence étant fixé. Le verdict d'appropriation du Tome II compare l'attracteur atteint à l'attracteur initial ; il n'est une lecture terminale que si ce dernier est fixé, par exemple le repos. » | P3 : la présentation n'excède plus les hypothèses de son caractère terminal ; dépendance à l'état de référence documentée ; aucune extension des définitions, aucun nouveau type de résolution ; R-G0-23 ouverte |

**(c) S7 — reset de pression** *(correction scientifique de présentation : spécialisation conditionnelle)*

| Site | Ajout | Justification du déclenchement au seuil [CTRL] |
|---|---|---|
| E08 annexe A (après P^+_{i*} = r_P Θ) | « Comme P^-_{i*} = Θ au saut (renvoi), cette écriture est la spécialisation, au déclenchement exact au seuil, de la règle générale P^+_{i*} = r_P P^-_{i*} (renvoi au Tome I). » | annexe A : i^* = min{i : P_i = Θ} et P_i(t_1) = Θ par continuité (section « Le saut est bien défini ») |
| E09 annexe B l. 750 | « Après un saut, déclenché exactement au seuil (P_i^- = Θ, renvoi), la règle générale P_i^+ = r_P P_i^- donne » | même noyau (R002) |
| E10 annexe C l. 203 | « Après ce saut, puisque P^-_{i*} = Θ, » | p = Θ posé l. 198–200 |
| E11 annexe E l. 548 | « Lors d'un Kairos, déclenché dans ce modèle au repos exactement au seuil p^- = Θ (la règle générale p^+ = r_P p^- du chapitre [R2] y devient p^+ = r_P Θ), » | modèle réduit au repos (l. 508) ; événement au plus petit Δ tel que p(Δ) = Θ (l. 726). La spécialisation couvre la section (l. 719, 822 inchangées) |

- **Inchangés :** livre I l. 626 (r_P P^-) ; livre II l. 1059 (r_P p^-, aucune garde ajoutée).
- **Gardes et domaines :** inchangés.
- **R-G0-16 :** maintenue ; l'équivalence n'est pas étendue au-delà du cycle au repos.
- **Lean :** correspondance déjà documentée (README l. 127–131) ; non modifié.

**(d) A-G02-14 — branche résistante** *(correction scientifique, numérique)*

| Site | Historique → cible | Recalcul |
|---|---|---|
| E12 livre II l. 482, 484 | −2,1774 → **−2,1779** ; 0,3216 → **0,3220** | c₁ = −w/α = −2,177911 ; c₂ = −ζc₁²/(3m₁A) = 0,321955 |
| E13 annexe D l. 809 | −2,1774 → −2,1779 | cohérent avec la l. 612 (−2,17791) |
| E14 annexe F l. 319 | −2,1774 → −2,1779 | idem |
| E15 annexe F l. 330 (dépendant) | à 3g_c : −0,1411 → **−0,1412** | c₁δ + c₂δ², δ = 2g_c : −0,14116 (ancien c₁ : −0,14113) ; à 2g_c : −0,07092, soit −0,0709, inchangé ; racines numériques −0,0710 et −0,1421 inchangées |

[CTRL] `D2_resistant_branch_check.py` rejoué : sortie **identique** à la sortie de référence (contrôle de Newton compris). Les contributions 27,40 ; −52,31 ; 26,15 (annexe D l. 783–788) et les énoncés « s'annulent presque » relèvent de **A-G02-15, exclue** : non modifiés. Les copies du dépôt connexe iws-lean, qui portent encore −2,1774, ne sont pas modifiées.

**(e) A-G02-16 — seuil de compétition** *(correction scientifique : définition et portée d'un énoncé)*

| Site | Historique → cible | Contrôles |
|---|---|---|
| E16 annexe D l. 1912–1933 | « ζ_min(k) = min_{x>0} x/(Λ_q tanh x). Un état actif existe si ζ ≥ ζ_min(k). » → « ζ_inf(k) = inf_{x>0} … Pour λ ≥ 0, q ∈ ℕ et k réel, un état actif existe si ζ > ζ_inf(k) et n'existe pas si ζ < ζ_inf(k). Lorsque ζ_inf(k) < 1, l'infimum est atteint en un x > 0. Pour ζ < 1, un état actif existe si et seulement si ζ ≥ ζ_inf(k). L'infimum n'est pas toujours un minimum : pour k = 0, la fonction minimisée est strictement supérieure à 1 sur ]0, +∞[ et tend vers 1 en 0. » | énoncés repris un à un des théorèmes Lean cités dans A-G02-16, sans hypothèse ajoutée ; Lean non modifié ni recompilé |
| E17 annexe D l. 1947 ; E18 livre II l. 816, 822 ; E19 livre II l. 861 | ζ_min → ζ_inf | **valeurs inchangées après vérification** (script `zeta_inf_check.py`, scratchpad) : q = 2, k = α/β, ζ_inf = 0,398579 → 0,3986 ; k = (α + 0,2)/β, ζ_inf = 0,377249 → 0,3772 ; g_comp tel que ζ_inf((α − g)/β) = 0,8 : 0,375655 → 0,3757. Infima atteints (valeurs < 1) ; ζ = 0,8 < 1, donc l'équivalence d'existence s'applique aux énoncés « sous ce seuil / au-dessus » ; k = 0 : borne 1 non atteinte |

[CONSTAT] Avec q = 1, on obtiendrait 0,428926 et g_comp = 0,344861. Les valeurs du manuscrit correspondent donc à la branche à deux composantes actives, conformément au texte de l'annexe D (« branche à deux composantes actives »). La phrase « la valeur numérique vient de la minimisation » reste exacte, puisque l'infimum y est atteint.

### 17.2 Contrôles [CTRL]

| Contrôle | Résultat |
|---|---|
| Réconciliation | 19 sites sur 19 ; texte hors sites identique à la base ; variations de lignes conformes aux déclarations ; étiquettes inchangées ; aucun autre fichier modifié ; volume II non modifié |
| Rétro-substitution par site | état de base redonné octet pour octet. **Elle ne valide pas les corrections scientifiques** : celles-ci reposent sur les recalculs (d), (e) et la confrontation aux énoncés Lean |
| Contrôle positif | \mathcal R^{𝔅,𝔯} (macro) **5** (G 3, K 2) ; \mathcal R^{\mathfrak B,\IWSRes} en écriture directe : **0** ; \zeta_{\inf} **9** ; \zeta_{\min} **0** ; −2,1774 **0** ; −2,1779(g − g_c) **3** ; 0,3216 **0** ; −0,1411 **0** |
| Motifs | **les 20 motifs nuls** (`check_notations.py`, état courant) |
| Lots clos | L1 à L4 conformes sur leur état de clôture |
| Volume I compilé | codes 0 0 0 0 ; **306 → 307 pages** (texte ajouté) ; 0 erreur ; 0 référence ou citation non définie ; 2 / 7 débordements ; 0 avertissement ; **525 labels conservés avec leurs numéros**, 155 changent de page (à partir de la page 93, puis de l'annexe G : décalage d'une page) ; tous les nouveaux renvois sont résolus |
| Non-régression | `render_registry --check`, `consolidate_G05e --check`, `build_crosswalk`, `build_collisions` (dérivés G0.4 non réécrits), `check_regression` (0 différence), `check_notations --inventaire --ref 6a637c8` (20 / 20), `check_macros_latex` : conformes ; 92 tests passent |
| Dépôts | Lean, figures, preuves compagnons et dépôts connexes non modifiés |
| Réserves | R-G0-16, R-G0-17, R-G0-20, R-G0-23 dans leur statut ; A-G02-15 ouverte, non appliquée |

### 17.3 Commit envisagé (après validation)

- **Manuscrits (10 fichiers) :**
  - `Volume_I/IWS_PART_II.tex`, `IWS_PART_III.tex` ;
  - `Annexes/IWS_ANNEXE_A.tex`, `B`, `C`, `D`, `E`, `F`, `G`, `K`.
- `notations/G07/lot_L5_redactionnel.yaml`, `notations/G07/lot_L5.yaml`.
- `notations/scripts/apply_G07.py`, `notations/scripts/tests/test_G07.py`.
- `audits/G0/G0_07_application_plan.md` (§§ 15.5, 16, 17), `audits/G0/STATUS.md`.
- Le script de vérification de ζ_inf est aujourd'hui dans le scratchpad. Je propose de le verser dans `audits/G0/G0_07_controls/zeta_inf_check.py` pour la reproductibilité, sur ta décision.

Aucune sortie de compilation.

### 17.4 Validation, application de T-1 et S5, contrôles finaux (01/12/2026)

**Validation de l'auteur.** Les 19 sites des §§ 17.1–17.3 et leurs contrôles sont validés. Les corrections numériques A-G02-14 et la correction de définition A-G02-16 sont validées. R-G0-16, R-G0-17, R-G0-20 et R-G0-23 restent dans leurs statuts ; A-G02-15 reste ouverte et exclue. Variations de pagination acceptées sans compensation.

**T-1 et S5 :** rédactions du § 16 validées. Le typage est préservé : S_𝒜 : I → Λ, \mathcal Q : Λ → {0, 1}, f = \mathcal Q ∘ S_𝒜. Les sites ont été ajoutés à la fiche L5, régénérée (**22 sites**, 12 fichiers) ; le lot a été réappliqué depuis la base `e9cd7a7`.

| Site | Intervention | Catégorie |
|---|---|---|
| L5-E20 annexe H, l. 581–607 | corollaire `cor:H-localisation-bascules`, démonstration et remarque remplacés par la rédaction exacte du § 16.1 ; étiquettes conservées | correction d'énoncé |
| L5-E21 table de notation de l'annexe H | entrée « Λ & domaine scalaire des contenus alignés » | complément définitionnel |
| L5-E22 volume II, l. 480–489 | définitions quantifiées de \Reach^{flow}, \Reach^{G_1}, \Supp^{G_1} (texte du § 16.2) | complément définitionnel |

**Dernière phrase de S5 [CTRL].** Elle se composait de deux parties :
- **la condition des bords gauches et le caractère conditionnel de l'égalité** : déjà portés par la l. 300 (L4, B2), donc retirés ;
- **« n'exprime ni une contrôlabilité ni une accessibilité mutuelle »** : précision de la décision S5 (§ 18.1) **absente de la l. 300**. Elle est conservée sous la forme « Le support ainsi défini n'exprime ni une contrôlabilité ni une accessibilité mutuelle. »

**Dépendances entre définitions et énoncés [CTRL] :**
- **T-1 :** f (« Décomposition des sources de non-monotonie »), S_𝒜 (eq. `annexe-H-carte-ecriture`), \mathcal C (théorème de réduction, L2-E07) et 𝐮_1 (l. 66) sont définis avant le corollaire ; `cor:H-equation-seuil`, les îles et le nombre de seuils sont inchangés.
- [CONSTAT] ∂A_{𝒫,𝔯} reste employé de façon descriptive aux l. 297–301 et 466, et dans la table (« frontière de commutation sur l'espace des contenus »), sans topologie déclarée sur \mathcal C. T-1 ne portait que sur le corollaire ; signalé, non modifié.
- **S5 :** \bar γ, \mathcal T_ev, γ^± et la convention γ^-(0) sont définis juste avant ; γ_{x,\mathcal H} (l. 86), I ⊆ C et \mathcal B ⊆ \M (l. 165), \Madm_x plus haut. Le renvoi de la l. 300 pointe vers la section qui contient désormais la définition ; aucun énoncé démontré n'en dépend (G0.5a § 19.2).

**Vérification numérique de ζ_inf.** Le script est versé dans `audits/G0/G0_07_controls/zeta_inf_check.py` et rattaché à A-G02-16. Il documente :
- les paramètres, les expressions et la méthode (grille logarithmique, section dorée, dichotomie) ;
- la tolérance (5·10⁻⁵ à l'arrondi publié), l'absence de dépendance (bibliothèque standard) et les valeurs attendues.

[CTRL] Il est reproductible hors du dépôt et de la session, avec le Python de l'environnement comme avec celui du système (code 0, environ 2 s). Un test l'exécute. Sa portée est explicite : cas particuliers numériques ; les énoncés généraux relèvent de la formalisation Lean, que le script ne réexécute pas.

**Anomalies actualisées** (`RESERVES.md`, colonne Statut) :
- **corrigées :** A-G02-14, A-G02-16 ;
- **appliquées :** A-G02-02 (R-G0-20 ouverte), A-G02-08 (R-G0-16 maintenue) ;
- **levée :** A-G02-05 (R-G0-17 ouverte).

Aucune réserve scientifique n'est close.

**Contrôles finaux [CTRL] :**

| Contrôle | Résultat |
|---|---|
| Fiche L5 | 22 sites (19 + T-1 ×2 + S5) ; texte hors sites identique à la base ; lignes et étiquettes conformes ; rétro-substitution exacte |
| Contrôle positif | \mathcal R^{𝔅,𝔯} (macro) 5 ; \zeta_{\inf} 9 ; −2,1779(g − g_c) 3 ; ∂_Λ 4 ; \Reach^{flow}_{\mathcal B}(I) 2 ; \mathcal B ∩ \Madm_x 4 ; écritures supprimées (\zeta_{\min}, −2,1774, 0,3216, −0,1411, \mathcal R^{\mathfrak B,\IWSRes} direct) : 0 |
| Contrôles mathématiques | D2 rejoué (sortie identique) ; annexe F l. 330 recalculée (−0,14116) ; `zeta_inf_check.py` conforme ; démonstration de T-1 relue (contraposée, voisinages relatifs à I et Λ) |
| Vingt motifs historiques | nuls (`check_notations.py`, état courant) |
| Lots clos | L1 (`c163919`), L2 (`ee610fc`), L3 (`86589f0`), L4 (`e9cd7a7`) conformes sur leur état de clôture |
| Tests et non-régression | 93 tests ; `render_registry --check`, `consolidate_G05e --check`, `build_crosswalk`, `build_collisions` (dérivés G0.4 non réécrits), `check_regression` (0 différence), inventaire de référence 20 / 20, `check_macros_latex` : conformes |
| Références figées | intactes (g0-baseline, reference_305, reference_E, reference_F) |
| Dépôts | Lean, figures, preuves compagnons et dépôts connexes non modifiés |

**Compilations intégrales** (séquences de référence, pdflatex, `SOURCE_DATE_EPOCH` fixé) :

| | Volume I (L4 → L5) | Volume II (L4 → L5) |
|---|---|---|
| Codes de sortie | 0 0 0 0 | 0 0 0 |
| Pages | 306 → **308** | 42 → 42 |
| Erreurs ; références non définies ; citations non définies ; « Rerun » | 0 ; 0 ; 0 ; 0 | 0 ; 0 ; 0 ; 0 |
| Overfull / underfull | 2 / 7 (inchangé) | 0 / 0 (inchangé) |
| Avertissements | 0 | 8 « Token not allowed in a PDF string » d'hyperref (R-G0-07), inchangés |
| Labels | 525, numéros identiques ; 155 changent de page (texte ajouté dans les livres II–III et les annexes D–H) | 21, numéros identiques ; 4 changent de page (`fig:opacity-walls-control`, `fig:opacity-adaptive-refinement`, `fig:opacity-recursive-refinement`, `fig:reachability-joint-n9`), après S5 |

**Commit :**
- 12 manuscrits ;
- `notations/G07/lot_L5*.yaml` ;
- `apply_G07.py`, `tests/test_G07.py` ;
- `audits/G0/G0_07_controls/zeta_inf_check.py` ;
- `G0_07_application_plan.md`, `RESERVES.md`, `STATUS.md`.

Aucune sortie de compilation ni fichier temporaire.

## 18. L6 — inventaire d'application (01/12/2026, lecture seule ; aucune intervention graphique)

**Base :** état de clôture de L5 (`02edfd9`). Figures lues directement (PNG examinés visuellement ; PDF extraits avec `pdftotext`) ; empreintes et provenance selon le manifeste G0.0 (§ 4). Aucun fichier de figure, aucune source de figure et aucun dépôt connexe n'est modifié.

### 18.1 Figures référencées (15) et inscriptions

| Figure | Volume, emplacement | Format, source | Provenance (R-G0-04) | Inscriptions relevées | Écart avec les notations harmonisées |
|---|---|---|---|---|---|
| `figure_trois_seuils.pdf` | I, livre II l. 614 | PDF vectoriel, sans source | [IMPOSSIBLE] aucun générateur | g_c = 0,0327, g_ign 0,0556, g_H = 0,1285, g ; « repos stable », « branche résistante » | **aucun** |
| `figure_duree_appropriation.pdf` | I, livre II l. 764 | PDF vectoriel, sans source | [IMPOSSIBLE] | « durée critique T*(g) », « intensité g » | **aucun** |
| `figure_frontiere_reponse.png` (titre interne « F-III.9 ») | I, livre III l. 1703 | PNG, sans source | [IMPOSSIBLE] | titre « frontière d'appropriation **Σ_P** (sonde 80) » ; sections (θ, s), (χ, s), (p, s) ; s_c^−, s_c^+ ; « histoires réelles (F-III.6, D ≥ 15) » | **Σ_P** : famille des frontières notée \mathcal F_{𝒫,𝔯} au volume I depuis C7 (L2) ; indice de résolution absent. [CONSTAT] renvoi interne à une figure « F-III.6 » inexistante dans le volume ; numérotation interne « F-III.x » distincte de la numérotation LaTeX |
| `figure_raccord_frontiere.png` (« F-III.10 ») | I, livre III l. 2178 | PNG, sans source | [IMPOSSIBLE] | « les nappes de **Σ_P** se raccordent-elles aux bords de cellules ? » ; n = 29…37 ; s_c^+, « raccords K », « (C) » | **Σ_P** (idem) ; K, C : cellules et coutures de l'annexe J, conformes |
| `figure_separabilite_budgets.png` (« F-III.3 ») | I, livre III l. 2392 | PNG, sans source | [IMPOSSIBLE] | 𝔅_1, 𝔅_2, 𝔅_3 ; seuils b_H ; « contenu mnésique s (le long de u_1) » | **aucun notationnel** : u_1 est la direction de l'annexe F, hors C8 (conservée) ; [CONSTAT] u_1 non gras, contre \mathbf u_1 dans l'annexe H (typographie seule) |
| `planche_I_sillon.pdf` | I, `main.tex` l. 187 | PDF, source TikZ fragmentaire | source présente, non recompilable (**R-G0-06**) | aucun texte extractible | aucun |
| `planche_II_reste.pdf`, `planche_III_question.pdf` | I, `main.tex` l. 201, 216 | PDF, sources TikZ autonomes | sources présentes, recompilent (G0.0) | aucun texte extractible | aucun |
| `opacity_walls_protocol_control.png` | II, l. 989 | PNG | générateur candidat ; chemin de sauvegarde défectueux (**R-G0-05**) | « P₂ chambre », φ4, φ5, τ0, τ4, τ5, Fix(σ), « u0 = (Ux, Uy) » | aucun : u entrée du noyau et σ du volume II conservés |
| `opacity_adaptive_refinement.png` | II, l. 1028 | PNG | générateur candidat (même nom de sortie) | φ4, φ5 ; « 6 chambres », « 5 chambres » | aucun notationnel ; voir « chambre » ci-dessous |
| `opacity_recursive_refinement.png` | II, l. 1053 | PNG | le script ne produit que le PDF (**R-G0-05**) | « k=4 : 9 chambre(s) », « k=6 : 26 », « k=7 : 26 » ; φ4, φ5 | [CONSTAT] libellé « chambre(s) » (audit V5.16) : le volume II réserve « chambre » à une composante connexe d'une classe de mot (l. 873) ; que les régions colorées comptées soient des chambres ou des classes n'est pas vérifiable sans source |
| `reachability_joint_N9.png` | II, l. 1273 | PNG | [IMPOSSIBLE] | titre « Ensemble atteignable conjoint **R_0^{(1,2)}** sous **U4** » ; θ_1, θ_2 (angles de τ_0) | [CONSTAT] code LaTeX non rendu dans le titre (« R_0^{(1,2)} », « U4 » pour \mathcal U_4) : défaut typographique ; θ_1, θ_2 angles du volume II (aucune réservation, C9) |
| `margin_first_crossing_N9.png` | II, l. 1310 | PNG | [IMPOSSIBLE] | « Marge signée du noeud 7 au seuil d'ajout du 2e Kairos », margin7, k_min = 2, « n=771 hors fuite k=1 », « non séparé (k ≤ 4) » | **B5 : aucune inscription q** (l'hypothèse de G0.5b § 15.2 ne se vérifie pas) : la figure désigne le nœud par son numéro (7), compatible avec j_0 = 7. [CONSTAT] effectifs et horizon de l'image (n = 771, k ≤ 4) distincts de ceux du texte (800 protocoles, 783, septième Kairos) : rapport non établi sans source, non notationnel |
| `active_walls_site2_bas_r4.png` | II, l. 1398 | PNG | candidat par mots-clés seulement | ∂\mathcal P_4 ∖ ∂\mathcal P_3, W_{ij}^{(4)}, c_i, g_{14}^{(4)}, φ4, φ5 | aucun |
| `structural_wall_fixsigma.png` | II, l. 1415 | PNG | candidat par mots-clés seulement | W_{45}^{(2)}, Fix(σ), σ = (12)(45), τ_1 = τ_2, g_{45}^{(2)} | aucun |

**Notations visées par le plan [CTRL]** (ρ, Ω, u, Σ, R_b, ϑ, q, K = 7) :
- **Σ_P** dans deux figures du volume I (F-III.9, F-III.10) : seul écart notationnel effectif.
- **Aucune inscription** de ρ, Ω, R_b, ϑ, q ni K = 7.
- u n'apparaît que comme entrée du noyau (volume II) ou dans u_1 (direction), deux usages conservés.

Les légendes LaTeX ne portent aucun motif obsolète : les 20 motifs sont nuls dans les portées, et la légende de `margin_first_crossing_N9` a été traitée en L4 (B9.9).

**Constats non notationnels**, signalés sans proposition d'intervention en G0.7 :
- textes des images sans accents (« frontiere », « separe ») ;
- numérotation interne « F-III.x » ;
- renvoi à « F-III.6 » ;
- effectifs de `margin_first_crossing_N9`.

### 18.2 Options pour F-III.9 et F-III.10 (Σ_P), séquence décidée en C7

| Option | Faisabilité [CTRL] | Effet |
|---|---|---|
| 1. Régénération depuis les sources | **impossible en l'état** : aucun générateur trouvé (R-G0-04) | — |
| 2. Correction strictement graphique (remplacement du seul libellé Σ_P par \mathcal F_{𝒫} ou \mathcal F_{𝒫,𝔯} dans le PNG) | possible techniquement, mais retouche d'image matricielle : risque de ne plus correspondre à une sortie reproductible ; l'indice 𝔯 n'existe pas dans l'image d'origine | à éviter sans décision expresse (« aucune reconstruction approximative ») |
| 3. **Conservation provisoire avec légende de raccord** | immédiate ; aucune modification de l'image | ajout à la légende LaTeX, par exemple : « Dans la figure, Σ_P désigne la frontière d'appropriation notée \mathcal F_{𝒫,𝔯} dans le texte. » ; R-G0-04 non levée |

Recommandation indicative : **option 3** pour les deux figures, R-G0-04 restant ouverte jusqu'à régénération depuis des sources retrouvées.

### 18.3 Réserves de figures (état)

| Réserve | Objet | État constaté | Proposition |
|---|---|---|---|
| R-G0-04 | provenance de 9 figures (5 du volume I, 4 du volume II) | inchangé ; aucune source nouvelle | maintenue ouverte ; à documenter avec la légende de raccord si l'option 3 est retenue |
| R-G0-05 | `make_fig_walls_control.py` l. 42 ; PNG non produit par `make_fig_recursive.py` | dépôt connexe (IWS_minimality_package), non modifiable dans G0 | maintenue ; constat seulement |
| R-G0-06 | `planche_I_sillon.tex` sans préambule | inchangé | rendre la source compilable par un document `standalone` enveloppant, hors manuscrit, sur décision ; sinon maintenue |
| R-G0-07 | 8 avertissements hyperref (volume II) | inchangés après L1–L5 | conservée (cosmétique) ; volet « signets » de l'audit transversal |

### 18.4 Audit transversal prévu (après décision sur les figures)

- `check_notations.py` : les 20 motifs **déjà nuls** (constaté à la clôture de L5) ;
- les 10 contrôles manuels du plan ;
- compilation de tous les points d'entrée, dont le point LuaLaTeX (R-G0-24) ;
- inventaire des labels (525 et 21, dont 2 ajoutés en L4) ;
- références non résolues (R-G0-21 : 0 aux compilations de L1–L5) ;
- signets hyperref (R-G0-07) ;
- titres de section portant une macro : `\texorpdfstring` de l'annexe H (L2-E08) ;
- mise à jour de l'état « appliqué » du registre et du catalogue, **seulement sur autorisation explicite**.

### 18.5 Décision de l'auteur (01/12/2026) et application de L6

**Décision.**
- Clôture de L5 actée (`02edfd9`) ; T-1, S5, la précision « ni contrôlabilité ni accessibilité mutuelle » et le script ζ_inf sont validés ; réserves scientifiques maintenues.
- F-III.9 et F-III.10 : option **légende de raccord**, images préservées octet pour octet, aucune retouche ; R-G0-04 maintenue ouverte.
- Constats graphiques consignés séparément, sans réserve artificielle ; aucun effectif modifié ; aucune intervention sur la figure de B5.

**Application** (`lot_L6_redactionnel.yaml`, base `02edfd9`, **2 sites**, livre III) :

| Site | Légende complétée | Indices [CTRL] |
|---|---|---|
| L6-E01 F-III.9 (`fig:t3-frontiere-reponse`) | « Dans la figure, Σ_P désigne la frontière d'appropriation \mathcal F_{𝒫,𝔯} = ∂_Z A_{𝒫,𝔯} de l'Annexe I, pour la sonde de durée T_2 = 80 et la résolution binaire de bassin. » | annexe I, eq. `annexe-I-Sigma` (\mathcal F_{𝒫,𝔯} = ∂_Z A_{𝒫,𝔯}, Z ⊆ ℝ⁴) ; sonde T_2 = 80 et résolution binaire de bassin (annexe H l. 698) ; sections (θ, s), (χ, s), (p, s) de z = (p, χ, θ, s) |
| L6-E02 F-III.10 (`fig:t3-raccord-frontiere`) | « Dans la figure, Σ_P désigne la frontière d'appropriation notée \mathcal F = ∂_{D_r} A à l'Annexe J, la sonde et le protocole extérieur étant fixés. » | annexe J l. 121–128 : \mathcal F = ∂_{D_r} A, sans indice, sonde et protocole fixés ; cellules C et coutures K de l'image conformes |

**Caractère transitoire.** Ces légendes valent jusqu'à une éventuelle régénération des figures depuis leurs sources ; elles ne lèvent pas R-G0-04.

**Contrôles L6 :**
- 2 sites réconciliés, rétro-substitution exacte, étiquettes inchangées ;
- contrôle positif : 2 correspondances, \mathcal F_{𝒫,𝔯} = ∂_Z A_{𝒫,𝔯} : 1, \mathcal F = ∂_{D_r} A : 1 ;
- **figures inchangées depuis `g0-baseline`** (0 fichier modifié), contrôle intégré à `apply_G07.py` (`intacts`).

### 18.6 Provenance : constat nouveau [CTRL] (lecture seule des dépôts connexes)

La recherche de G0.0 se faisait par nom de fichier. Une recherche par **empreinte SHA-256** dans `IWS_1` (`4240233`) et `IWS_minimality_package` (`b1a9738`) établit que **trois figures du volume I sont identiques octet pour octet à des sorties versionnées de `IWS_1`** :

| Figure du volume I | Sortie identique | Générateur présent dans `IWS_1` |
|---|---|---|
| `figure_frontiere_reponse.png` (F-III.9) | `output_theory/fiii9_frontiere.png` | `fiii9_frontiere.py` (`savefig` l. 320 ; titre et légende « F-III.6, D ≥ 15 », l. 299, 317) |
| `figure_raccord_frontiere.png` (F-III.10) | `output_theory/fiii10_raccord.png` | `fiii10_raccord.py` (l. 235) |
| `figure_separabilite_budgets.png` (F-III.3) | `output_theory/fiii3_stabilite.png` | `fiii3_stabilite.py` (l. 224) |

Les 12 autres figures n'ont aucune copie identique dans ces dépôts.

**Conséquences, sans modification :**
- la provenance de F-III.3, F-III.9 et F-III.10 est **établie** : le volet « provenance » de R-G0-04 se réduit à 2 figures du volume I (`figure_trois_seuils.pdf`, `figure_duree_appropriation.pdf`) et aux figures du volume II déjà recensées ;
- une **régénération depuis les sources originales devient possible** pour les trois figures, mais aucun script n'a été exécuté ;
- **R-G0-04 reste ouverte** : la régénération n'est pas faite, elle relèverait du dépôt `IWS_1`, qui est hors G0, et les autres figures restent sans source.

### 18.7 Renvoi « F-III.6 » (figure F-III.9) : destination identifiée, proposition non appliquée

- [CTRL] La destination est **identifiable sans ambiguïté**. Le générateur `fiii9_frontiere.py` construit la série « histoires réelles (F-III.6, D ≥ 15) » à partir de l'expérience W4, « la facilitation de F-III.6 », c'est-à-dire de la **note de travail** `IWS_1/NOTE_FIII6_REGIMES.md` (« Les régimes de résumé », § 2 : « Dans la strate D ≥ 15 (χ ≤ 0,008), la facilitation suit une fonction croissante commune de ‖θ‖ »). D y désigne le **délai d'oubli** (axe D des bisections).
- « F-III.6 » ne renvoie donc **à aucune figure du volume** : c'est la numérotation des notes de travail du Tome III (F-III.0 à F-III.13), dont relèvent aussi les titres internes « F-III.3 », « F-III.9 » et « F-III.10 ».
- **Proposition (non appliquée)**, à ajouter à la légende de F-III.9 sans toucher l'image : « Les points « histoires réelles (F-III.6, D ≥ 15) » proviennent d'une note de travail hors volume ; D y désigne le délai d'oubli. Les titres internes « F-III.x » suivent la numérotation de ces notes. »

### 18.8 Constats graphiques et documentaires (consignés séparément, sans réserve scientifique)

| Id | Constat | Figure(s) | Traitement |
|---|---|---|---|
| G-01 | « chambre(s) » : le volume II réserve « chambre » à une composante connexe d'une classe de mot (l. 873) ; nature des régions comptées non vérifiable sans source | `opacity_recursive_refinement.png`, `opacity_adaptive_refinement.png` | consigné ; générateur candidat (R-G0-05) ; aucune modification |
| G-02 | code LaTeX non rendu dans le titre (« R_0^{(1,2)} », « U4 ») | `reachability_joint_N9.png` | consigné ; provenance inconnue (R-G0-04) |
| G-03 | effectifs de l'image (n = 771 hors fuite k = 1 ; « non séparé (k ≤ 4) ») distincts de ceux du texte (800, 783, 17 ; septième Kairos) | `margin_first_crossing_N9.png` (figure de B5) | consigné ; **aucun effectif modifié** sans provenance expérimentale ; aucune intervention sur la figure |
| G-04 | renvoi interne à « F-III.6 » et numérotation interne « F-III.x » | F-III.3, F-III.9, F-III.10 | destination identifiée (§ 18.7) ; proposition soumise |
| G-05 | textes sans accents (« frontiere », « separe », « reorganisation », « mnesique ») | F-III.3, F-III.9, F-III.10, figures du volume II | consigné ; défaut graphique, non scientifique |

R-G0-04 à R-G0-07 sont maintenues.

### 18.9 Usages descriptifs résiduels de ∂A dans l'annexe H (documentés, sans structure attribuée)

[CTRL] Après T-1, ∂A_{𝒫,𝔯} (frontière dans l'espace des contenus \mathcal C) reste employé hors du corollaire :
- l. 296–301 : « Sa frontière ∂A_{𝒫,𝔯} peut posséder plusieurs composantes » ;
- l. 466–467 : « plusieurs composantes de la frontière de A_{𝒫,𝔯} » ;
- l. 560 : « la frontière de l'ensemble A_{𝒫,𝔯} » ;
- l. 816 : synthèse « S_𝒜^{-1}(∂A_{𝒫,𝔯}) pour localiser les bascules générales » ;
- table de notation : « frontière de commutation sur l'espace des contenus ».

[CONSTAT] Ces emplois sont **descriptifs** : aucun énoncé ne s'en sert de manière démonstrative depuis T-1, et aucune topologie n'est attribuée à \mathcal C. La synthèse de la l. 816 n'emploie plus la forme du corollaire (∂_Λ \mathcal Q^{-1}(1)). Son alignement relève d'un report éditorial (§ 19.4), non appliqué.

## 19. Audit transversal de G0.7 et bilan (01/12/2026 ; validé, actualisé au § 20)

Script reproductible : `audits/G0/G0_07_controls/audit_G07.py` (fiches, collisions, macros, intégrité des figures), exécuté par un test.

### 19.1 Sites des lots L1–L6 [CTRL]

| Lot | Base (référence intermédiaire) | Sites | Substitutions | Rédactionnels | Contrôle sur l'état de clôture |
|---|---|---|---|---|---|
| L1 | `6a637c8` | 317 | 300 | 17 | conforme (`c163919`) |
| L2 | `c163919` | 312 | 302 | 10 | conforme (`ee610fc`) |
| L3 | `ee610fc` | 80 | 76 | 4 | conforme (`86589f0`) |
| L4 | `86589f0` | 46 | 14 | 32 | conforme (`e9cd7a7`) |
| L5 | `e9cd7a7` | 22 | 0 | 22 | conforme (`02edfd9`) |
| L6 | `02edfd9` | 2 | 0 | 2 | conforme (arbre de travail) |
| **Total** | | **779** | **692** | **87** | |

Chaque lot : texte hors sites identique à sa base, rétro-substitution par site exacte, variations de lignes et étiquettes conformes aux déclarations.

### 19.2 Collisions (65) [CTRL]

- **29 « à appliquer en G0.7 » : toutes appliquées.** Chacune a au moins une de ses décisions dans les sites d'un lot :
  - C1 → L1, L2 ; S3 → L1 ; S4, D-A1, D-A1-COMPL → L5 ; C2 → L1 ;
  - C4 → L1, L4 ; B1 → L4 ; C7 → L2, L6 ; C8–C10 → L2 ; C9 → L3 ; D-A3 → L2 ; D-A4 → L1 ;
  - C5, B9 → L4 ; C6 → L1 ; D-B1 → L2 ; D-B2 → L3 ; B5 → L4 ; D-A2 → L3 ;
  - D-C → L2 (\mathcal A_1), L3 (\widehat R, \mathfrak G_N) ; D-B4 → L3 ; S7 → L5 ; B3 → L4 ; S5, B2 → L4, L5.
- **36 documentaires** (conservations et dérogations, sans intervention manuscrite). Les dérogations motivées sont au nombre de 3 : COL-PHI-01 (Φ-1), COL-K-01 (k), COL-R-01 (r), conservées.
- **10 difficultés documentées, non résolues**, maintenues :

  | Collision | Difficulté | État après G0.7 |
  |---|---|---|
  | COL-SSTRUCT-01 | hypothèse topologique de l'annexe H | **corollaire corrigé par T-1** ; usages descriptifs résiduels de ∂A (§ 18.9) |
  | COL-RESP-03 | R-G0-23 | ouverte |
  | COL-EQ-01 | rapport H-EXEC / égalité des domaines | ouverte (X028, X029) |
  | COL-DEPTH-01 | R-G0-18 | ouverte |
  | COL-CHI-01 | χ R2 ↔ χ H–K candidate | ouverte (R-G0-19) |
  | COL-S-01 | correspondance des mémoires candidate | ouverte (R-G0-19) |
  | COL-THETA-01 | identité θ (D–F) ↔ θ_D (C) conditionnelle | ouverte |
  | COL-SYN-08 | R-G0-16 | ouverte |
  | COL-HYB-01 | R-G0-15, R-G0-22 | ouverte |
  | COL-SUPP-01 | R-G0-20 | ouverte |

### 19.3 Contrôles globaux [CTRL]

| Contrôle | Résultat |
|---|---|
| Vingt motifs historiques | **0 occurrence** dans leurs portées (`check_notations.py`, état courant) ; inventaire de référence `--ref 6a637c8` : 20 / 20 |
| Notations cibles (macros G0.6, volume I) | `\IWSRes` 408 ; `\IWSRespMap` 81 ; `\IWSProbe` 59 ; `\IWSFront` 36 ; `\IWSProbeDom` 28 ; `\IWSDiag` 18 ; `\IWSMem` 6 ; `\IWSGlobResp` 5 ; `\IWSContents` 4 ; `\IWSObs` 3 ; `\IWSResp` 2 ; macros de famille non employées (écritures existantes conservées) : `\IWSReal`, `\IWSClass`, `\IWSEquiv`, `\IWSSepDepth`, `\IWSSepDist` |
| Lots clos | L1 à L5 conformes sur leur état de clôture ; L6 conforme |
| Volume I | codes 0 0 0 0 ; 308 pages ; 0 erreur ; 0 référence, citation ou label multiple non résolu ; 0 « Rerun » ; 0 fichier manquant ; 2 / 7 débordements (comme G0.0) ; 0 avertissement ; **525 labels, numéros identiques à G0.0** (155 changent de page, 0 entre L5 et L6) |
| Volume II | codes 0 0 0 ; 42 pages (41 en G0.0 ; + 1 depuis L1) ; 0 erreur ; 0 référence ou citation non résolue ; 0 / 0 débordement ; 8 avertissements hyperref (R-G0-07, inchangés) ; **19 labels historiques, numéros identiques à G0.0**, + 2 étiquettes de section (L4) ; 18 changent de page |
| Figures | 15 / 15 : empreinte égale au manifeste G0.0 ; 0 fichier modifié depuis `g0-baseline` |
| Référentiel et macros | `render_registry.py --check` (dont la copie `Volume_I/iws-notations.sty`) ; `check_macros_latex.py` (trois moteurs) : conformes |
| Non-régression | `consolidate_G05e.py --check`, `build_crosswalk.py`, `build_collisions.py` (dérivés G0.4 non réécrits), `check_regression.py` (0 différence) : conformes ; **99 tests** passent |
| Références figées | `g0-baseline` = `c74fa04` ; `reference_305`, `reference_E`, `reference_F` : un seul commit chacune (création), aucune modification |
| Dépôts | Lean, preuves compagnons, `iws-lean`, `IWS_minimality_package`, `IWS_1` : non modifiés (lecture seule pour § 18.6–18.7) |
| Réserves | R-G0-04 à R-G0-07, R-G0-15 à R-G0-24 dans leurs statuts ; A-G02-15 ouverte, non appliquée |

### 19.4 Reports nécessaires au référentiel final (identifiés, non appliqués)

**Registre, référentiel canonique et NOTATIONS** (générés ; mise à jour de l'état « appliqué » sur autorisation explicite) :

| Origine | Report | Fichiers |
|---|---|---|
| T-1 | objets nouveaux du cadre aligné de l'annexe H : Λ (domaine scalaire des contenus alignés), « point de bascule » (défini), abréviation \mathcal Q_{𝒫,𝔯}(s) ; typage S_𝒜 : I → Λ, f = \mathcal Q ∘ S_𝒜 ; énoncé du corollaire restreint aux lectures binaires | `registry.yaml` (I.H.*), `canonical.yaml`, `NOTATIONS.md` |
| T-1 | alignement éditorial de la synthèse de l'annexe H l. 816 (S_𝒜^{-1}(∂A_{𝒫,𝔯}) → forme du corollaire) ; statut descriptif de ∂A (§ 18.9) | manuscrit (proposition à soumettre) ; registre |
| S5 | `II.EFF.REACH`, `II.EFF.SUPPORT` : définitions désormais dans le manuscrit (quantification existentielle, \mathcal B ∩ \Madm_x, G_1 seulement) ; objet \Reach^{flow} défini (0 entrée au registre) | `registry.yaml`, `canonical.yaml` |
| S4, D-A1 | `I.K.CLASS_RESPONSE` : désignation « application globale de réponse », définition déplacée vers l'annexe G, codomaine (\mathcal Y_𝔯)^𝔅 | registre, canonique |
| A-G02-16 | \zeta_{\min} → \zeta_{\inf} (1 entrée au registre, 1 au canonique, 1 dans NOTATIONS) | registre, canonique, NOTATIONS |
| C4, C5, B1, B9 | désignations « présentation état–loi », « non-commutativité des Kairos » (2 entrées « historicité structurelle » au registre), fibres complète / admissible au flot, « historicité structurelle ordinale » | registre |
| tous lots | catalogue : `etat_G05e.intervention` « à appliquer en G0.7 » → appliquée, pour les 29 collisions | `collisions.yaml` (dérivés à régénérer ; `reference_F` intacte) |
| L2–L4 | anomalies appliquées mais encore marquées « à appliquer ; non corrigée » : **A-G02-01** (B1), **A-G02-03** (D-C, Ap-1), **A-G02-07** (B3), **A-G02-09** (D-B4), **A-G02-11** (Rb-1), **A-G02-12** (\mathfrak G_N) | `RESERVES.md` |
| L6 | R-G0-04 : provenance établie pour F-III.3, F-III.9, F-III.10 (§ 18.6) ; réserve maintenue ouverte | `RESERVES.md`, `STATUS.md` |

**Reports sémantiques** (questions ouvertes, sans action G0.7) : R-G0-20 (bords gauches, S5), R-G0-23 (triplet, D-A1), R-G0-17 ((P4), S4), R-G0-16 (S7), A-G02-15 (m₂), structure topologique de \mathcal C (annexe H, non posée).

### 19.5 Commit envisagé (après validation)

- `Volume_I/IWS_PART_III.tex` (L6) ;
- `notations/G07/lot_L6*.yaml` ;
- `apply_G07.py`, `tests/test_G07.py` ;
- `audits/G0/G0_07_controls/audit_G07.py` ;
- `G0_07_application_plan.md` (§§ 18–19), `STATUS.md`.

Aucune sortie de compilation.

## 20. Clôture de L6 et de G0.7 (01/12/2026)

### 20.1 Décisions de l'auteur

- **L6 :**
  - les deux légendes de raccord de F-III.9 et F-III.10 sont validées, avec leurs indices ;
  - les 15 fichiers graphiques sont préservés octet pour octet ;
  - les légendes restent transitoires ;
  - les constats G-01 à G-05 sont validés, sans correction des images ni des effectifs.
- **Provenance :** R-G0-04 actualisée (§ 20.3), sans exécution des générateurs ni régénération ; la réserve reste ouverte.
- **F-III.6 :** complément documentaire de la légende de F-III.9 autorisé.
- **Statuts :** les six anomalies A-G02-01, 03, 07, 09, 11, 12 et les 29 collisions sont actualisées. Aucun statut scientifique n'est modifié sur le seul fondement de l'application éditoriale.
- **Reports au référentiel (§ 19.4) :**
  - validés ;
  - contrôle éditorial de la synthèse de l'annexe H l. 816 ajouté pour **G0.9** (compatibilité avec la portée conditionnelle de T-1) ;
  - emplois descriptifs de ∂A conservés sans topologie générale ;
  - reconstruction du référentiel canonique non engagée.

### 20.2 Complément F-III.6 (L6-E03)

Légende de F-III.9, après la description des coupes :

> « Les points marqués *histoires reelles (F-III.6, D ≥ 15)* proviennent de la note de travail `NOTE_FIII6_REGIMES.md` du dépôt `IWS_1`, et non d'une figure du volume ; D y désigne le délai d'oubli. »

L'inscription de l'image est reprise exactement, sans accent comme dans l'image. **Fiche L6 : 3 sites** (E01, E02 : légendes de raccord ; E03 : complément documentaire). G0.7 compte au total **780 sites**.

### 20.3 R-G0-04 actualisée (`STATUS.md`)

- **Provenance retrouvée** par identité d'empreinte avec des sorties versionnées de `IWS_1` (HEAD `4240233`) :

  | Figure | Sortie | SHA-256 | Générateur | Commit |
  |---|---|---|---|---|
  | F-III.3 `figure_separabilite_budgets.png` | `output_theory/fiii3_stabilite.png` | `a112cd8b56dbbf7a0471d464400711691c8c4c50ce5e9497b105ff125a2b5041` | `fiii3_stabilite.py` (`savefig` l. 224) | `9944ea8` |
  | F-III.9 `figure_frontiere_reponse.png` | `output_theory/fiii9_frontiere.png` | `c22285ab19c8edd5bc8625d55e0609777a6a35bd50e966c1a7a5accc91920a85` | `fiii9_frontiere.py` (l. 320) | `1f11408` |
  | F-III.10 `figure_raccord_frontiere.png` | `output_theory/fiii10_raccord.png` | `a24918f3ce4defa22a9e5be392f0437edd4b54a2fc4c1f26eaec45c29e4e27eb` | `fiii10_raccord.py` (l. 235) | `652e37f` |

- **Reproductibilité non vérifiée :** générateurs non exécutés ; aucune régénération en G0.7.
- **Restent sans source :** `figure_trois_seuils.pdf`, `figure_duree_appropriation.pdf`, `reachability_joint_N9.png`, `margin_first_crossing_N9.png` ; 4 figures du volume II n'ont que des générateurs candidats.
- **R-G0-04 reste ouverte.**

### 20.4 Statuts actualisés

**Anomalies** (`RESERVES.md`, colonne Statut ; diagnostics historiques conservés en tête de cellule) :

| Anomalie | Mention ajoutée | Lot, clôture |
|---|---|---|
| A-G02-01 | appliquée (B1) | L4, `e9cd7a7` |
| A-G02-03 | appliquée (D-C, Ap-1) | L2, `ee610fc` |
| A-G02-07 | volet éditorial appliqué (B3) ; **volet catégorique ouvert** (R-G0-22, R-G0-15) | L4, `e9cd7a7` |
| A-G02-09 | corrigée (D-B4, 12 occurrences) | L3, `86589f0` |
| A-G02-11 | corrigée (Rb-1) | L3, `86589f0` |
| A-G02-12 | corrigée (\mathfrak G_N) | L3, `86589f0` |

Contrôles associés : `apply_G07.py --controler` sur l'état de clôture du lot ; `audit_G07.py`.

**Collisions :** nouveau champ `etat_G07` dans `notations/collisions.yaml`, généré et contrôlé par `notations/scripts/etat_G07.py` (`--apply` / `--check`, testé) à partir des fiches de lot.
- **29** collisions : « appliquée en G0.7 », avec les lots, leurs commits de clôture et les décisions ;
- **36** : « documentaire ».
- `difficulte_scientifique` : « inchangée (voir etat_G05e) ». Les **10 difficultés documentées** sont maintenues.
- Le champ historique `etat_G05e` et `reference_F` ne sont pas modifiés. `build_collisions.py` et `consolidate_G05e.py --check` restent conformes et ne réécrivent aucun fichier dérivé.

### 20.5 Contrôles de clôture [CTRL]

| Contrôle | Résultat |
|---|---|
| `audit_G07.py` | conforme : 780 sites (L1 317, L2 312, L3 80, L4 46, L5 22, L6 3) ; 29 / 29 collisions appliquées ; 15 / 15 empreintes ; 0 figure modifiée depuis `g0-baseline` |
| Lots clos | L1 à L5 conformes sur leur état de clôture ; L6 conforme |
| Vingt motifs | 0 occurrence ; inventaire de référence 20 / 20 |
| Volume I | codes 0 0 0 0 ; 308 pages ; 0 erreur, 0 référence ou citation non définie, 0 label multiple ; overfull 2, underfull **8** ; 0 avertissement ; **525 labels, numéros identiques à G0.0** |
| Volume II | codes 0 0 0 ; 42 pages ; 0 erreur ; 0 / 0 débordement ; 8 avertissements hyperref (R-G0-07) ; **19 labels historiques, numéros identiques à G0.0**, + `sec:granularites-execution`, `sec:morphismes-dynamiques` |
| Tests | **100** tests |
| Non-régression | `render_registry --check`, `consolidate_G05e --check`, `build_crosswalk`, `build_collisions`, `check_regression` (0 différence), `check_macros_latex`, `etat_G07 --check` : conformes |
| Références figées | `g0-baseline` = `c74fa04` ; `reference_305`, `reference_E`, `reference_F` : un commit chacune, aucune modification |
| Dépôts connexes | `iws-lean` `e9fb1a6`, `IWS_minimality_package` `b1a9738`, `IWS_1` `4240233` : propres, non modifiés |

[CONSTAT] Le débordement supplémentaire (underfull 7 → 8) est un « Underfull \vbox … while \output is active », c'est-à-dire un effet de page dû à l'allongement de la légende de F-III.9 par E03. Il est cosmétique et n'a pas été compensé.

### 20.6 Clôture

**G0.7 est clôturée.** Lots L0 à L6 appliqués ; 780 sites ; décisions G0.5 appliquées dans leurs portées ; difficultés scientifiques et réserves maintenues.

**Reports :**
- vers **G0.8** : raccord documentaire avec Lean ;
- vers **G0.9** : contrôle éditorial de l'annexe H l. 816 ;
- vers le **référentiel final** : § 19.4.
