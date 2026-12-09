# CS5b — Reproduction numérique ciblée et réconciliation des protocoles R2

Branche `consolidation/cs`, base `96cbbaf`. **Dossier validé** (« Validation de CS5b, clôture de CS5 et ouverture de CS4 », § 1) ; arbitrages A-CS-28 à A-CS-31 appliqués à la clôture de CS5 (§ 11). Les §§ 1 à 10 sont conservés dans leur état soumis, à deux nuances près, signalées.

CS5b est une opération de validation numérique du volume I, limitée au repos périodique R2 : cycle de l'interface, monodromie, seuil g_F. Ce n'est pas un nouveau programme de recherche.

Aucun script historique d'IWS_1 ou d'IWS_2 n'a été modifié. Aucun module Lean n'a été touché. Aucune valeur numérique publiée n'a été changée pendant CS5b ; les changements autorisés à la clôture sont décrits au § 11.

## 1. Environnement et fichiers

**Environnement.**
- Interpréteur : `/Library/Frameworks/Python.framework/Versions/3.13/bin/python3.13`, Python 3.13.13, exécuté en mode isolé (`-I`).
- numpy 2.4.4, déjà installé sur la machine : aucun téléchargement.
- Plateforme : macOS arm64.
- Détail dans `sorties/environnement.json`.

**Référence.**
- `fii11_cycle.py` est copié depuis `IWS_2@a39c2d2b6284964134fdb1052e4556ca6ae5eab3` dans `historique/`.
- sha256 : `0cb66325…026021`, identique à la source.

**Scripts créés** (`scripts/`) :
- `cs5b_lib.py` : bibliothèque standard seulement. Elle contient :
  - le cycle de E ;
  - la trace exacte ;
  - la matrice fondamentale Φ par Euler ou RK4 ;
  - l'application de R_V, le diagnostic spectral et le critère de Schur–Jury ;
  - une réimplémentation fidèle des fonctions historiques.
- `cs5b_run.py` : sections `hist`, `periode`, `facto`, `scan`, `conv`.
- `cs5b_synthese.py` : synthèse des configurations, environnement, empreintes.

**Sorties** (`sorties/`, JSON et CSV) :

| Fichier | Contenu |
|---|---|
| `hist_reimplementation` | Contrôle de la réimplémentation contre la sortie historique |
| `periode_comparaison` | Comparaison des deux méthodes de calcul du cycle |
| `facto_monodromie`, `facto_relation_det` | Contrôles de monodromie des quatre configurations |
| `scan_spectral`, `scan_points` | Balayage spectral et racines encadrées |
| `convergence` | Étude de convergence |
| `configurations` | Synthèse des quatre configurations |
| `execution_log.txt` | Journal d'exécution |

**Sortie historique reproduite** (`historique/`) :
- `stdout.txt`, `stderr.txt` : durée 22 s ;
- `output_theory/fii11_report.json`.

**Empreintes :** `SHA256SUMS`, 25 fichiers, rapport compris.

**Commandes**, depuis `scripts/` :

```
python3.13 -I cs5b_run.py [hist periode facto scan conv]
python3.13 -I cs5b_synthese.py
```

## 2. Reproduction historique (§ 4 de l'autorisation)

`fii11_cycle.py` a été réexécuté à l'identique, sans aucune correction.

**Protocole du script**, établi par lecture et confirmé à l'exécution :

| Élément | Valeur |
|---|---|
| Paramètres | α = 0,45 ; β = 0,12 ; ζ = 0,8 ; γ₀ = 0,25 ; γ₁ = 1,25 ; λ_χ = 0,2 ; κ_Q = 0,6 ; r_χ = 0,8 ; k_χ = 2,5 ; k₃ = 0,5 ; Θ = 1,25 ; r_P = 0,35 ; w = tanh(2,2959) |
| Schéma | Euler explicite, dt = 0,002 |
| Période | Simulation depuis l'état nul pendant 400 unités de temps ; Δ = moyenne des 7 intervalles entre les 8 derniers Kairos |
| Moyenne de trace | Moyenne de θ sur les 40 % finaux |
| Matrice fondamentale | Convergence sur 60 Kairos ; puis une période, M ← M + dt·A(θ)M, du post-saut au pré-saut, **sans R_V** |
| Multiplicateurs | `max|eigvals(M)|` |
| g_F | Dichotomie de 16 pas sur [1,02 g_K ; 0,16], règle ρ > 1 → borne haute, sans contrôle des bornes |
| g_F^qs | Dichotomie de 18 pas sur θ̄(g) = θ_ign |

**Résultats comparés aux valeurs publiées :**

| Grandeur | Sortie reproduite | Publié (F, E, livre II) |
|---|---|---|
| g_K | 0,0360793 | 0,03608 |
| Δ à g = 0,05 / 0,08 / 0,10 / 0,16 | 7,816 / 4,254 / 3,408 / 2,274 | « environ 3 à 4 » |
| θ̄ mesurée / prédite | 0,1288/0,1293 ; 0,2885/0,2886 ; 0,3952/0,3953 ; 0,7216/0,7216 | Table de F : identique |
| g_F^qs | 0,0759560 | 0,0760 |
| g_F | 0,0762904 | 0,0763 |

- **Les valeurs publiées sont reproduites par le script historique**, donc avec r_V = 1 en pratique et w = tanh(2,2959).
- La réimplémentation (`cs5b_lib`) redonne g_F et g_F^qs **bit pour bit**. Les cycles concordent à 2·10⁻¹⁶ près en relatif.
- Les signes aux bornes de la dichotomie historique, vérifiés après coup, sont corrects : ρ = 0,033 à 1,02 g_K et ρ = 1,499 à 0,16. Il en va de même pour les quatre configurations (§ 6).
- Le script exécute aussi ses parties B, C et D : résistance pulsée, g_H^{R2} ≈ 0,3000, fenêtres de sommation, amorçage. Ces sorties sont archivées parce que la réexécution devait être à l'identique, mais elles **ne sont pas exploitées**. Leur analyse relèverait des études exclues : appropriation, stabilité hybride.

## 3. Méthodes de calcul du cycle (§ 6)

**Méthode de E.**
- Équation : l'écart de période p(Δ ; χ⁺_*(Δ), r_PΘ) − Θ est annulé, avec les formules exactes de χ⁻_*, χ⁺_* et de la pression (cas κ₃ ≠ λ_χ ; le dénominateur 1 − (1 − r_χ)e^{−λΔ} est positif).
- Grille de recherche : Δ ∈ [(1 − r_P)Θ/(c_χχ_∞) ; 400], pas 0,002. La borne inférieure est la minoration de E.
- Bissection dans chaque changement de signe. Les quasi-racines tangentes (|écart| < 10⁻⁶ sans changement de signe) sont recherchées.
- Le premier passage (p < Θ sur [0, Δ)) est vérifié sur 4 000 points.

**Racines.** À chaque g examiné, pour les deux valeurs de w, **une seule racine** est détectée sur la grille, sans quasi-racine tangente. Cela vaut aux 6 points de comparaison et aux 248 points de chaque balayage. Ce n'est pas une preuve d'unicité : la grille est finie, et les racines tangentes ou au-delà de Δ = 400 échappent au critère.

**Comparaison des deux méthodes (w du script) :**

| g | Δ (E) | Δ (simulation historique) | Écart | θ̄ (E, exacte) | θ̄ (simulation) |
|---|---|---|---|---|---|
| 1,02 g_K | 21,1077 | 21,1020 | −5,7·10⁻³ | 0,04221 | 0,04105 |
| 0,05 | 7,8187 | 7,8160 | −2,7·10⁻³ | 0,12928 | 0,12879 |
| 0,0763 | 4,4777 | 4,4760 | −1,7·10⁻³ | 0,26894 | 0,26882 |
| 0,08 | 4,2562 | 4,2540 | −2,2·10⁻³ | 0,28854 | 0,28854 |
| 0,10 | 3,4096 | 3,4080 | −1,6·10⁻³ | 0,39516 | 0,39522 |
| 0,16 | 2,2755 | 2,2740 | −1,5·10⁻³ | 0,72132 | 0,72160 |

- La simulation sous-estime Δ de 1,5 à 5,7·10⁻³. Le biais est d'ordre dt : il vaut −1,7·10⁻³, −7·10⁻⁴ et −2·10⁻⁴ pour dt = 0,002, 0,001 et 0,0005 à g = 0,0763.
- Profil exact de la trace : θ(t) = θ⁺e^{−βt}, avec θ⁺ = κ_Qχ⁻/(1 − e^{−βΔ}). Ces valeurs figurent dans `periode_comparaison`.
- g_F^qs calculé sur le cycle de E vaut 0,0759837 (w du script) et 0,0759740 (w de F). La sortie historique donne 0,0759560. Les trois s'arrondissent à 0,0760.

## 4. Comparaison factorielle P1–P4 (§ 5)

Seuls r_V et w varient. La monodromie est construite explicitement **post-saut → post-saut** : M = R_V Φ(Δ). Le protocole de validation utilise :
- le cycle de E ;
- la trace exacte ;
- RK4 avec N = 4 000 pas par période ;
- un balayage déclaré, suivi d'une bissection encadrée à 10⁻¹⁰.

| Configuration | r_V | w | g_F (validation) | g_F (protocole historique + R_V, encadré) | Multiplicateur critique | Δ en g_F | θ̄ en g_F |
|---|---|---|---|---|---|---|---|
| P1 | 1 | tanh(2,2959) | **0,0763073** | 0,0762907 | +1 (réel) | 4,4773 | 0,26897 |
| P2 | 0,5 | tanh(2,2959) | **0,0752667** | 0,0752503 | +1 (réel) | 4,5449 | 0,26347 |
| P3 | 1 | 0,98006 | **0,0762975** | 0,0762809 | +1 (réel) | 4,4773 | 0,26897 |
| P4 | 0,5 | 0,98006 | **0,0752570** | 0,0752406 | +1 (réel) | 4,5449 | 0,26347 |

**Effets séparés** sur g_F (validation) :
- reset r_V = 0,5 contre 1 : **−1,0406·10⁻³**, soit −1,4 % ;
- w : **−9,8·10⁻⁶** ;
- interaction : 1,3·10⁻⁷.

À quatre décimales, w n'a aucun effet sur g_F, alors que le reset le déplace de 0,0763 à 0,0753.

**Conséquences pour les valeurs publiées :**
- g_F = 0,0763 correspond à r_V = 1. Pour le modèle déclaré (r_V = 0,5), le protocole de validation donne 0,0753.
- L'écart relatif entre g_F^qs et g_F vaut −0,42 % pour r_V = 1 et +0,95 % pour r_V = 0,5. Dans le second cas, g_F^qs > g_F : le signe s'inverse. La formulation de F (« écart d'environ 0,4 % ») ne vaut que pour r_V = 1.
- En g_F, Δ ≈ 4,48 à 4,54. F justifie l'approximation quasi statique par « la période du cycle, environ 3 à 4 ». Cette fourchette ne contient pas la période au seuil ; elle reste inférieure à 1/β ≈ 8,3, de sorte que l'argument tient qualitativement.

## 5. Contrôles de monodromie (§ 7)

Les contrôles portent sur les 20 couples (configuration × g ∈ {0,05 ; 0,0763 ; 0,08 ; 0,10 ; 0,16}), chacun pour l'unique racine de période. Détail dans `facto_monodromie.csv`.

| Contrôle | Résultat |
|---|---|
| det numérique contre r_V exp(−γ₀Δ − √2γ₁κ_Qχ⁻/β) | Résidu relatif ≤ 2,8·10⁻¹⁴ |
| Critère de Schur–Jury (\|tr\| < 1 + det, \|det\| < 1) contre ρ < 1 | Cohérent dans 20 cas sur 20 |
| Convention pré-saut (Φ R_V) contre post-saut (R_V Φ) | Rayons spectraux identiques (écart 0) ; matrices semblables pour r_V > 0 |
| det(r_V = 0,5)/det(r_V = 1) à cycle identique | 0,5 exactement, résidu 0. C'est une conséquence algébrique de det R_V = r_V ; le contrôle est trivial |
| Protocole historique (Euler, cycle simulé) contre validation | ρ écarté de 6·10⁻⁵ à 5·10⁻⁴ |

**Nature des multiplicateurs.**
- À bas couplage, la paire est complexe conjuguée, de module √det < 0,2. Cela concerne 43 points de grille sur 248 pour r_V = 1 et 30 pour r_V = 0,5.
- Ailleurs, les multiplicateurs sont réels.
- Comme det < 1, une paire complexe ne peut pas atteindre le cercle unité ; le franchissement constaté se fait par un multiplicateur réel égal à +1.

## 6. Localisation des seuils (§ 8)

**Grille déclarée** : g ∈ [1,02 g_K ; 0,16], pas 5·10⁻⁴, soit 248 points par configuration. C'est l'intervalle de la dichotomie historique ; aucun point au-delà de 0,16 n'est exploré.

**Encadrements et racines :**
- Signes aux bornes, vérifiés avant toute bissection : ρ − 1 ≈ −0,97 à la borne inférieure et entre +0,43 et +0,50 à la borne supérieure, pour les quatre configurations et les deux protocoles.
- Encadrements : **un seul sur la grille**, pour chaque configuration et chaque protocole.
- Racine localisée par bissection encadrée, multiplicateur critique +1 réel :

| Configuration | Protocole de validation | Protocole historique + R_V | Dichotomie historique (non contrôlée) |
|---|---|---|---|
| P1 | 0,0763073 | 0,0762907 | 0,0762904 |
| P2 | 0,0752667 | 0,0752503 | 0,0752508 |
| P3 | 0,0762975 | 0,0762809 | 0,0762815 |
| P4 | 0,0752570 | 0,0752406 | 0,0752400 |

- L'écart entre la dichotomie historique et la bissection encadrée est inférieur à 7·10⁻⁷, compatible avec la largeur finale de 1,9·10⁻⁶ de la dichotomie.

**Résultats négatifs, conservés :**
- ρ(g) **n'est pas monotone** sur la grille : on compte 74 à 79 décroissances par configuration.
- Ces décroissances apparaissent sous 1 (par exemple vers g = 0,045) et au-dessus de 1 : le maximum vaut 1,564, puis ρ(0,16) = 1,500.
- Aucune monotonie n'est donc revendiquée, et le contraire est même constaté numériquement sur la grille.
- Un seul encadrement sur une grille finie ne prouve pas l'absence d'autres franchissements : une paire de franchissements plus rapprochée que le pas échapperait au balayage, de même que tout franchissement hors de [1,02 g_K ; 0,16].
- Le balayage n'établit l'unicité ni sur l'intervalle, ni en général.

## 7. Convergence (§ 9)

| Source d'erreur | Mesure (P1) | Effet sur g_F |
|---|---|---|
| Intégration de Φ, Euler contre RK4 (cycle exact) | Erreur sur ρ : 2,1·10⁻⁴ (h = 0,002), 1,0·10⁻⁴, 5,2·10⁻⁵ : ordre 1. RK4 : ≤ 6·10⁻¹⁵ ; écart entre références N = 32 000 et 64 000 : 6·10⁻¹⁵ | −6,2·10⁻⁶ (Euler, h = 0,002) |
| Estimation de la période (cycle simulé, M par RK4) | Δ biaisé de −1,7·10⁻³ | −9,2·10⁻⁶ |
| Protocole historique complet (dt = 0,002) | — | −1,66·10⁻⁵ |
| Protocole historique, dt = 0,001 puis 0,0005 | — | −6,3·10⁻⁶, puis −4,2·10⁻⁶ (convergence vers la valeur de validation) |
| Validation RK4, N = 1 000 / 4 000 / 16 000 | — | Identiques à 10⁻⁹ près |
| Reset (P2 − P1) | — | −1,04·10⁻³ |
| w (P3 − P1) | — | −9,8·10⁻⁶ |
| Localisation (dichotomie historique − bissection encadrée) | — | −3,1·10⁻⁷ |

Toutes les erreurs de méthode sont inférieures à 2·10⁻⁵ et sans effet sur la quatrième décimale. **Seul le reset modifie la valeur publiée.**

La bissection de la section `conv` est déclarée sur [0,06 ; 0,12]. Pour chaque variante, cet intervalle contient l'unique encadrement trouvé par le balayage.

## 8. Conclusions soumises à arbitrage

1. **AN-1 : réconcilié.**
   - Établi par reproduction : g_F = 0,0763 et g_F^qs = 0,0760 sont produits par le script historique avec r_V = 1 en pratique.
   - Pour le modèle déclaré (r_V = 0,5), g_F ≈ 0,0753 (0,07527 avec le w du script, 0,07526 avec celui de F).
   - La divergence entre les protocoles est très majoritairement due au reset (−1,04·10⁻³) ; l'effet de w est faible mais non nul (≈ −1·10⁻⁵). *(Nuance ajoutée à la validation : la version soumise disait « entièrement ».)*
2. **AN-6 : statut à réexaminer.**
   - Le statut provisoire « estimation historique non reproduite » n'est plus exact : la valeur est reproduite (§ 2), et les signes aux bornes sont vérifiés après coup.
   - Ce qui est désormais établi numériquement :
     - un unique encadrement sur la grille déclarée, avec un multiplicateur critique +1 ;
     - la localisation encadrée des racines (tableau du § 6) ;
     - une non-monotonie constatée.
   - Ne sont toujours pas établis : l'existence analytique, l'unicité et la monotonie.
   - Le texte intégré au manuscrit dit « estimation historique », sans « non reproduite » (§ 9).
3. **AN-3 :** w n'affecte g_F qu'à 10⁻⁵ près. Les deux valeurs de w restent documentées.
4. **AN-2 :** la méthode historique de la période est biaisée d'ordre dt (−1,7·10⁻³ en g_F). L'effet sur g_F est de −9·10⁻⁶.

## 9. Manuscrit

**Intégré et journalisé** (autorisations CS5a) :
- **CS5-E-N13, note de provenance (P-AN1) dans F :** monodromie sans R_V, soit r_V = 1, contre 0,5 déclaré ; correspondance avec le modèle déclaré non établie.
- **CS5-E-N14, méthode effective de la période (P-AN2) dans F :** Euler, pas 0,002, 400 unités de temps, moyenne de 7 intervalles.
- **CS5-E-N15, les deux valeurs de w (P-AN3) dans F :** 0,98006, avec une provenance non établie, et tanh(2,2959) pour les scripts ; effet sur la cinquième décimale de g_K.
- **CS5-D-N06, g_H (P-AN4) dans F :** 0,1285 conservé comme point du balayage historique ; racine recalculée 0,12856 (avec w = 0,98006).
- **CS5-E-N09 à N12, AN-6 :** g_F est une « estimation historique » obtenue par une dichotomie sans contrôle des signes aux bornes. Le texte ne dit plus qu'elle localise un point où ρ = 1. Il ne revendique ni unicité, ni monotonie, ni instabilité pour g > g_F. Sites : F, E (deux sites) et livre II.

**Aucune valeur publiée n'est modifiée.** Les ajouts de nombres dans F sont déclarés à `ctrl_cs5` C5 : constantes des scripts, valeurs déjà publiées, et la racine 0,12856.

**Propositions de mise en cohérence, non appliquées :**
- **P-B1, choix de convention pour g_F :**
  - (a) Conserver 0,0763 et déclarer dans F que ce calcul utilise r_V = 1. Cette valeur est admise par les propositions de E mais exclue du domaine [0,1) du livre I.
  - (b) Adopter 0,0753 (r_V = 0,5, protocole de validation). Seraient touchés :
    - les valeurs de g_F dans F, E et le livre II ;
    - la chaîne des seuils, dont l'ordre g_K < g_F < g_app^{R2} est inchangé ;
    - la phrase « écart d'environ 0,4 % » (+0,95 %, avec g_F^qs > g_F) et l'interprétation de la moyenne qui l'accompagne.
- **P-B2, statut d'AN-6 :** remplacer « estimation historique » par une formulation de ce type : « localisé par bissection encadrée ; un seul encadrement sur la grille déclarée [1,02 g_K ; 0,16], pas 5·10⁻⁴ ; multiplicateur critique +1 ; ρ non monotone en g sur cette grille ». Statut [NUM], sans unicité.
- **P-B3, période au seuil :** corriger « environ 3 à 4 » dans le paragraphe de g_F^qs de F. En g_F, Δ ≈ 4,5.
- **P-B4, période calculée :** indiquer le biais d'ordre dt de la période simulée, ou remplacer la méthode par la résolution de l'équation de E.

## 10. Limites et exclusions

- Aucune étude de bifurcation non linéaire, d'appropriation ni de stabilité hybride n'a été faite. Les sorties B à D du script historique sont archivées sans exploitation.
- Aucune exploration de paramètres hors de r_V et w.
- Aucune obligation mathématique n'a été résolue : existence, unicité et monotonie d'un franchissement restent ouvertes.
- Les quatre configurations sont rapportées intégralement, y compris celles qui s'écartent des valeurs historiques.
- IWS_1, IWS_2, Lean, les tags, les archives G0 et la version anglaise sont inchangés. Le diff local de `lakefile.toml` est préservé.

## 11. Validation et clôture (arbitrages A-CS-28 à A-CS-31)

**Validé** : reproduction historique, configurations P1–P4, comparaison des méthodes de cycle, contrôles du déterminant et de Schur–Jury, balayage spectral, convergence. Les sorties négatives et divergentes sont conservées telles quelles (non-monotonie numérique du rayon spectral, divergence de r_V, biais de période). Aucune observation sur grille n'est présentée comme un résultat analytique.

### 11.1 Grandeurs de référence P4

Script ajouté : `scripts/cs5b_p4_reference.py` (exploitation déterministe de `cs5b_lib`, sans nouveau paramètre, sans balayage) ; sortie `sorties/p4_reference.json`.

| Grandeur (P4 : r_V = 0,5 ; w = 0,98006 ; cycle de E ; M = R_V Φ(Δ), RK4) | Valeur |
|---|---|
| g_F | 0,0752570 (arrondi 0,0753 ; marge à la limite d'arrondi 0,07525 : 7,0·10⁻⁶) |
| encadrement sur la grille [1,02 g_K ; 0,16], pas 5·10⁻⁴ | [0,074796 ; 0,075296], un seul ; signes −1,38·10⁻² / +1,16·10⁻³ |
| multiplicateur critique | +1, réel ; ρ(g_F) − 1 = −6·10⁻¹⁰ ; résidu relatif du det 1,4·10⁻¹⁴ ; Jury cohérent ; pré/post identiques |
| variantes de méthode P4 | 0,0752406 (protocole historique + R_V, arrondi **0,0752**) à 0,0752570 ; écart max 1,6·10⁻⁵ |
| Δ(g_F) ; βΔ ; e^{βΔ} | 4,5449 ; 0,545 ; 1,725 |
| θ⁻ ; θ̄ ; θ_ign ; θ⁺ au seuil | 0,1981 ; 0,2635 ; 0,2673 ; 0,3418 (θ⁻ < θ_ign < θ⁺ : le coefficient ζ − m(√2θ) change de signe sur le cycle) |
| g_F^qs (w = 0,98006, cycle de E, indépendant de r_V) | 0,0759740 (arrondi 0,0760) |
| écart relatif (g_F^qs − g_F)/g_F | **+0,953 %** (protocole historique : −0,42 % avec r_V = 1) |
| non-monotonie de ρ (P4, grille) | décroissances locales vers 0,038 et 0,045–0,046 ; maximum 1,4917 vers 0,1238 ; décroissance jusqu'à 1,4332 en 0,16 |

**Point signalé** : la valeur arrondie 0,0753 est proche de la limite d'arrondi. Le protocole historique complété par R_V (période simulée, Euler) donne 0,0752. Le manuscrit donne 0,0753 conformément à A-CS-28, avec la valeur 0,07526 et la mention explicite de cette sensibilité (F).

### 11.2 Application au manuscrit

| Arbitrage | Sites | Contenu |
|---|---|---|
| A-CS-28 | F (Floquet, hiérarchie), E (dynamique linéaire, gf, hiérarchie, limites), livre II (stabilité du repos, tableau, chaîne) | g_F ≃ 0,0753 sous P4 ; protocole déclaré ; 0,0763 en note de provenance (reproduit ; r_V = 1, w = tanh(2,2959) ; pas une erreur de calcul) ; g_app et g_H signalés comme historiques, non recalculés sous P4 |
| A-CS-29 | F, E, livre II | franchissement détecté sur la grille, encadrement et multiplicateur +1 ; aucune unicité, aucune stabilité/instabilité générale ; non-monotonie numérique non certifiée ; stabilité « pour g_K < g < g_F » et dépassement « g > g_F » restreints aux points de la grille |
| A-CS-30 | F, E, livre II | « environ 3 à 4 » remplacé par Δ(g_F) ≃ 4,54 ; βΔ ≃ 0,55 non petit ; trace de part et d'autre de θ_ign ; justification heuristique et partielle, distinguée d'une estimation d'erreur (absente) |
| A-CS-31 | F (calcul du cycle) | remarque méthodologique : biais de la période simulée (1,1 à 5,7·10⁻³ au pas 0,002 ; 1,7·10⁻³ → 7·10⁻⁴ → 2·10⁻⁴ à g = 0,0763 pour dt/2, dt/4) ; non universel |
| § 6 | F, E, livre II | écart quasi-statique ≈ +1 % (surestimation) ; 0,4 % conservé dans la seule note de provenance de F |

Figures : aucune figure du volume I n'utilise g_F (examen individuel : `figure_trois_seuils.pdf` porte g_c, g_ign, g_H du modèle continu ; `figure_duree_appropriation.pdf` porte T*(g) ; les trois figures du livre III ne concernent pas R2). Aucune donnée de figure modifiée ni régénérée.

Les autres expériences historiques R2 (g_app^{R2} = 0,1632, borne g_H^{R2} > 0,30, parties B–D du script) ne sont pas assimilées à des expériences reproduites sous P4.

### 11.3 Statut des anomalies

- **AN-1** (r_V) : **close** — divergence de protocole reproduite et expliquée ; protocole de référence P4 adopté.
- **AN-6** (seuil historique et franchissement) : **close** — valeur historique reproduite, signes aux bornes vérifiés a posteriori ; franchissement décrit sous P4 sur grille finie. Les obligations ouvertes (existence analytique, unicité, localisation, monotonie, ordre des seuils) restent ouvertes.
