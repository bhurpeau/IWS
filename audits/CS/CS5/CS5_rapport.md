# CS5 — Articulation entre résultats analytiques et résultats numériques (volume I, version française)

Branche `consolidation/cs`. Base : `96cbbaf` (fin de CS3, validée et commitée). État : **clos** — CS5, CS5a et CS5b validés ; arbitrages A-CS-28 à A-CS-31 appliqués (section 9) ; commit autorisé après conformité des vérifications (« Validation de CS5b, clôture de CS5 et ouverture de CS4 », § 7).

**Trois catégories de résultats sont distinguées dans tout le dossier** : (i) résultats historiques **reproduits** (réexécution à l'identique du script de `IWS_2@a39c2d2` : g_F = 0,0763, g_F^qs = 0,0760, périodes simulées, table θ̄) ; (ii) **recalculs de validation P4** (protocole de référence adopté : g_F ≃ 0,0753, franchissement sur grille, g_F^qs sous P4, Δ(g_F)) ; (iii) résultats **encore non vérifiables** (g_app^{R2}, borne g_H^{R2}, g_ign, bandes, déficits de (S), données brutes T*). Les sections 1 à 8 décrivent l'état avant arbitrage et sont conservées ; la section 9 décrit la clôture.

## 1. Périmètre et méthode

CS5 met en regard les résultats numériques recensés par `CS0_numerique.md` (et par les entrées CS0 reportées par CS2 : PD-E-Δ, PD-E-𝓜, PR-E-gF, PR-E-stab, PR-E-hier, O-E-franch, O-E-ordre, HP-E-22) avec :
- les résultats analytiques désormais établis (CS1 à CS3) ;
- les sources de calcul disponibles ;
- les formulations du manuscrit.

Ce n'est pas une campagne expérimentale. Trois types de vérification sont distingués :

| Type | Définition | Autorisé | Effectué |
|---|---|---|---|
| Vérification sur données existantes | lecture de scripts, notes, rapports ; arithmétique sur valeurs publiées ; empreintes de fichiers | oui | oui |
| Recalcul déterministe | formules closes ; racines d'équations d'équilibre ; valeurs propres de jacobiennes 3×3 ; **aucune intégration temporelle** | oui | oui (`verif_cs5.py`) |
| Nouvelle expérimentation | intégration de trajectoires, monodromies, balayages, période Δ(g), g_F, T*, bandes | sur arbitrage | **non** |

Le recalcul déterministe s'arrête là où une intégration temporelle devient nécessaire. Au-delà, la frontière avec une nouvelle expérimentation n'est pas nette, et je ne l'ai pas franchie sans arbitrage.

Aucune valeur numérique du manuscrit n'a été modifiée. C5 de `ctrl_cs5` vérifie, fichier par fichier, que le multiset des valeurs décimales est inchangé. Les deux seuls ajouts sont des valeurs déjà présentes ailleurs : 1,027, venu de B, dans le livre I ; 0,30, venu du livre II, dans F.

## 2. Sources de calcul examinées

Tous les dépôts ont été lus seulement, sans aucune exécution de leurs scripts ; `ctrl_cs5` C0 vérifie qu'ils sont intacts.

| Source | Version | Contenu utile | Manques |
|---|---|---|---|
| `IWS_1` (local, `github.com/bhurpeau/IWS_1`) | HEAD `4240233` ; scripts R2 au commit `8c82b96`, influence/T* au commit `a550c30` | `fii11_cycle.py`, `fii12_bands_specificity.py`, `fii01_resistance.py` ; notes `NOTE_FII01_INFLUENCE.md`, `NOTE_FII1_INTERFACE.md`, `NOTE_FII11_CYCLE.md`, `NOTE_FIII*` ; `output_theory/fiii*_report.json` et figures `fiii*` | **`fii01_report.json`, `fii11_report.json`, `fii12_report.json` absents** (jamais versionnés) ; aucune monodromie, période ni balayage archivés |
| `IWS_2` @ `a39c2d2` | **référence déclarée par l'Annexe F** (`annexe-num-tracabilite`) ; mise à disposition localement pour CS5a, HEAD = `a39c2d2` | scripts R2 identiques octet pour octet à `IWS_1` ; README ; moteur `iws_core` (relax_V = 0,5) | `fii11_report.json`, `fii12_report.json` (listés par le README) et rapports `fii1`/`fii01` absents de l'historique et du disque (CS5a) |
| `IWS_minimality_package` | HEAD `b1a9738` | chantier du volume II | aucune source pour le volume I |
| `iws-lean/docs` | `19ce946` | B0/B4 : déficits de (S) classés `[PROP-NUM]` | aucun calcul |
| `audits/G0` | — | vérifications G0.7 (ζ_inf, g_comp) | — |

## 3. Résultats des vérifications

La table complète, en 27 lignes, est `CS5_resultats_numeriques.csv`. Pour chaque résultat, elle donne :
- la source et la version, les paramètres et le protocole ;
- les données disponibles, le type et la méthode de vérification ;
- le résultat, les limites et le traitement retenu.

Les contrôles effectivement réalisés sont dans `scripts/verif_cs5.py` (27 vérifications, bibliothèque standard ; sortie `CS5_verifications.json`). Tous sont conformes, sauf les écarts attendus énumérés ci-dessous.

**Confirmés par recalcul déterministe :**

| Grandeur | Valeur du manuscrit | Recalcul |
|---|---|---|
| g_c | 0,0327 | 0,032724 |
| c₁ = −w/α | −2,1779 | −2,17791 |
| c₂ | 0,3220 | 0,32194 (ajustement sur la racine algébrique ; c₃ ≈ −3,5) |
| table asymptotique, 2g_c | −0,0709 / −0,0710 | −0,07092 / −0,07105 |
| table asymptotique, 3g_c | −0,1412 / −0,1421 | −0,14116 / −0,14213 |
| max Re spec J, g = 0,120 | −0,0025 | −0,00249 |
| max Re spec J, g = 0,132 | +0,0009 | +0,00088 |
| ω_H | 0,334 | 0,33388 |
| 2π/ω_H | 18,8 | 18,81 |
| x_res(0,145) | −0,2453 | −0,24532 |
| θ_ign | — | 0,26726 |
| 1/β | ≃ 8,3 | 8,33 |
| g_c^{R1} | 0,0913 | 0,09126 |
| écart g_F / g_F^qs | 0,4 % | 0,39 % |
| facteur g_H^{R2}/g_H | ≥ 2,3 | 2,33 |
| accord de θ̄ sur les trois dernières valeurs | 10⁻⁴ | 10⁻⁴ |

**Écarts et constats** (soumis à arbitrage, section 6) :
- **g_H :** la racine fine est **0,12856**, et max Re vaut −1,5·10⁻⁵ en 0,1285. La valeur publiée est le point du balayage où max Re s'annule à la précision affichée, non la racine arrondie (0,1286).
- **w et g_K :** w = 0,98006 (F) ≠ tanh(2,2959) = 0,979934, constante du script. g_K publié = 0,03608 correspond au w du script ; avec le w de F, on obtient 0,036075, arrondi à 0,03607.
- **T\* :** l'affirmation « écart < 0,5 % » n'est pas vérifiable sur les valeurs affichées, où l'écart atteint 0,81 % (12,2/12,3). La note source le dit sans les valeurs non arrondies.
- **r_V :** F déclare r_V = 0,5 et M = R_V Φ(Δ). Le script archivé n'applique **aucune** relaxation de la vitesse au saut, ni dans la dynamique, ni dans la monodromie ; il calcule donc M = Φ(Δ), soit r_V = 1 de fait.
- **Méthode de calcul de Δ(g) :** dans `IWS_1`, Δ est la moyenne des huit derniers intervalles d'une intégration d'Euler (dt = 0,002) depuis (χ,p) = (0,0), et non une « résolution scalaire » de l'équation transcendante. g_F est repéré par dichotomie sur [1,02 g_K ; 0,16], sans balayage.

**Non vérifiables dans le périmètre actuel**, faute de données ou de protocole :
- les déficits de (S) : aucune source de calcul ;
- l'unicité numérique de Δ(g) sur la plage explorée ;
- la cohérence de la monodromie avec l'identité du déterminant et le critère de Jury, ainsi que les conventions pré-saut et post-saut : aucune monodromie archivée ;
- g_F, g_F^qs, g_ign, g_app^{R2}, 0,0863, les bandes de phase et les contrôles [CTRL] ;
- le balayage de 281 points ;
- les figures du livre II.

**Provenance établie :**
- Trois figures du livre III sont identiques octet à octet (SHA-256) à des sorties de `IWS_1` :
  - `figure_frontiere_reponse.png` = `fiii9_frontiere.png` ;
  - `figure_raccord_frontiere.png` = `fiii10_raccord.png` ;
  - `figure_separabilite_budgets.png` = `fiii3_stabilite.png`.

  Cela règle en partie R-G0-04/05 pour le livre III.
- Les tables T\* et θ̄ du manuscrit reproduisent les notes `NOTE_FII01_INFLUENCE.md` et `NOTE_FII11_CYCLE.md`.

## 4. Modifications de F et des sites associés

Toutes les modifications portent sur la présentation, le statut ou la provenance ; aucune ne touche une donnée. Elles sont journalisées dans 19 lignes CS5 de `JOURNAL_FR.csv` (22 clés : 12 en CS5, 10 en CS5a).

| Journal | Site | Modification |
|---|---|---|
| CS5-D-N01 | F `annexe-num-continuation-resistance` | La continuation numérique est présentée comme complément du résultat local démontré (`prop:D-bifurcation-transcritique`), sans en tenir lieu (A-CS-05). |
| CS5-D-N02 | idem | g_H est localisé sur le balayage ; seule la condition spectrale de Hopf est démontrée ; la localisation, la pulsation et la transversalité sont numériques ; le coefficient de Lyapunov n'est pas calculé et la nature de la bifurcation n'est pas déterminée. |
| CS5-E-N01 | F `annexe-num-cycle-r2` | Existence analytique du cycle (`prop:E-existence-cycle-R2`) ; unicité non établie ; attractivité constatée numériquement, depuis les états simulés ; « une solution positive », retenue par le calcul. La phrase « Une résolution scalaire fournit Δ » est retirée, sa provenance n'étant pas vérifiée (AN-2). |
| CS5-E-N02 | idem, trace moyenne | La formule est démontrée sur tout cycle admissible ; la prédiction est évaluée sur le cycle calculé. |
| CS5-E-N03 | F `annexe-num-floquet` | M_g est relatif au cycle retenu ; μ_max porte sur le repos périodique réduit, non sur l'attractivité du cycle. L'identité du déterminant et le critère de Jury sont présentés comme contrôles de cohérence, sous les hypothèses de la proposition E. |
| CS5-E-N09 | idem | g_F est localisé numériquement ; l'existence, l'unicité et la localisation analytique du franchissement, ainsi que la monotonie, ne sont pas démontrées ; ±1 est un constat ponctuel, non une bifurcation. F ne reprend pas « un seul franchissement observé » (AN-6). |
| CS5-E-N04 | idem, g_F^qs | θ_ign = τ_ign/√2 est exact ; seule la moyenne est une approximation (HP-E-22). |
| CS5-E-N05 | F `annexe-num-hierarchie-resultats` | g_F porte sur le repos périodique ; g_K a une formule close et trois caractérisations démontrées. |
| CS5-E-N06 | idem | « La hiérarchie correcte » devient la « hiérarchie observée », marquée [NUM] et complétée par 0,30 ; l'ordre analytique reste ouvert (PR-E-hier, O-E-ordre). |
| CS5-E-N07 | F `annexe-num-tests-recommandes` | Ajout des tests de la forme exacte de det M, du critère de Jury et de la convention R_V. |
| CS5-E-N08 | F `annexe-num-questions-ouvertes` | Sous-section « Cycle de l'interface et repos périodique », harmonisée avec les [OUVERT] de E. |
| CS5-D-N03 à N05 (CS5a) | D, F `annexe-num-tstar-r0`, livre II | AN-5 : la borne « < 0,5 % » est attribuée au compte rendu historique ; données brutes non retrouvées ; les valeurs arrondies ne permettent ni de la vérifier ni de l'infirmer. La valeur 0,5 % est conservée. |
| CS5-E-N10, N12 (CS5a) | E (monodromie), livre II | AN-6 : « un seul franchissement observé » retiré (aucun balayage n'existe) ; g_F localise un point où le rayon spectral atteint 1 ; existence, unicité et monotonie non établies. Remplace CS2-E-E12 et CS2-E-E24. |
| CS5-E-N11 (CS5a) | E `annexe-r2-validation-appropriation` | AN-6 : g > g_F ne signifie plus « instabilité au-delà du franchissement observé » ; l'instabilité n'en découle pas pour tout g > g_F. Remplace CS2-E-E16. |
| CS5-E-N13 à N15, CS5-D-N06 (CS5a, autorisés) | F | Note de provenance sur la monodromie sans R_V (P-AN1) ; méthode effective de la période (P-AN2) ; deux valeurs de w et leur origine (P-AN3) ; g_H = 0,1285 point du balayage historique, racine recalculée 0,12856 (P-AN4). CS5-E-N09 à N12 reformulés : g_F « estimation historique » (dichotomie sans contrôle des bornes). |
| CS5-B-N01 | livre I `t1-limite-de-la-preuve` | « quelques pourcents » devient « un facteur d'environ 1,027, soit un dépassement de l'ordre de 3 % (Annexe B) ». Les simulations bornées ne sont présentées comme une preuve ni dans B ni dans le livre I (vérifié). |

**Examinés sans modification :**
- C : statut des racines et spectres ;
- D : statut numérique des coefficients, de la transversalité et du coefficient de Lyapunov, déjà conforme ;
- livre II : chaîne et questions ouvertes, déjà conformes depuis CS2 et CS3 (g_F : modifié en CS5a) ;
- E, hors les deux sites CS5a ;
- légendes des figures du livre III (PD-J-switch, CN-L-arbre) et des figures du livre II ;
- définition de l'appropriation par attracteurs autonomes, conforme à D.

**Codes « L » des tableaux du livre III (CS1-D03) :** le volume I ne contient aucun tableau à codes « L », ni en français ni en anglais, et les notes `IWS_1` non plus. Le livre III n'emploie pas la notion technique d'activité locale de l'Annexe I. Le signalement est clos « non confirmé » en CS5a ; voir AN-7.

## 5. Contrôles

- **Compilation** (FR, pdflatex ×3) : 331 pages, 0 erreur, 0 référence indéfinie, 0 overfull, 14 underfull (sans changement depuis CS3) ; sha256 du PDF `fa1ccf25…f0f6` en CS5 ; après CS5a : 331 pages, 0 erreur, 0 référence indéfinie, 14 underfull, sha256 `df0406f9…268f`. Après intégration des notes CS5a (CS5b) : 331 pages, 0 erreur, 0 référence indéfinie, 0 overfull, 14 underfull, sha256 `6c32b8e5…2b51`.
- **Notations** (`.venv-g0`) :
  - `check_notations` : conforme ;
  - `render_registry --check` : OK, 307 objets ;
  - `check_macros_latex` : conforme.

  Aucun symbole nouveau.
- **`ctrl_cs5.py`** : conforme.
  - C0 intégrité : `_EN_`, G0 et CS1–CS3 inchangés ; iws-lean, `IWS_1`, `IWS_2` (ajouté en CS5a, HEAD `a39c2d2`) et `IWS_minimality_package` à leur HEAD, sans modification (hors `lakefile.toml`).
  - C1 : formes remplacées absentes, dont les cinq formes retirées en CS5a (AN-5, AN-6) ; aucun nom de déclaration Lean ni de fonction de script dans le manuscrit.
  - C2 : 22 clés sur 22.
  - C3 : table des énoncés inchangée (64 statuts).
  - C4 : 541 labels, aucun nouveau, aucun disparu, 0 renvoi non résolu.
  - C5 : aucune valeur décimale retirée ; ajouts déclarés seulement (livre I : 1,027 ; F : 0,30 et les nombres des notes CS5a : constantes des scripts, valeurs publiées, racine 0,12856).
  - C6 : non-régression (voir ci-dessous).
  - C7 : `verif_cs5` sans écart inattendu.
- **Non-régression (C6) :** `ctrl_cs3.py`, inchangé, n'a qu'un écart nouveau : la suite G0 `lean_sites_check` signale le site **LX-22 « annexe F l. 319–337 »**. Les insertions CS5 de la section précédente le décalent de 12 lignes (section `annexe-num-asymptotique-resistance`, de la ligne 311 à la ligne 323) ; `ctrl_cs5` vérifie que son texte est identique et classe cet écart. Les scripts et archives historiques sont inchangés, et les archives G0 sont restaurées après exécution.
- **Non-régression après CS5a :** `ctrl_cs2` signale absentes trois clés CS2 (CS2-E-E12, E16, E24), remplacées en CS5a (AN-6), en plus de CS2-E-E30 déjà classée en CS3. `ctrl_cs3`, qui n'admet que E30, rapporte donc « C2 ÉCART ». `ctrl_cs5` vérifie directement que l'ensemble des clés CS2 absentes est exactement {E12, E16, E24, E30} et classe l'écart. Aucun autre écart ; persistance G0 et sites finaux identiques à la fin de CS5. Note : deux exécutions concurrentes des contrôles (qui régénèrent puis restaurent `lean_sites_final.csv`) faussent la comparaison ; le résultat retenu provient d'une exécution isolée.
- **Journal :** 19 lignes CS5, 22 clés (base `96cbbaf`, 5 fichiers). Les 183 lignes antérieures sont identiques ; `commit_FR` vaut « à renseigner ».

## 6. Anomalies : état après CS5a

Le détail figure dans `CS5a_provenance_R2.md`. Les formulations antérieures de cette section, rédigées sans `IWS_2`, sont remplacées.

- **AN-1 — Convention r_V de la monodromie (majeur).** `IWS_2@a39c2d2` est retrouvé. Son script R2 est identique à celui d'`IWS_1` : la monodromie est calculée sans R_V, soit r_V = 1 en pratique, valeur exclue du domaine [0,1) du livre I mais admise par les propositions de E. F déclare r_V = 0,5, et le moteur canonique `iws_core` utilise relax_V = 0,5. Aucune sortie n'est archivée : la production de g_F = 0,0763 par ce script est **supposée**. La valeur n'est ni réfutée, ni reproduite pour le modèle déclaré. Rien n'est modifié. Une note de provenance pour F (P-AN1) et un protocole de reproduction ciblée, **non exécuté**, sont soumis à arbitrage.
- **AN-2 — Méthode de Δ(g).** IWS_2 utilise la même méthode qu'IWS_1 (Euler, moyenne des 8 derniers intervalles), constat fait par identité des fichiers. Le retrait de « Une résolution scalaire fournit » est maintenu. La caractérisation analytique reste distincte de la méthode. La description de la méthode dans F (P-AN2) est proposée, non appliquée.
- **AN-3 — Valeur de w.** Recalcul : g_K = 0,03607467 avec w = 0,98006 et 0,03607930 avec tanh(2,2959), distinguables à 5 décimales. Le README d'IWS_2 donne 0,0360747 et signale lui-même w. Les deux valeurs sont conservées avec leur provenance ; aucune provenance n'est inférée de l'arrondi. Observation incidente : « transport R1 = 0.09108 » (README) n'est reproduit par aucune valeur de w (forme close : 0,09126 à 0,09127 ; manuscrit : 0,0913).
- **AN-4 — g_H.** 0,1285 est un point de grille historique ; 0,12856 est la racine recalculée de la condition spectrale. Ce n'est pas une bifurcation de Hopf établie analytiquement. Le choix entre 0,1285 « point du balayage » et 0,1286 (P-AN4) reste à arbitrer.
- **AN-5 — « Écart < 0,5 % ».** Qualifié dans D, F et le livre II (CS5-D-N03 à N05). La borne est attribuée au compte rendu historique, dont les données brutes ne sont pas retrouvées ; les valeurs arrondies ne la vérifient ni ne l'infirment.
- **AN-6 — « Un seul franchissement observé ».** Aucun balayage n'existe dans IWS_1 ni IWS_2 ; la dichotomie n'en tient pas lieu. La formulation est retirée de E et du livre II, et la lecture de g > g_F est corrigée dans E (CS5-E-N10 à N12). Les questions ouvertes sont inchangées.
- **AN-7 — Codes « L ».** Clos « non confirmé » : aucun site dans le volume I (FR, EN, copie antérieure) ni dans IWS_1 et IWS_2. Le signalement n'a d'autre origine que CS1 (rapport, point 3 ; CS1-D03), sans source citée.
- **AN-8 — Éléments manquants.** La liste et la distinction entre résultats vérifiables et non vérifiables figurent dans CS5a, § 5, et dans la colonne `categorie_CS5a` du CSV. Aucun résultat n'est en « reproduction effective ».
- **AN-9 — Environnement.** `verif_cs5` et `ctrl_cs5` n'utilisent que la bibliothèque standard ; l'absence de numpy et de scipy est contournée par des méthodes élémentaires (dichotomie, Durand–Kerner). Les contrôles de notation utilisent `.venv-g0`, solution ponctuelle comme en CS3. La stabilisation de l'environnement est renvoyée à CS6.

## 7. Exclusions respectées

- Lean, les tags, les archives G0, la version anglaise et `main` sont inchangés, de même que les dépôts de calcul, lus seulement.
- Aucune simulation n'a été lancée, aucune figure n'a été régénérée et aucune valeur n'a été modifiée.
- Aucune obligation ouverte n'a été résolue.
- Le volume II et les réserves de recherche n'ont pas été ouverts.

## 8. Prochain objectif (état avant arbitrage, conservé)

Validation du dossier CS5b et arbitrage de P-B1 à P-B4 — **fait** : voir section 9.

## 9. Clôture (A-CS-28 à A-CS-31, § 6 de l'arbitrage)

### 9.1 Décisions appliquées

| Arbitrage | Décision | Application |
|---|---|---|
| A-CS-28 | P4 protocole de référence du calcul spectral R2 : r_V = 0,5, w = 0,98006, cycle par l'équation de E, M = R_V Φ(Δ) ; g_F ≃ 0,0753 | F, E, livre II (valeurs, tableau, chaînes, liste des valeurs complétées numériquement, question ouverte) ; 0,0763 en note de provenance de F (reproduit ; r_V = 1, w = tanh(2,2959) ; pas une erreur de calcul) ; g_app^{R2} et g_H^{R2} signalés comme historiques, non recalculés sous P4 |
| A-CS-29 | AN-1 et AN-6 clos ; franchissement décrit sur la grille CS5b | encadrement [0,07480 ; 0,07530], multiplicateur +1 réel, non-monotonie numérique ; aucune unicité ni stabilité/instabilité générale ; « g_K < g < g_F » et « g > g_F » restreints aux points de la grille |
| A-CS-30 | période au seuil | « environ 3 à 4 » → Δ(g_F) ≃ 4,54 ; βΔ ≃ 0,55 ; trace de part et d'autre de θ_ign ; justification heuristique et partielle, distinguée d'une estimation d'erreur |
| A-CS-31 | biais de la période | remarque méthodologique dans F (constat sur la grille, sensibilité au pas ; non universel) ; détail dans CS5b |
| § 6 | écart quasi-statique sous P4 | g_F^qs = 0,07597 (P4 ; indépendant de r_V) ; écart +0,95 %, écrit « environ +1 % » (surestimation) ; 0,4 % conservé uniquement dans la note de provenance (protocole historique) ; aucune borne analytique |
| § 1 | nuance sur les paramètres | effet du reset très majoritaire (−1,04·10⁻³), effet de w faible mais non nul (≈ −1·10⁻⁵) — CS5b § 8 corrigé, F (note de provenance) |

**Point signalé (sensibilité d'arrondi).** g_F (P4) = 0,0752570, à 7·10⁻⁶ de la limite d'arrondi 0,07525 ; une variante de méthode (protocole historique complété par R_V) donne 0,0752406 → 0,0752. F donne 0,0753 avec la valeur 0,07526 et mentionne cette sensibilité.

**Figures.** Aucune figure du volume I n'utilise g_F (examen individuel : `figure_trois_seuils.pdf` — g_c, g_ign, g_H du modèle continu ; `figure_duree_appropriation.pdf` — T*(g) ; figures du livre III — hors R2). Aucune figure modifiée ni régénérée.

**Valeurs propagées — cohérence.** Après clôture, le manuscrit FR ne contient plus « g_F = 0,0763 » ni « 0,4 % » hors de la note de provenance de F ; g_F ≃ 0,0753 apparaît dans F (2), E (4) et le livre II (2) ; g_F^qs ≃ 0,0760 dans F, E (3) et le livre II ; Δ(g_F) ≃ 4,54 (F, E), ≈ 4,5 (livre II). Vérifié par `ctrl_cs5` (C1 : 12 formes retirées ; C5 : multisets).

### 9.2 Modifications journalisées (clôture)

Journal : 25 lignes CS5 (36 clés ; 183 lignes antérieures identiques). Clés reformulées : CS5-E-N09 à N14 ; clés nouvelles : CS5-E-N16 à N29.

| Journal | Site | Modification |
|---|---|---|
| CS5-E-N09, N16, N13, N26 | F `annexe-num-floquet` | protocole P4 ; g_F ≃ 0,0753 (0,07526, sensibilité d'arrondi) ; grille, encadrement, +1 ; non-monotonie ; contrôles det/Jury ; note de provenance (0,0763 reproduit, décomposition reset/w/méthode, 0,4 % historique) ; g_F^qs sous P4, +1 %, justification heuristique |
| CS5-E-N14, N27 | F `annexe-num-cycle-r2` | deux méthodes de la période (historique simulée ; référence par l'équation) ; remarque méthodologique sur le biais (A-CS-31) |
| CS5-E-N05, N06, N28 | F `annexe-num-hierarchie-resultats` | g_F ≃ 0,0753 sous le protocole de référence ; chaîne inter-protocoles |
| CS5-E-N10 | E `annexe-r2-dynamique-lineaire` | protocole déclaré ; un changement de signe sur grille, +1 ; existence seulement numérique ; non-monotonie |
| CS5-E-N17, N18 | E `annexe-r2-gf` | g_F ≃ 0,0753 ; renvoi à la provenance ; stabilité aux seuls points de la grille |
| CS5-E-N19 | E `annexe-r2-quasi-statique` | +1 % ; Δ(g_F) ≃ 4,54 ; βΔ ≃ 0,55 ; heuristique |
| CS5-E-N11 | E `annexe-r2-validation-appropriation` | g > g_F : μ > 1 aux points de la grille seulement |
| CS5-E-N20, N29 | E `annexe-r2-hierarchie` | tableau : 0,0753 ; g_F^qs ≃ 0,0760 ; protocoles différents |
| CS5-E-N21, N22 | E `annexe-interfaces-limites` | g_F ≃ 0,0753 ; « localisée sur une grille finie » |
| CS5-E-N12, N23 | livre II `t2-stabilite-du-repos` | g_F ≃ 0,0753 (P4), franchissement sur grille, valeur historique ; écart ≈ 1 % et justification heuristique |
| CS5-E-N24, N25 | livre II `t2-les-seuils-de-r2` | tableau 0,0753 ; chaîne inter-protocoles |

### 9.3 Contrôles de clôture

- **Compilation** (FR ; pdflatex, bibtex, pdflatex ×2) : **332 pages** (+1, texte ajouté dans F et E), 0 erreur, 0 référence ou citation indéfinie, 0 overfull, 14 underfull (inchangé) ; sha256 du PDF `84307e4a…54ab6`.
- **Notations** : `check_notations` conforme ; `render_registry --check` OK (307 objets) ; `check_macros_latex` conforme. Aucun symbole nouveau.
- **`ctrl_cs5.py`** (exécution isolée, séquentielle) : **conforme**. C0 intègre ; C1 21 formes absentes (dont 12 ajoutées à la clôture : anciennes valeurs et justifications) ; C2 36/36 clés ; C3 table inchangée (64 statuts) ; C4 541 labels, aucun nouveau ni disparu, 0 renvoi non résolu ; C5 conforme avec retraits déclarés (E : 0,0763 ×3, 0,4 ; livre II : 0,4) et ajouts déclarés ; C6 non-régression inchangée (2 écarts classés, clés CS2 absentes = {E12, E16, E24, E30}) ; C7 `verif_cs5` 28 vérifications, aucun écart inattendu (A-04 porte désormais sur l'écart P4 ≈ 1 % ; A-04h sur l'écart historique 0,4 %).
- **Correction de contrôle** : l'expression régulière de C5 ignorait les valeurs précédées d'une macro (`\simeq0{,}0753`). Elle est étendue (`\simeq`, `\approx`, `\leq`, `\geq`) ; l'extension fait apparaître deux ajouts CS5a jusque-là non comptés dans F (2,300 et 0,97993, note P-AN3), désormais déclarés. Le décompte C5 reste un décompte net par fichier ; les valeurs écrites avec une virgule simple dans les tableaux (`0,0753`) n'y entrent pas et sont couvertes par C1/C2.
- **CS5b** : `SHA256SUMS` régénéré (27 fichiers : ajout de `scripts/cs5b_p4_reference.py` et `sorties/p4_reference.json`), vérifié intégralement.
- **Dépôts** : IWS_1, IWS_2, iws-lean (hors `lakefile.toml`), IWS_minimality_package, `_EN_`, G0, CS1–CS3 inchangés (C0).

### 9.4 Anomalies : état final

- **AN-1** : close (P4 adopté ; 0,0763 reproduit et documenté).
- **AN-2** : traitée (A-CS-31 ; méthode de référence par l'équation de E).
- **AN-3** : documentée ; effet de w faible et non nul.
- **AN-4** : inchangée depuis CS5a (g_H = 0,1285 point de balayage ; 0,12856 racine recalculée).
- **AN-5** : inchangée (borne historique non vérifiable).
- **AN-6** : close (franchissement sur grille décrit ; obligations ouvertes conservées).
- **AN-7** : close « non confirmé ». **AN-8** : inventaire à jour (colonne `statut_cloture_CS5` du CSV). **AN-9** : renvoyée à CS6.

### 9.5 Exclusions respectées

`main`, Lean, IWS_1, IWS_2, archives historiques, tags et version anglaise inchangés ; diff local de `lakefile.toml` préservé. Aucune obligation mathématique résolue ; aucune étude de bifurcation non linéaire, d'appropriation ou de stabilité hybride complète. Le seul calcul de clôture (`cs5b_p4_reference.py`) est une exploitation déterministe de la bibliothèque CS5b au point P4, demandée par le § 6.

### 9.6 Suite

Commit CS5 : `9464bff`. Commit documentaire : `commit_FR` = `9464bff` pour les 25 lignes CS5 (`journal_cs5.py`, `CIBLE`). Ouverture de CS4.
