# CS5a — Provenance des résultats numériques de l'interface R2

Complément CS5a demandé lors de la validation partielle de CS5. Volume I, version française. Base : `96cbbaf` (fin de CS3). Aucun commit.

Classement des constats :

- **retrouvé** : l'objet existe dans une source identifiée ;
- **établi** : le constat résulte d'une lecture du code ou d'un recalcul déterministe ;
- **supposé** : le constat est plausible mais aucune sortie archivée ne le confirme ;
- **indisponible** : aucune source n'a été trouvée.

Aucune intégration temporelle et aucune simulation n'ont été exécutées.

## 1. Recherche de la référence `IWS_2@a39c2d2`

| Objet | Constat | Classement |
|---|---|---|
| Dépôt `IWS_2` | Disponible localement : `/Users/lamquiem/Documents/Recherches/IWS_2`. Le dépôt distant est `github.com/bhurpeau/IWS_2`. L'arbre de travail est propre. Il a été lu sans modification. | retrouvé |
| Commit `a39c2d2` | Il s'agit du HEAD : `a39c2d2b6284964134fdb1052e4556ca6ae5eab3`, du 2026-09-01, « New repo IWSV2 ». C'est le commit cité par F. Les commits antérieurs (mars 2026) portent sur d'autres objets. Aucun historique n'a été réécrit. | retrouvé |
| Scripts R2 | `fii11_cycle.py`, `fii12_bands_specificity.py`, `fii1_interface.py`, `fii1_addendum.py` et `fii01_resistance.py` sont identiques octet pour octet à `IWS_1@4240233`. Cela vaut pour tous les `.py` communs. | établi |
| Sorties R2 | Le README cite `fii11_report.json` et `fii12_report.json` comme sorties de référence de F, et des « rapports fii1 » pour E. Aucun de ces fichiers n'existe, ni dans l'historique ni sur le disque. `output_theory/` ne contient que les rapports `fiii*`. | indisponible |
| Rapports `rapports_tomes12/` | `report.json` et `summary.json` concernent les bras X0 (`git_commit` 2bab269), pas l'interface R2. | établi (hors objet) |
| Moteur canonique `iws_core` | `config.py:62` : `relax_V: float = 0.5  # r_V`. `engine.py:305` : `self.V[i] *= cfg.relax_V`. `fii11` et `fii12` n'importent pas `iws_core`. | établi |

**Conclusion.** La référence est retrouvée. Elle n'apporte aucun code R2 nouveau par rapport à `IWS_1` et aucune sortie numérique R2.

## 2. Protocole R2 de la référence (`fii11_cycle.py`)

| Élément examiné | Contenu du code | Classement |
|---|---|---|
| Paramètres | α = 0,45 ; β = 0,12 ; ζ = 0,8 ; γ₀ = 0,25 ; γ₁ = 1,25 ; λ_χ = 0,2 ; κ_Q = 0,6 ; r_χ = 0,8 ; k_χ = 2,5 ; k₃ = 0,5 ; Θ = 1,25 ; r_P = 0,35 | établi ; conformes à la table de F, sauf w et r_V (P-01, P-02) |
| w | `W = tanh(2.2959)` = 0,9799342, alors que F donne 0,98006 (§ 4, AN-3) | établi |
| Règle de saut au Kairos | `th += KQ*chi ; chi *= (1-RCHI) ; p *= RP`. Aucune règle sur v ; l'état x = v = 0 n'est pas modifié. | établi |
| Calcul de la période (`rest_cycle`) | Euler explicite, dt = 0,002, régime transitoire de 400 unités de temps. Δ est la moyenne des 8 derniers intervalles entre Kairos. χ* et θ̄ sont aussi des moyennes sur le cycle simulé. Le calcul ne résout aucune équation scalaire. | établi |
| Construction de la monodromie (`floquet_rest`) | Convergence sur 60 Kairos, puis intégration d'une seule période de l'équation variationnelle (x, v). Matrice A = [[0, 1], [ζ − m(√2\|θ\|), −(γ₀ + γ₁√2\|θ\|)]]. Mise à jour `M = M + dt*(A@M)` (Euler explicite, dt = 0,002). Au Kairos final, M n'est multipliée par aucune matrice R_V. | établi |
| Multiplicateurs | `max(abs(eigvals(M)))` ; le signe du multiplicateur critique n'est pas enregistré | établi |
| Localisation de g_F | Dichotomie de 16 pas sur [1,02 g_K ; 0,16], avec la règle `μ_max(mid) > 1 → hi`. Le signe aux bornes n'est pas vérifié. Largeur finale : environ 1,9·10⁻⁶. | établi |
| Localisation de g_F^qs | Dichotomie de 18 pas sur θ̄(g) = θ_ign, avec θ_ign = τ_ign/√2 | établi |
| Balayage des franchissements | Il n'existe aucun balayage de μ_max en g. La seule boucle sur g (0,05 ; 0,08 ; 0,10 ; 0,16) concerne Δ et θ̄. | établi (absence) |
| Sorties correspondant aux valeurs publiées (g_F = 0,0763 ; g_F^qs = 0,0760 ; Δ ≈ 3 à 4 ; table θ̄) | La note `NOTE_FII11_CYCLE.md` d'IWS_1 reprend les mêmes valeurs. Aucune sortie brute n'est archivée. | indisponible (sorties) ; supposé (production des valeurs par ce script) |

## 3. Comparaison des protocoles

| Aspect | Protocole déclaré (E, F) | Code de référence (`fii11`, identique dans IWS_1 et IWS_2) | Moteur canonique (`iws_core`) |
|---|---|---|---|
| Saut de vitesse | E, modèle linéaire : δv⁺ = r_V δv⁻, matrice R_V. Table de F : r_V = 0,5. | Aucun ; r_V = 1 en pratique | `V *= relax_V`, avec relax_V = 0,5 |
| Saut au repos (θ, χ, p) | E (interface R2) et livre II : θ⁺ = θ⁻ + κ_Qχ⁻, χ⁺ = (1 − r_χ)χ⁻, p⁺ = r_P p⁻ | identique | sans objet (bras X0) |
| Monodromie | 𝓜_g = R_V Φ(Δ) ; det 𝓜_g = r_V exp(−γ₀Δ − √2γ₁κ_Qχ*/β) | Φ(Δ) seule, Euler ; det ≈ exp(−γ₀Δ − √2γ₁κ_Qχ*/β) | sans objet |
| Période | Une solution positive de la condition de retour (CS5-E-N01) | Moyenne de 8 intervalles simulés | sans objet |
| Seuil g_F | ρ_sp(𝓜_{g_F}) = 1 | Dichotomie sur μ_max(Φ(Δ)) | sans objet |
| w | 0,98006 | tanh(2,2959) = 0,979934 | sans objet |

**Ce que la divergence change et ne change pas.**

- Sur le repos, v = 0 : la réinitialisation de v n'affecte ni le cycle, ni Δ, ni χ*, ni θ̄, ni g_K, ni g_F^qs. Elle n'affecte que la monodromie, donc μ_max et g_F. **Établi** par la structure des règles de saut.
- Le code correspond au modèle linéaire de E avec r_V = 1. Cette valeur est admise par les hypothèses des propositions de E (0 ≤ r_V ≤ 1) mais exclue du domaine du noyau du livre I (r_V ∈ [0,1), l. 641). Le code diverge en outre de la valeur r_V = 0,5 déclarée dans la table de F. Il ne contredit pas les identités analytiques de E, qui restent valables pour r_V = 1.
- On ne peut pas savoir, sans calcul, si g_F = 0,0763 vaut aussi pour r_V = 0,5. Ce calcul exige une intégration temporelle, non autorisée. La valeur n'est ni réfutée, ni reproduite pour le modèle déclaré.
- L'accord de 0,4 % entre g_F et g_F^qs ne discrimine pas les deux conventions : g_F^qs ne dépend pas de r_V.

## 4. Valeurs numériques dont la provenance est affectée

| Valeur | Sites | Effet de CS5a |
|---|---|---|
| g_F = 0,0763 | F l. 537, 1282 ; E l. 1824, 2059, 2207, 2234 ; livre II l. 1193 | Divergence de protocole (r_V) ; sortie absente ; non vérifiable actuellement (AN-1) |
| μ_max(g_F) = 1, multiplicateur ±1 | F, E | Dépend de r_V ; signe non enregistré par le code |
| Écart g_F^qs / g_F ≈ 0,4 % (README : 0,393 %) | F, E | g_F^qs est indépendant de r_V ; l'écart hérite de la divergence sur g_F |
| Hiérarchie g_K < g_F < g_app^{R2} < 0,30 < g_H^{R2} | F l. 1317 ; E ; livre II | Le maillon g_F hérite d'AN-1 ; la hiérarchie est marquée [NUM] |
| « Un seul franchissement observé » | E et livre II (avant CS5a) | Aucun balayage n'existe (AN-6) ; la formulation est retirée |
| Δ ≈ 3 à 4 ; table θ̄ | F, E | Code identifié (simulation) ; sortie absente ; indépendants de r_V |
| g_K = 0,03608 | E l. 936, 1310, 2053 ; F l. 1291 | Formule close ; dépend de w (AN-3) |
| g_c, c₁, c₂, R1 = 0,0913 | D, E, F | Formules closes ; dépendent faiblement de w (AN-3) |

## 5. Conclusions

### AN-1 — Convention r_V (majeur)

- **Établi.** Le code de référence calcule la monodromie sans R_V, soit r_V = 1 en pratique, alors que F déclare r_V = 0,5 et que le moteur canonique utilise relax_V = 0,5.
- **Supposé.** g_F = 0,0763 a été produit par ce code ; aucune sortie ne le confirme.
- **Indisponible.** g_F pour r_V = 0,5.
- Aucune conclusion n'est tirée sur la justesse de 0,0763. Le modèle analytique de E, les paramètres de F et les valeurs publiées sont inchangés.
- Une note de manuscrit est **proposée, non appliquée** (§ 6). La reproduction ciblée est soumise à arbitrage (§ 7).

### AN-2 — Méthode de calcul de Δ

- **Établi.** IWS_2 utilise la même méthode qu'IWS_1 : simulation par Euler jusqu'à convergence, puis moyenne des 8 derniers intervalles. Ce n'est pas une résolution scalaire.
- La méthode d'IWS_1 est attribuée à IWS_2 sur constat d'identité des fichiers, non par défaut.
- La caractérisation analytique de la période (une solution positive de la condition de retour, `prop:E-existence-cycle-R2`) reste distincte de la méthode numérique.
- Le retrait de « Une résolution scalaire fournit » est maintenu (CS5-E-N01).
- Une description de la méthode dans F est possible mais n'a pas été ajoutée ; elle est laissée à l'arbitrage.

### AN-3 — Valeur de w

Recalcul déterministe, bibliothèque standard :

| w | Origine | g_K | g_c | c₁ | R1 (transport) | ρ/(ηw) |
|---|---|---|---|---|---|---|
| 0,98006 | F, livre II, D ; docstring de `fii01` ; README d'IWS_2 | 0,03607467 | 0,0327239 | −2,177911 | 0,091261 | 0,051017 |
| tanh(2,2959) = 0,9799342 | Scripts R2 (`W`) | 0,03607930 | 0,0327281 | −2,177631 | 0,091273 | 0,051024 |
| tanh(2,300) = 0,9800964 | Source supposée par le README | 0,03607333 | 0,0327226 | −2,177992 | 0,091258 | 0,051015 |

- Les deux valeurs de g_K se distinguent à 5 décimales : 0,03607 contre 0,03608. Le manuscrit imprime 0,03608, qui correspond à l'arrondi du calcul avec le w des scripts. Le README d'IWS_2 imprime 0,0360747, calculé avec w = 0,98006.
- Cette concordance d'arrondi n'est pas utilisée pour inférer une provenance.
- Le README signale lui-même l'incohérence : « w = 0.98006 : aucune des racines exactes ne le donne ; source probable x_A arrondi à 2.300 ».
- Les deux valeurs de w sont conservées avec leur provenance. Aucune n'est modifiée dans le manuscrit.
- **Observation incidente.** Le README donne « transport R1 = 0.09108 ». Aucune des trois valeurs de w ne reproduit ce nombre par la forme close (0,09126 à 0,09127). Le manuscrit imprime 0,0913, conforme au recalcul (C-07). Le nombre du README reste non expliqué ; aucune modification n'est faite.

### AN-4 — g_H

- 0,1285 est le point de grille du balayage historique où la plus grande partie réelle s'annule à la précision affichée. 0,12856 est la racine recalculée de la condition spectrale (R-03b).
- F dit désormais « la valeur du balayage » (CS5-D-N02). Le manuscrit ne qualifie pas ce point de bifurcation de Hopf établie : seule la condition spectrale est démontrée, et le coefficient de Lyapunov n'est pas calculé.
- Aucune valeur n'a été changée. L'adoption éventuelle de 0,1286 reste soumise à arbitrage.

### AN-5 — « Écart < 0,5 % » (T*)

- Les données brutes de `fii01` sont introuvables dans IWS_1 et IWS_2.
- Sur les valeurs arrondies au dixième, l'écart affiché atteint 0,81 %. Les écarts réels restent compatibles avec la borne, par exemple 12,24 contre 12,26. Les valeurs arrondies ne permettent donc ni de vérifier ni d'infirmer la borne historique : ce n'est pas une réfutation.
- La formulation est qualifiée dans D, F et le livre II (CS5-D-N03 à N05). La valeur 0,5 % est conservée, attribuée au compte rendu historique.

### AN-6 — « Un seul franchissement observé »

- **Établi.** Ni IWS_1 ni IWS_2 ne contient de balayage de μ_max en g. La dichotomie présuppose un changement de signe aux bornes sans le vérifier ; elle ne documente pas le nombre de franchissements.
- Les trois sites ont été réexaminés :
  - F : CS5-E-N09 ne reprend pas la formulation ;
  - E l. 1616 et livre II l. 1196 : la phrase est remplacée. g_F localise un point où le rayon spectral atteint 1 ; l'existence, l'unicité et la monotonie ne sont pas établies (CS5-E-N10, N12) ;
  - E l. 1921 : « g > g_F signifie, au-delà du franchissement observé numériquement, que le repos est instable » supposait un franchissement effectif et la monotonie. Le texte dit désormais que l'instabilité n'en découle pas pour tout g > g_F (CS5-E-N11).
- Les questions ouvertes de E et de F sont inchangées : existence, unicité et localisation d'un franchissement spectral, et monotonie du rayon spectral.
- Ces corrections remplacent trois formulations validées en CS2 (CS2-E-E12, E16, E24). Le contrôle `ctrl_cs2` les signale absentes ; `ctrl_cs5` classe cet écart (CS5_rapport.md, § 5).

### AN-7 — Codes « L »

- Aucun tableau à codes « L » n'existe dans le volume I (FR ou EN), dans la copie antérieure `~/Downloads/IWS_Volume_I__FR_` (2026-09-28), ni dans les notes et rapports d'IWS_1 et d'IWS_2.
- Le signalement n'a d'origine que dans `CS1_rapport.md` (point 3) et `CS1_inventaire_complementaire.csv` (CS1-D03), qui ne citent aucune source.
- **Clos : non confirmé.** Aucun tableau n'est créé.

### AN-8 — Éléments manquants

| Élément | Résultats concernés | Vérifiable sans sortie archivée ? |
|---|---|---|
| `fii11_report.json` (cité par le README d'IWS_2) | g_F, g_F^qs, Δ, θ̄, g_app^{R2}, g_H^{R2} | g_F^qs et θ̄ sont vérifiables par arithmétique sur les valeurs affichées ; g_F, Δ et g_app ne le sont pas |
| `fii12_report.json` (cité par le README) | Bandes de phase, amorçage, spécificité | non vérifiable |
| Rapports `fii1` (cités par le README pour E) | Paysage C, g_H, continuation | Racines et spectres recalculés ; balayage non vérifiable |
| Rapports `fii01` | T* prédit/mesuré ; écart < 0,5 % | Prédiction recalculable ; mesures et borne non vérifiables |
| Balayage de 281 points (branche résistante) | Continuation, localisation de g_H | Points isolés recalculés ; balayage non vérifiable |
| Données de monodromie (toute convention) | μ_max, g_F, signe du multiplicateur critique | non vérifiable |
| Source des déficits de (S) | 5,5·10³ ; 2,2·10³ ; 1,027 ; 1,12 | non vérifiable |
| Sources des 2 figures PDF du livre II | Figures du livre II | non vérifiable |

Aucune provenance n'est inventée. Le détail par résultat figure dans la colonne `categorie_CS5a` de `CS5_resultats_numeriques.csv`.

## 6. Corrections du manuscrit

**Appliquées.** Elles relèvent des modifications autorisées et sont journalisées :

- AN-5, qualification de la borne : D (CS5-D-N03), F (CS5-D-N04), livre II (CS5-D-N05) ;
- AN-6, retrait de « un seul franchissement observé » et lecture de g > g_F : E (CS5-E-N10, N11), livre II (CS5-E-N12).

Aucune valeur numérique n'est modifiée ou supprimée. Aucun label n'est ajouté ou retiré. La table des énoncés et le modèle analytique de E sont inchangés.

**Proposées, non appliquées.** Elles sont soumises à arbitrage :

- **P-AN1.** Ajouter à F (`annexe-num-floquet`) une note de provenance :

  > « La valeur \(g_F\) provient d'un calcul dont la sortie n'est pas archivée. Le script de référence identifié intègre la monodromie sans appliquer la réinitialisation \(R_V\) aux Kairos, soit \(r_V=1\), alors que la table des paramètres déclare \(r_V=0{,}5\). La correspondance de \(g_F\) avec le modèle déclaré n'est donc pas établie. »

  Variante : indiquer \(r_V=1\) pour ce seul calcul. Cette variante modifie le protocole déclaré et exige un arbitrage explicite.
- **P-AN2.** Décrire dans F la méthode de calcul de Δ : simulation jusqu'à convergence et moyenne de 8 intervalles, distinguée de la caractérisation analytique.
- **P-AN3.** Mentionner dans F la double valeur de w (0,98006 déclarée ; tanh(2,2959) dans les scripts) et sa conséquence sur la cinquième décimale de g_K.
- **P-AN4.** Conserver 0,1285 avec la mention « point du balayage », ou adopter 0,1286, racine recalculée (livre II, D, E, F).

## 7. Protocole de reproduction ciblée proposé (non exécuté)

Ce protocole n'est soumis à arbitrage que parce que la référence ne contient aucune sortie. Il constitue une nouvelle expérimentation et n'a pas été lancé.

1. **Cadre.**
   - Copier `fii11_cycle.py` depuis `IWS_2@a39c2d2` (sha du fichier consigné) dans un répertoire dédié, par exemple `audits/CS/CS5/repro/`.
   - Ne modifier aucune source historique.
   - Environnement épinglé : Python et numpy, versions consignées.
2. **R0, réexécution à l'identique.** Exécuter le script inchangé (r_V = 1 en pratique, w = tanh(2,2959), Euler, dt = 0,002) et archiver la sortie.
   - Critère : retrouve-t-on g_F = 0,0763, g_F^qs = 0,0760, Δ et la table θ̄ ?
   - Cette étape établit ou infirme la provenance supposée.
3. **R1, monodromie déclarée.**
   - Même cycle ; au Kairos final, appliquer M ← R_V M avec R_V = diag(1, r_V).
   - Valeurs : r_V ∈ {0,5 ; 1}, et w ∈ {0,98006 ; tanh(2,2959)}.
4. **Contrôles analytiques**, pour chaque g calculé :
   - résidu relatif de det M par rapport à r_V exp(−γ₀Δ − √2γ₁κ_Qχ*/β) ;
   - cohérence du critère de Jury |tr M| < 1 + det M avec μ_max < 1 ;
   - signe du multiplicateur dominant.
5. **Balayage déclaré.**
   - g sur [1,02 g_K ; 0,16] au pas de 10⁻³ (environ 124 points), pour chaque r_V.
   - Enregistrer μ_max(g), son signe, et le nombre et la position des changements de signe de μ_max − 1.
   - Dichotomie seulement à l'intérieur des intervalles d'encadrement constatés.
6. **Convergence numérique.**
   - dt ∈ {0,002 ; 0,001 ; 0,0005}.
   - Comparaison avec RK4 pour (θ, χ, p) et M, avec instant du Kairos localisé par interpolation.
   - Critère : stabilité de g_F à 10⁻⁴.
7. **Sortie.** Rapport JSON contenant :
   - paramètres, r_V, w, dt et méthode ;
   - Δ, χ*, θ̄ ;
   - μ_max sur la grille et g_F ;
   - résidus de det ;
   - sha du script et de l'environnement.

   Le rapport est consigné dans `CS5_resultats_numeriques.csv` sous la catégorie « reproduction effective ».
8. **Décision, hors protocole.**
   - Si R0 reproduit 0,0763 et que R1 avec r_V = 0,5 donne une valeur différente, la divergence est confirmée. Le choix entre déclarer r_V = 1 pour ce calcul et remplacer la valeur relève alors d'un arbitrage scientifique.
   - Aucun résultat de la reproduction ne doit être reporté automatiquement dans le manuscrit.

Coût estimé : quelques minutes de calcul. Aucun accès réseau n'est nécessaire.

## 8. Limites

- Aucune simulation et aucune intégration temporelle n'ont été effectuées.
- Les constats « établi » reposent sur la lecture du code et sur des formules closes ; ils ne portent pas sur la justesse des valeurs simulées.
- La provenance de g_F reste supposée.
- Les dépôts `IWS_1`, `IWS_2` et `IWS_minimality_package` ont été lus sans modification. Lean, les tags historiques, les archives G0 et la version anglaise sont intacts. Le diff local de `lakefile.toml` est préservé.

## 9. Complément de clôture (CS5, après validation de CS5b)

*Complément ajouté à la clôture de CS5 ; les sections 1 à 8 ci-dessus sont conservées dans leur état validé.*

- **Reproduction effective.** Le protocole de la section 7, non exécuté en CS5a, a été exécuté en CS5b sous une forme élargie (quatre configurations P1–P4 ; `CS5b/CS5b_rapport.md`). Le script historique, réexécuté à l'identique, produit g_F = 0,07629036 et g_F^qs = 0,07595598 : les valeurs publiées 0,0763 et 0,0760 sont **reproduites**. La provenance « supposée » de la section 6 (AN-1) est désormais **établie par reproduction**.
- **AN-1 — close** (A-CS-28). La divergence de r_V est confirmée : avec le reset déclaré (r_V = 0,5) et w = 0,98006, g_F = 0,07526. Le protocole P4 devient la référence du volume I consolidé (g_F ≃ 0,0753) ; 0,0763 est conservé en note de provenance de F comme résultat reproduit d'un protocole effectif r_V = 1, et non comme une erreur de calcul.
- **AN-6 — close** (A-CS-29). Les signes aux bornes de la dichotomie historique sont vérifiés a posteriori. Sous P4, un seul changement de signe de ρ − 1 est détecté sur la grille déclarée [1,02 g_K ; 0,16], pas 5·10⁻⁴, encadré dans [0,07480 ; 0,07530], multiplicateur critique +1 réel. Le rayon spectral n'est pas monotone sur la grille. Unicité, absence d'autres franchissements, localisation analytique et monotonie restent ouvertes.
- **AN-2** (méthode de Δ) : traité par A-CS-31 (remarque méthodologique dans F) ; la méthode de référence P4 résout l'équation de E.
- **AN-3** (w) : effet de w sur g_F faible mais non nul (≈ −1·10⁻⁵) ; P4 adopte w = 0,98006.
- **AN-4, AN-5, AN-7, AN-8** : inchangés depuis la validation de CS5a.
- **Toujours non vérifiables** : g_app^{R2} = 0,1632, la borne g_H^{R2} > 0,30, g_ign, les bandes de phase, les déficits de (S), les tables T* et θ̄ au-delà des valeurs publiées (données brutes absentes) ; les parties B–D du script historique ont été exécutées (réexécution à l'identique) mais non exploitées, et ne sont pas assimilées à des résultats reproduits sous P4.
