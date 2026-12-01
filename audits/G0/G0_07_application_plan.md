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
