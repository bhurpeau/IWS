# CS3 — Intégration des enrichissements retenus (volume I, version française)

Branche `consolidation/cs`. Base : `f197838` (fin de CS2, validée). État : **validé** (« IWS — Validation de CS3 et ouverture de CS5 »), après vérifications complémentaires et arbitrages A-CS-25 à A-CS-27 (sections 6 à 8).

## 1. Périmètre

Ont été intégrés **seulement** les enrichissements retenus par `CS0_enrichissements.md` et par les arbitrages A-CS-06 et A-CS-10. Les autres résultats Lean n'ont pas été intégrés automatiquement : ils restent des résultats Lean sans proposition dans le manuscrit (A-CS-08).

Chaque énoncé intégré respecte quatre règles :
- il reprend les hypothèses exactes de la déclaration Lean, sans hypothèse ajoutée ni conclusion renforcée ;
- il est accompagné d'une preuve lisible, ou d'un renvoi quand la preuve existe déjà ailleurs ;
- il comporte un paragraphe *Portée* ou *Limites* ;
- il est placé dans la destination validée.

Aucun nom de déclaration Lean n'apparaît dans le manuscrit. Aucune notation nouvelle n'a été introduite : les symboles provisoires Ψ_g, Z_∞(g), [X]^{anc}, 𝔓 et φ^u_t ont été remplacés par des formulations ou par des notations déjà enregistrées (Φ_e). Le registre reste à 307 objets.

Le tableau détaillé (enrichissement → destination → modification → journal → déclarations Lean) est dans `CS3_enrichissements.csv` (24 lignes).

## 2. Résultats intégrés, par lot

| Lot | Énoncés nouveaux | Mentions et témoins | Limites déclarées |
|---|---|---|---|
| CS3-B | `prop:B-temoin-non-vacuite` (témoin λ = 0, section `annexe-energie-non-vacuite`) | statut algébrique de (S) : (S) ⇔ ε admissible (E-B-S) ; forme en ε (E-B-ε) | l'occurrence effective de sauts n'est pas établie ; rien n'est conclu pour λ = 2 |
| CS3-D | `prop:D-solutions-forcees` (existence et unicité sous forçage constant, composition algébrique de Φ_e) | — | ni continuité de Φ_e en l'état, ni continuité conjointe, ni inversibilité ; borne dépendant de l'horizon |
| CS3-E | `prop:E-transport-dynamique-R1`, `prop:E-gK-premiers-passages`, `prop:E-existence-cycle-R2`, `prop:E-determinant-monodromie`, `prop:E-decroissance-monodromie` ; livre II : `prop:t2-existence-cycle` | trois caractérisations de g_K ; identité de bilan ; critère de Schur–Jury ; multiplicateurs critiques ±1 ; phrases dans le livre II (transport R1, det/Jury, g_K) | existence seulement, sans unicité ni attractivité ; det M < 1 n'établit pas la stabilité ; rien au seuil critique ; ni bifurcation, ni saltation, ni franchissement spectral, ni monotonie, ni appropriation, ni ordre analytique |
| CS3-G | `prop:G-ancree-maximalite` (E1, E3, E6, E4) | E2, E5 ; G6 (antitonie de ℓ) ; exemple B7 du bassin ; ligne du tableau de portée | aucun opérateur de congruence nouveau ; les trois relations restent distinctes ; l'origine n'est pas qualifiée d'attracteur |
| CS3-HK | `prop:H-compression-structurelle` (compression sans linéarité) | phrase dans le livre III ; B-H1, B-H2 ; I6(b) ; témoins : invariance sans suffisance (I), activités 1[x ≥ 1] et 1[x ≤ 0] (I), couture sans transition κ = 1[y ≥ 0] (J) | hypothèse historique de linéarité conservée ; compression exacte distincte de l'extinction approchée (« ne dit rien sous extinction approchée ») ; K3, OI-K1, OI-K2 et R-G0-17 restent ouverts |
| CS3-L | `prop:L-jauges-filtration` (jauges admissibles, quotient métrique, filtration, profondeurs nulle et infinie ; jauge à saut sans continuité) | monotonie en coût ; budgets non emboîtés ; critère d'équivalence déclaré | ni géométrie intrinsèque, ni structure stratifiée, ni objet arborescent nouveau |

Nouveaux énoncés : 11 propositions, toutes [PROP]. Table des énoncés : 11 lignes ajoutées ; le renvoi `def:t2-appropriation` passe de « Ann. D.3 » à « Ann. D.4 », par renumérotation.

**Énoncés existants :** aucun énoncé, aucune définition, aucune hypothèse et aucune conclusion existants n'ont été modifiés. Deux textes ont été remplacés, comme prévu :
- la « Note de portée provisoire » de E (CS2), par `prop:E-gK-premiers-passages`, selon A-CS-20 ;
- la phrase « elle n'y développe pas la divergence des instants », devenue fausse après CS0-042.

## 3. Fichiers modifiés

Les fichiers modifiés sont tous sous `Volume_I/` :
- `IWS_PART_II.tex` et `IWS_PART_III.tex` ;
- les annexes `IWS_ANNEXE_{B,D,E,G,H,I,J,L}.tex` ;
- `TABLE_ENONCES.tex`.

Fichiers créés :
- `audits/CS/CS3/scripts/journal_cs3.py` ;
- `audits/CS/CS3/scripts/ctrl_cs3.py` ;
- `audits/CS/CS3/scripts/correspondance_cs3.py` ;
- `audits/CS/CS3/CS3_enrichissements.csv` ;
- `audits/CS/CS3/CS3_correspondance_numeros.csv` (A-CS-27) ;
- ce rapport.

Le journal `audits/CS/JOURNAL_FR.csv` reçoit 34 lignes CS3 (base `f197838`, 35 clés META, 11 fichiers). Les lignes antérieures restent identiques à la sauvegarde d'avant CS3. Chaque ligne indique le site anglais à traduire en CS7.

## 4. Contrôles

- **Compilation** (FR, pdflatex + bibtex) : 330 pages, 0 erreur, 0 référence indéfinie, 0 overfull, 14 underfull. CS2 en avait 12 ; voir l'anomalie A4. État final de CS3 : sha256 du PDF `9caebc56…e9ed`. Ce condensat identifie la compilation de contrôle ; le PDF n'est pas versionné.
- **Notations :**
  - `check_notations` : conforme ;
  - `render_registry --check` : OK, 307 objets ;
  - `check_macros_latex` : conforme.

  `check_notations` et `render_registry` ont été exécutés avec l'interpréteur de l'environnement `python-yq`, parce que l'interpréteur par défaut, mis à jour (3.15), n'a plus PyYAML. Les scripts n'ont pas été modifiés.
- **`ctrl_cs3.py`** : conforme.
  - C0 intégrité : `_EN_`, G0, CS1 et CS2 inchangés ; aucun tag sur la base ; iws-lean au HEAD `19ce946` avec seulement `lakefile.toml` modifié.
  - C1 : 16 formes remplacées ou proscrites, absentes ; 32 motifs de noms Lean, absents.
  - C2 : 35 clés sur 35.
  - C3 : 28 statuts contrôlés.
  - C4 : 541 labels, 0 renvoi non résolu ; 15 labels nouveaux, exactement ceux attendus ; 16 labels français absents de l'anglais (les 15 de CS3 et 1 de CS1).
  - C5 : six questions ouvertes de E présentes ; 16 phrases de limite présentes, dont 5 issues des vérifications de la section 7 ; « obligation ouverte » : 4 occurrences, comme à la fin de CS2.
  - C6 : `ctrl_cs2` et `ctrl_cs1` exécutés sans modification ; leurs échecs sont tous classés comme attendus (voir A3 et A5), sans autre écart.
  - C7 : suite G0, mêmes 10 échecs qu'en CS2 ; persistance et sites finaux identiques ; archives G0 intactes après exécution.

  Ces contrôles portent sur le texte : ils ne remplacent pas une relecture scientifique.
- **Lean :** non modifié et non recompilé. Aucune déclaration nouvelle n'est invoquée : les déclarations citées existent au HEAD `19ce946`, déjà certifié et audité (`#print axioms` : propext, Classical.choice, Quot.sound).

## 5. Difficultés mathématiques

Aucune obligation ouverte n'a été résolue ou contournée. Pendant la rédaction, trois hypothèses ont été alignées sur Lean :
- cas « cycle » de l'identité exacte du déterminant : `r_χ ≥ 0` ;
- monotonie stricte de m dans le transport R1 : `λ > 0`, qui découle des hypothèses `1 < ζ(1+λ)` et `ζ < 1` ;
- phrase R1 du livre II : les hypothèses et la condition `ρ/(ηw) > g_c^0` sont maintenant explicites.

Aucune insuffisance du manuscrit n'a été découverte au-delà des anomalies ci-dessous.

## 6. Arbitrages et anomalies (état validé)

| Réf. | Objet | Décision |
|---|---|---|
| A-CS-25 (ex-A1) | E-B-comb (CS0-016) | Pas de mention supplémentaire. CS0-016 est classé « déjà couvert par la démonstration existante de B » ; le facteur combinatoire n'est pas dupliqué. |
| A-CS-26 (ex-A2) | Exemple B7 | Placement validé dans la section sur l'équivalence de G. La lecture du bassin, la lecture de la trace, l'ensemble de référence et l'attracteur restent distincts ; le texte n'emploie pas « attracteur » pour l'origine. |
| A-CS-27 (ex-A5) | Renumérotation | Validée. Aucun rapport historique Lean n'est modifié. La correspondance est établie à partir des sources compilées (section 8). Un contrôle analogue pour tout le volume I est prévu en CS6. |
| A3 | ctrl_cs2, C2 | Validée comme écart attendu : CS2-E-E30 est remplacé par A-CS-20. |
| A4 | +2 boîtes underfull | Validée ; renvoyée à la mise en page éditoriale. |
| A6 | Lot K inchangé | Validée. |
| A7 | Limites de D | Validée : « la durée de l'épisode et l'état » remplace « (t,z) ». |

**Écarts attendus des contrôles historiques** (scripts et archives inchangés) :
- `ctrl_cs2` C2 : CS2-E-E30 absent (A-CS-20) ;
- `ctrl_cs2` C4 et `ctrl_cs1` C4 : les 15 labels CS3 ;
- suite G0 : les mêmes 10 échecs qu'en CS2.

`ctrl_cs3` exécute ces scripts sans les modifier, vérifie que leurs écarts sont exactement ceux-là, et échoue s'il en apparaît un autre.

## 7. Vérifications scientifiques complémentaires (validation CS3)

Elles ont été faites par relecture du manuscrit et confrontation aux énoncés Lean au HEAD `19ce946`, sans nouvelle démonstration Lean. Trois précisions ont été ajoutées au manuscrit ; elles sont journalisées dans les lignes CS3 existantes et contrôlées par `ctrl_cs3` (C5).

| Point | Constat | Action |
|---|---|---|
| Témoin B | Portée limitée à λ = 0, B = 0 et trace initiale nulle ; « Rien n'est conclu pour λ = 2, ni pour un forçage B > 0 ». La ligne de la table le dit aussi. | aucune |
| D : composition | Le texte établissait la fusion de deux épisodes de même intensité, sans la distinguer explicitement de Φ_H = Φ_{e_n}∘…∘Φ_{e_1}. | **phrase ajoutée** : propriété du flot à intensité constante, distincte de la composition chronologique, qui est une définition ; pas de fusion d'intensités différentes ni de permutation |
| Hopf R1 (A-CS-10) | Présent : paragraphe « Transport spectral de la condition de Hopf » (structure triangulaire, mode de perméabilité −a_R < 0, condition spectrale seule ; aucune bifurcation, orbite ni stabilité d'orbite). | aucune |
| Trois caractérisations de g_K | Conformes à Lean : (1) tout g réel (`Theta_lt_pInf_iff`) ; (2) existence pour g > g_K et tout χ₀, absence pour g ≤ g_K et χ₀ ≤ χ∞, depuis p₀ < Θ ; répétition sous 0 ≤ r_P < 1, r_χ ∈ [0,1], χ₀ ∈ [0,χ∞] (`exists_eventSequence`) ; (3) g ≥ 0, r_χ ∈ [0,1], r_P < 1 (`exists_isCycle_iff`). | aucune |
| Identité exacte du déterminant | Lean : β > 0, Δ > 0, κ_Q χ⁻ ≥ 0 ; sur un cycle : r_χ ≥ 0, κ_Q ≥ 0, g ≥ 0, c = √2. Le manuscrit place γ₀ > 0, γ₁ ≥ 0 et 0 ≤ r_V ≤ 1 en tête de la proposition ; elles ne sont pas nécessaires à la formule ni à l'identité. | **précision ajoutée** dans la Portée : ces hypothèses ne servent qu'à la borne det M < 1 et aux points 3 et 4. Énoncé inchangé. |
| Pré-saut / post-saut | y_k(s) = Φ(s)M^k y₀ ; s = 0 donne l'état post-saut en kΔ, s = Δ l'état pré-saut en (k+1)Δ ; mêmes C et ω (`exists_decay`, `decay_of_jumps`). | aucune |
| Instabilité | Le point 2 donne des états post-saut non bornés pour le modèle linéaire (`exists_unbounded`). | **phrase ajoutée** : instabilité du seul modèle linéaire ; aucune instabilité non linéaire n'en est déduite |
| Multiplicateurs ±1 | Caractérisation ponctuelle d'une monodromie donnée ; la Portée exclut le signe, le franchissement et la bifurcation. | aucune |
| Maximalité ancrée | (i) : toute relation contenue dans ∼ et compatible avec l'action des histoires est contenue dans ∼^anc, qui est donc la plus grande congruence contenue dans ∼ (`le_anchoredEquivAll_of_congruence`). | aucune |
| Compression sans linéarité | Les quatre hypothèses structurelles — (E1), extinction exacte des deux états, même contenu, (E3) sur la classe déclarée de sondes — et la compatibilité au suffixe pour la lecture ancrée correspondent exactement à `terminal_compression` et `anchored_compression`. | aucune |
| Ultramétrique L | (i) disait déjà « pseudo-ultramétrique sur 𝔛 ». | **phrase ajoutée** : sur les états, seulement une pseudo-ultramétrique ; ultramétrique sur le quotient d'observation |

Aucun énoncé, aucune hypothèse et aucune conclusion n'ont été modifiés.

## 8. Correspondance des références numérotées (A-CS-27)

`scripts/correspondance_cs3.py` compare, label par label, les numéros imprimés dans les `.aux` de deux compilations : `git archive f197838 Volume_I` (319 p.) et l'état CS3 (330 p.). Même chaîne de compilation, sans `_EN_`. Résultat : `CS3_correspondance_numeros.csv`.

- **Bilan :** 541 labels, dont 493 inchangés, 33 renumérotés et 15 nouveaux ; aucun label disparu.
- **Le décalage n'est pas uniforme :**
  - E : `prop:E-trace-moyenne-R2` E.2 → E.5, et sous-sections E.8.12–16 → E.8.13–17 ;
  - D : `def:D-appropriation` D.3 → D.4, et sections D.17–27 → D.18–28 ;
  - G : `prop:G-c-independance-quotient` G.3 → G.4, `prop:G-monotonie-observabilite` G.4 → G.5 ;
  - H : `cor:H-localisation-bascules` H.5 → H.6, `prop:H-extinction-approchee` H.6 → H.7 ;
  - L : `cor:L-invariance-rebapteme` L.5 → L.6, et sections L.6–14 → L.7–15 ;
  - B : section `annexe-energie-limites` B.13 → B.14.
- **Numéros codés en dur :** ce sont les 7 « Ann. X.n » de la table et sa colonne des dépendances. Chacun a été résolu dans les deux numérotations. Aucun numéro antérieur ne désigne autre chose après CS3. Les numéros posés en CS3 (D.4, E.3, E.5, E.6, G.1–G.2, H.1, L.2 + L.4, B.1) désignent les énoncés voulus.
- **Point pour CS6 :** les compteurs de section, d'équation et d'énoncé partagent la même forme X.n. Ainsi « D.4 » désigne à la fois `annexe-resistance-gc` et `def:D-appropriation`. Un numéro codé en dur est donc ambigu par construction ; il faudrait des `\ref`, ou un contrôle sur tout le volume.
- **Rapports historiques Lean :** non modifiés. Leurs citations d'avant CS3 se lisent avec la colonne `numero_fin_CS2`.

## 9. Environnement des contrôles

- `check_notations.py` et `render_registry.py` importent PyYAML. L'interpréteur par défaut `python3` (Homebrew 3.15.2) n'a pas PyYAML. Ils ont été exécutés avec `/opt/homebrew/Cellar/python-yq/4.4.5/libexec/bin/python3` (Python 3.15.2, PyYAML 6.0.3).
- Ils ont été réexécutés, avec le même résultat (conforme ; OK, 307 objets), avec `.venv-g0/bin/python` : l'environnement du chantier G0, non versionné (`.gitignore`), en Python 3.15.2 avec PyYAML 6.0.2.
- C'est une solution ponctuelle, acceptée comme telle ; ce n'est pas une dépendance d'IWS. Aucun des deux environnements n'est déclaré comme dépendance du dépôt. La stabilisation de l'environnement Python des contrôles courants est reportée à CS6.
- Les autres scripts (`ctrl_cs1`–`ctrl_cs3`, `journal_cs3`, `correspondance_cs3`, `check_macros_latex`) n'utilisent que la bibliothèque standard et s'exécutent avec `python3 -I`.

## 10. Exclusions respectées

- Lean, `main`, les tags historiques, les archives G0 et CS1 et la version anglaise sont inchangés ; le diff local de `lakefile.toml` est préservé.
- Aucune simulation n'a été lancée et aucune obligation ouverte n'a été résolue.
- Le volume II et les réserves de recherche n'ont pas été ouverts.

## 11. Prochain objectif

Commits : CS3 `6edb895` (« CS3 : intégration des enrichissements retenus (volume I, français) ») ; commit documentaire ultérieur, qui fixe `CIBLE` = `COMMIT_FR` = `6edb89527e0ded4ee23185f5fb98d1c0b87ce7c4` dans `journal_cs3.py` et renseigne `commit_FR` des 34 lignes CS3, sans modifier aucun autre champ. Après ce commit, `ctrl_cs3.py` reste conforme dans l'état commité. Ouverture de CS5 (articulation entre résultats analytiques et numériques), soumise à validation avant commit ; CS4 ensuite, sur validation.
