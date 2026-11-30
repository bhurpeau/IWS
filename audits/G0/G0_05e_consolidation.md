# G0.5e — Consolidation des décisions G0.5

**Statut : validée et clôturée le 30/11/2026** (§ 10). Architecture du § 1 validée ; INC-01 et INC-02 résolues par D-B4-COMPL et D-C-COMPL.

G0.5e consolide les décisions rendues de G0.5a à G0.5d. Ce n'est pas une phase d'arbitrage : aucune décision n'est prise ni rouverte, aucune relation scientifique n'est créée. Les manuscrits, figures, preuves compagnons, Lean et dépôts connexes ne sont pas modifiés ; les macros de G0.6 ne sont pas engagées.

## 1. Sources et méthode

- **Référentiel :** références figées (`reference_305`, `reference_E`, `reference_F`) ; journal `notations/decisions_G05.yaml` (50 entrées à la clôture : 45 décisions et compléments, dont D-B4-COMPL et D-C-COMPL consignés en G0.5e, et 5 clôtures de sous-phase ; le libellé « 46 décisions et compléments » du dossier G0.5d § 21 a été corrigé : 46 était le nombre d'entrées avant CLOTURE-G05d) ; dossiers G0.5a à G0.5d et leurs compléments ; réserves et contrôles associés.
- **Source de la consolidation :** `notations/consolidation_G05e.yaml`. Chaque élément y cite au moins une décision du journal. Les éléments sont traités dans l'ordre de dépendance des décisions (S, puis B, C, D) ; un complément ou une correction ultérieure s'ajoute à la décision qu'il précise.
- **Application :** `notations/scripts/consolidate_G05e.py --apply`, depuis l'état committé de clôture de G0.5d (`a91de65`) ; le script refuse un registre déjà consolidé.
- **Choix de consolidation, soumis à validation :**
  1. Les champs historiques du registre (`designation`, `notations`, `statut_definition`, `motif_statut`, `definition`, `selecteurs`…) ne sont **pas** modifiés. Les désignations de référence, les notations cibles et les requalifications de statut sont portées dans un bloc distinct `consolidation_G05`. Raisons : l'historique reste lisible ; la table générée (`crosswalk.csv`), qui reprend les désignations du registre, ne change que là où une décision l'a explicitement prévu (X037) ; le plan réserve à G0.6 l'état canonique du registre.
  2. `notation_canonique` reste vide (règle de G0.2, validée par `link_registry.py`) : la notation cible n'est pas encore canonique.
  3. `statut_definition` décrit la source ; tant que les manuscrits ne sont pas modifiés, les statuts AMBIGUOUS et UNDEFINED dont la requalification est décidée (S1, S3, S4, S5) sont conservés, et la requalification est inscrite comme élément `statut_definition` du bloc.

## 2. Registre sémantique consolidé

`notations/registry.yaml` : bloc `consolidation_G05` ajouté à **177 objets** (volume I : 122 ; volume II : 51 ; compagnons : 4), soit tous les objets cités par le journal ou par une collision, plus les constructions qui dépendent d'une notation renommée (propagation de C1). Chaque bloc contient : les décisions et collisions qui touchent l'objet, et des éléments typés.

| Catégorie | Éléments |
|---|---|
| designation_reference | 14 |
| notation_historique | 42 |
| notation_cible | 42 |
| statut_definition | 5 |
| type_portee | 54 |
| distinction | 7 |
| correspondance_etablie | 74 |
| correspondance_candidate | 49 |
| correspondance_indeterminee | 6 |
| rapprochement_non_instruit | 5 |
| derogation | 3 |
| lean | 9 |
| reserve | 8 |
| difficulte_documentee | 2 |

- 320 éléments : 201 tirés des décisions, 119 restitués de la table (statuts existants des relations, X037 compris).
- **Relations intra requalifiées (S2) :** I.R2.INTERFACE_VARIABLE → I.H.FAST_INTERFACE (correspondance fonctionnelle candidate) ; I.F.INTERFACE_MEMORY → I.H.MEMORY_CONTENT et I.III.SLOW_MEMORY → I.F.INTERFACE_MEMORY (correspondance candidate) ; ajout I.III.SLOW_MEMORY → I.H.MEMORY_CONTENT (candidate). Type historique `homonyme_a_instruire` remplacé ; révision G0.5e inscrite ; source d'origine conservée.
- **Distinctions demandées**, toutes présentes comme catégories : identifiant stable (inchangé), notation historique, notation cible, type et portée, correspondances établies, candidates et indéterminées, rapprochements non instruits, dérogations motivées, correspondances Lean.

**Reports sans objet au registre** (portées locales du volume II, consignées dans la section `sans_objet` de la source) :

- volume II : portée locale de X, G, T et de la sélection S (proposition orbitale, l. 769–790) et de ρ, r (contre-exemple, l. 440) ; réemplois N0 sans objet au registre (CLOTURE-G05b, B9).
- volume II l. 448 : distinction « historicité observable ⇒ défaut de factorisation ou de détermination du quotient » : statut notationnel cible, sémantique inchangé, scientifique provisoire (programme de théorème) ; sans objet dédié au registre (B0).

### 2.1 Désignations de référence

| Décisions | Objet | Désignation |
|---|---|---|
| B3 | II.HYB.AMBIENT_CLASS | classe ambiante |
| B3 | II.MOR.AMBIENT_CATEGORY | catégorie ambiante à granularité G |
| B1 | II.PRES.OPACITY_FIBRE_READOUT | fibre d'opacité complète |
| B1 | II.OPAC.OPACITY_FIBRE | fibre d'opacité admissible au flot |
| S6, C6 | II.DEPTH.DEPTH_RANK | profondeur événementielle (comptée en nombre de Kairos) |
| S1, C2 | I.III.REALIZATION_SPACE | domaine déclaré de réalisations soumises à comparaison observationnelle |
| C1, C2 | I.III.READING | résolution d'observation |
| S1, C2 | I.G.REALIZATION_SPACE | domaine déclaré de réalisations soumises à comparaison observationnelle |
| S3 | I.I.OBSERVATION_DISTANCE | distance déclarée sur \mathcal Y_𝔯, locale à l'extinction approchée, non canonique |
| S4, D-A1 | I.K.CLASS_RESPONSE | application globale de réponse sur 𝔅 |
| D-A3 | I.H.CONTENT_SPACE | espace des contenus survivants |
| C4, C4-COMPL | I.K.PRESENTATIONS | présentation état–loi (sens général de « présentation » conservé) |
| S6, C6 | I.L.SEPARABILITY_DEPTH | profondeur de séparabilité |
| C5 | I.CORE.STRUCTURAL_HISTORICITY | non-commutativité des Kairos |

## 3. Table des relations

- **Seul changement :** X037 (I.L.SEPARABILITY_DEPTH / II.DEPTH.DEPTH_RANK) UNK, indéterminée, faible → **DIST, établie, haute** (S6, C6), dans `crosswalk_relations.yaml` ; `crosswalk.csv` régénéré par `build_crosswalk.py`.
- [CTRL] `crosswalk.csv` diffère de `reference_E` sur la seule ligne X037. Aucune autre relation requalifiée.
- Fichiers dérivés de G0.3 régénérés en conséquence : `coverage_by_object.csv` (2 lignes, X037) et `crosswalk_summary.json` (décomptes DIST 10 → 11, UNK 3 → 2). `reference_E` est intacte.

## 4. Catalogue des collisions

**Corrections documentaires validées**, appliquées en place et tracées dans `corrections_G05e` (ancienne valeur conservée ; `reference_F` intacte) :

| Collision | Champ | Décisions | Correction |
|---|---|---|---|
| COL-X-02 | justification | D-B2, CLOTURE-G05d | le volume I emploie x_A (coordonnée scalaire de la source, livre II l. 167 ; annexes D l. 45, E l. 40, F l. 119–122), non X_A ; X_A n'existe qu'au volume II (fibre d'organisation) |
| COL-SYN-04 | symboles | D-C | lignes du livre I corrigées : \mathfrak G_N l. 165, 168 ; \mathcal G_N l. 764 (au lieu de 154, 168, 761) |
| COL-D-01 | justification | D-B1 | les domaines D des annexes J (D := D_r ⊆ Q, domaine de paramètres) et K (D ⊆ X × Γ) ne sont pas lus dans le cadre des exécutions hybrides ; aucun n'est un ensemble de saut |
| COL-R-01 | impact_lean | D-B2 | rP désigne en Lean le coefficient de réinitialisation r_P (9 fichiers), non la norme de trace ; la norme r = ‖τ‖ apparaît comme paramètre de AnnexC/ScalarSystem.lean |

Pour COL-X-02, la phrase erronée est remplacée ; pour COL-D-01, la précision est ajoutée à la justification.

**État de chaque collision** (`etat_G05e`, 65 / 65) : arbitrage rendu ; intervention restante ; difficulté scientifique.
- **Interventions à appliquer en G0.7 :** 29 collisions, chacune avec ses décisions : COL-RHO-01, COL-RHO-07, COL-RHO-08, COL-X-01, COL-PRES-01, COL-FIB-01, COL-SIG-01, COL-OME-01, COL-VTH-01, COL-SSTRUCT-01, COL-RESP-02, COL-RESP-03, COL-EQ-01, COL-HIST-01, COL-DEPTH-01, COL-C-01, COL-D-01, COL-Q-02, COL-S-01, COL-THETA-01, COL-U-01, COL-SYN-03, COL-SYN-04, COL-SYN-05, COL-SYN-08, COL-SYN-09, COL-SYN-10, COL-HYB-01, COL-SUPP-01.
- **Documentaires seulement (G0.5e, G0.6) :** 36 collisions.
- **Difficultés scientifiques documentées, non résolues :** 10 collisions.

| Collision | Difficulté |
|---|---|
| COL-SSTRUCT-01 | hypothèse topologique de l'annexe H l. 594, contrôle en G0.7 (D-A3) |
| COL-RESP-03 | R-G0-23 |
| COL-EQ-01 | rapport entre H-EXEC et égalité des domaines admissibles non établi ; X028, X029 candidates (D-A4) |
| COL-DEPTH-01 | R-G0-18 |
| COL-CHI-01 | correspondance χ R2 ↔ χ H–K candidate ; R-G0-19 (S2, D-A3) |
| COL-S-01 | correspondance des mémoires candidate ; R-G0-19 (S2, D-A3) |
| COL-THETA-01 | identité exacte θ (D–F) ↔ θ_D (C) conditionnelle (D-A2) |
| COL-SYN-08 | R-G0-16 |
| COL-HYB-01 | R-G0-15 ; R-G0-22 |
| COL-SUPP-01 | R-G0-20 |

Niveaux historiques inchangés (N0 4, N1 18, N2 31, N3 8, N4 4 ; COL-DEPTH-01 reclassée en G0.5a). Le fichier dérivé `audits/G0/G0_04_collisions/collisions.csv` reprend les trois justifications et symboles corrigés ; ses colonnes de niveau sont inchangées.

## 5. Notations cibles et dérogations

### 5.1 Notations cibles (à appliquer en G0.7)

| Décisions | Objet | Notation historique | Notation cible |
|---|---|---|---|
| B5, B5-NOT | II.OPAC.SELECTION_MARGIN | q (nœud du bloc du premier franchissement, l. 1262–1286) | j_0 — nœud fixé du bloc du premier franchissement (17 occurrences, l. 1262–1286) ; j reste la variable de parcours ; q, q_0 conservés pour le paramètre de protocole ; rattachement de la forme générique \operatorname{mar}_q^{(r)} (l. 1265) au périmètre des 17 occurrences à vérifier en G0.7 |
| C1 | I.G.OBS_EQUIVALENCE | X\sim_{\mathfrak B,\rho}Y ; \mathfrak X/{\sim_{\mathfrak B,\rho}}, [X]_{\mathfrak B,\rho} | X\sim_{\mathfrak B,\mathfrak r}Y ; \mathfrak X/{\sim_{\mathfrak B,\mathfrak r}}, [X]_{\mathfrak B,\mathfrak r} |
| C1 | I.G.OBS_SPACE | \mathcal Y_\rho | \mathcal Y_{\mathfrak r} |
| C1 | I.G.PATH_READING | \omega_\rho:\operatorname{Exec}\to\mathcal Y_\rho, \omega_\rho^{\mathrm{fin}} | \omega_{\mathfrak r}:\operatorname{Exec}\to\mathcal Y_{\mathfrak r}, \omega_{\mathfrak r}^{\mathrm{fin}} |
| C1 | I.G.RESOLUTION | \mathcal Y_\rho ; \tau_\rho:\mathfrak X\to\mathcal Y_\rho ; \omega_\rho:\operatorname{Exec}\to\mathcal Y_\rho, \omega_\rho^{\mathrm{fin}} | \mathcal Y_{\mathfrak r} ; \tau_{\mathfrak r}:\mathfrak X\to\mathcal Y_{\mathfrak r} ; \omega_{\mathfrak r}:\operatorname{Exec}\to\mathcal Y_{\mathfrak r}, \omega_{\mathfrak r}^{\mathrm{fin}} |
| C1 | I.G.RESOLUTION_REFINEMENT | \rho_1\preceq\rho_2 ; (\mathfrak B_1,\rho_1)\preceq(\mathfrak B_2,\rho_2) ; \pi_{21} | \mathfrak r_1\preceq\mathfrak r_2 ; (\mathfrak B_1,\mathfrak r_1)\preceq(\mathfrak B_2,\mathfrak r_2) ; \pi_{21} |
| C1 | I.G.SUFFICIENT_SUMMARY | Z_{\mathfrak B,\rho}:\mathfrak X\to\mathcal Z ; Z(X)=Z(Y)\Rightarrow X\sim_{\mathfrak B,\rho}Y | Z_{\mathfrak B,\mathfrak r}:\mathfrak X\to\mathcal Z ; Z(X)=Z(Y)\Rightarrow X\sim_{\mathfrak B,\mathfrak r}Y |
| C1 | I.G.SUFFIX_TRANSPORT | \mathcal R^\rho_{\Phi_{\mathcal H_0}(X)}(\mathcal H)=\mathcal R_X^{\rho,\mathrm{fin}}(\mathcal H_0\cdot\mathcal H;\cdot) | \mathcal R^{\mathfrak r}_{\Phi_{\mathcal H_0}(X)}(\mathcal H)=\mathcal R_X^{\mathfrak r,\mathrm{fin}}(\mathcal H_0\cdot\mathcal H;\cdot) |
| C1 | I.G.TERMINAL_READING | \tau_\rho:\mathfrak X\to\mathcal Y_\rho | \tau_{\mathfrak r}:\mathfrak X\to\mathcal Y_{\mathfrak r} |
| C1 | I.H.APPROPRIATION_SET | A_{\mathcal P,\rho} ; \partial A_{\mathcal P,\rho} | A_{\mathcal P,\mathfrak r} ; \partial A_{\mathcal P,\mathfrak r} |
| C1 | I.I.OBSERVATION_DISTANCE | d_\rho | d_{\mathfrak r} |
| C1 | I.III.ACCESSIBILITY | \operatorname{Acc}_{\mathfrak B,\rho}(X)=\{\mathcal R_X^\rho(\mathcal H);\mathcal H\in\mathfrak B\} | \operatorname{Acc}_{\mathfrak B,\mathfrak r}(X)=\{\mathcal R_X^{\mathfrak r}(\mathcal H);\mathcal H\in\mathfrak B\} |
| C1 | I.III.READING | \rho | \mathfrak r |
| C1 | I.III.RESPONSE_EQUIVALENCE | X\sim_{\mathfrak B,\rho}Y\iff\forall\mathcal H\in\mathfrak B,\ \mathcal R_X^\rho(\mathcal H)=\mathcal R_Y^\rho(\mathcal H) | X\sim_{\mathfrak B,\mathfrak r}Y\iff\forall\mathcal H\in\mathfrak B,\ \mathcal R_X^{\mathfrak r}(\mathcal H)=\mathcal R_Y^{\mathfrak r}(\mathcal H) |
| C1 | I.III.SEPARATING_HISTORY | \mathcal H\in\mathfrak B,\ \mathcal R_X^\rho(\mathcal H)\neq\mathcal R_Y^\rho(\mathcal H) | \mathcal H\in\mathfrak B,\ \mathcal R_X^{\mathfrak r}(\mathcal H)\neq\mathcal R_Y^{\mathfrak r}(\mathcal H) |
| C1 | I.K.PRESENTATIONS | \mathcal R^\rho_{\mathrm{pl}}, \mathcal R^\rho_{\mathrm{fig}} | \mathcal R^{\mathfrak r}_{\mathrm{pl}}, \mathcal R^{\mathfrak r}_{\mathrm{fig}} |
| C1 | I.L.SEPARABILITY_DEPTH | \ell_{c,\mathfrak B,\rho}(X,Y)=\inf\{c(\mathcal H):\mathcal H\in\operatorname{Sep}_{\mathfrak B,\rho}(X,Y)\} | \ell_{c,\mathfrak B,\mathfrak r}(X,Y)=\inf\{c(\mathcal H):\mathcal H\in\operatorname{Sep}_{\mathfrak B,\mathfrak r}(X,Y)\} |
| C1 | I.L.SEPARABILITY_PSEUDOMETRIC | d_{c,\mathfrak B,\rho}(X,Y)=\exp[-\ell_{c,\mathfrak B,\rho}(X,Y)] | d_{c,\mathfrak B,\mathfrak r}(X,Y)=\exp[-\ell_{c,\mathfrak B,\mathfrak r}(X,Y)] |
| C1 | I.L.SEPARATION_GEOMETRY | \ell_{c,\mathfrak B,\rho}(X,Y) ; d_{c,\mathfrak B,\rho}(X,Y)=\exp[-\ell_{c,\mathfrak B,\rho}(X,Y)] | \ell_{c,\mathfrak B,\mathfrak r}(X,Y) ; d_{c,\mathfrak B,\mathfrak r}(X,Y)=\exp[-\ell_{c,\mathfrak B,\mathfrak r}(X,Y)] |
| C1 | I.L.SEPARATORS | \operatorname{Sep}_{\mathfrak B,\rho}(X,Y) | \operatorname{Sep}_{\mathfrak B,\mathfrak r}(X,Y) |
| C1, C7 | I.I.SLOW_APPROPRIATION_SET | A_{\mathcal P,\rho}\subseteq Z ; \Sigma_{\mathcal P,\rho}=\partial_Z A_{\mathcal P,\rho} | A_{\mathcal P,\mathfrak r}\subseteq Z ; \mathcal F_{\mathcal P,\mathfrak r}=\partial_Z A_{\mathcal P,\mathfrak r} |
| C1, C8-C10 | I.H.RESPONSE_MAP | \Omega_{\mathcal P,\rho} | \mathcal Q_{\mathcal P,\mathfrak r} |
| C1, C8-C10 | I.I.SLOW_RESPONSE_MAP | \widehat\Omega_{\mathcal P,\rho}:Z\to\mathcal Y_\rho | \widehat{\mathcal Q}_{\mathcal P,\mathfrak r}:Z\to\mathcal Y_{\mathfrak r} |
| C1, C8-C10, C7 | I.K.EXTENDED_RESPONSE | \widehat\Omega^{(5)}_{\mathcal P,\rho}, \widehat\Omega^{(4)}_{\mathcal P,\rho} ; A^{(5)}, \Sigma^{(5)}, \Sigma^{\gamma} | \widehat{\mathcal Q}^{(5)}_{\mathcal P,\mathfrak r}, \widehat{\mathcal Q}^{(4)}_{\mathcal P,\mathfrak r} ; A^{(5)}, \mathcal F^{(5)}, \mathcal F^{\gamma} |
| C1, C8-C10, C7, D-B1 | I.J.CELL_RESPONSE | \widehat\Omega_\rho:D\to\mathcal Y_\rho ; A, \Sigma=\partial_DA ; \Sigma_C, \Sigma_K | \widehat{\mathcal Q}_{\mathfrak r}:D_{\mathrm r}\to\mathcal Y_{\mathfrak r} ; A, \mathcal F=\partial_{D_{\mathrm r}}A ; \mathcal F_C, \mathcal F_K |
| C1, C8-C10, C8-C10-COMPL | I.III.NEIGHBOURHOOD_GRAPH | \mathcal G_{\Omega,\rho}(X) | \mathcal G_{\mathfrak U,\mathfrak r}(X) |
| C1, C8-C10, C8-C10-COMPL | I.III.RESPONSE | \mathcal R_X^\rho(\mathcal H) ; \mathcal R_{\mathcal H_0}(u) | \mathcal R_X^{\mathfrak r}(\mathcal H) ; \mathcal R_{\mathcal H_0}(\mathfrak u) |
| C1, C8-C10, C8-C10-COMPL | I.III.RESPONSE_REGION | S_A(X)=\{u\in\Omega;\mathcal R_X^\rho(\mathcal H_u)=A\} ; \partial_\Omega S_A(X) | S_A(X)=\{\mathfrak u\in\mathfrak U;\mathcal R_X^{\mathfrak r}(\mathcal H_{\mathfrak u})=A\} ; \partial_{\mathfrak U} S_A(X) |
| C7, C7-COMPL | I.H.EXTINCTION_REGIME | \Sigma_{\mathrm{ext}}=\{p=\chi=\theta=0\} | (aucun symbole) régime d'extinction exacte ; p = χ = θ = 0 — Σ_ext supprimé (6 occurrences) ; Z_ext (annexe I) conservé sans identification |
| C8-C10, C8-C10-COMPL | I.II.HISTORY_RESPONSE_FUNCTION | \mathcal R_{\mathcal H}(u)=(T^\ast_{\mathcal H}(u),g_{\mathrm{app},\mathcal H}(u),\mathcal A_{\infty,\mathcal H}(u)) | \mathcal R_{\mathcal H}(\mathfrak u)=(T^\ast_{\mathcal H}(\mathfrak u),g_{\mathrm{app},\mathcal H}(\mathfrak u),\mathcal A_{\infty,\mathcal H}(\mathfrak u)) |
| C8-C10, C8-C10-COMPL | I.III.PROBE_FAMILY | u\in\Omega\subset\mathbb R^m ; \mathcal H_u ; \mathfrak B_\Omega | \mathfrak u\in\mathfrak U\subset\mathbb R^m ; \mathcal H_{\mathfrak u} ; \mathfrak B_{\mathfrak U} |
| C9, C9-COMPL | I.C.INTERNAL_DIAGONAL | \mathcal D=\{h=(x,x),v=(y,y),\theta=(\vartheta,\vartheta)\} | \mathcal D=\{h=(x,x),v=(y,y),\theta=(\theta_D,\theta_D)\} |
| C9, C9-COMPL | I.C.SCALAR_DIAGONAL_REDUCTION | h=(x,x), v=(y,y), \theta=(\vartheta,\vartheta) ; \dot\vartheta=\alpha\tanh x+gw-\beta\vartheta | h=(x,x), v=(y,y), \theta=(\theta_D,\theta_D) ; \dot{\theta_D}=\alpha\tanh x+gw-\beta\theta_D |
| D-A3 | I.F.INTERFACE_MEMORY | \boldsymbol s\in\mathbb R^2, \langle\boldsymbol s,\widehat{\boldsymbol\chi}\rangle | \mathbf s\in\mathbb R^2, \langle\mathbf s,\widehat{\boldsymbol\chi}\rangle |
| D-A3 | I.H.CONTENT_SPACE | \mathcal S | \mathcal C |
| D-B1 | I.J.DOMAINS | D:=D_{\mathrm r} | D_{\mathrm r}\subseteq D_{\mathrm m}\subseteq D_{\mathrm c}\subseteq Q — abréviation D := D_r supprimée ; D_r écrit aux 12 sites (l. 65–253) ; partition D_r = K_κ ⊔ ⨆ C préservée |
| D-B1 | I.J.HYBRID_CELLS | C_k=\operatorname{int}_D\{\kappa=k\} ; K_\kappa=D\setminus\bigcup_kC_k | C_k=\operatorname{int}_{D_{\mathrm r}}\{\kappa=k\} ; K_\kappa=D_{\mathrm r}\setminus\bigcup_kC_k |
| D-B2, D-C | I.B.JUMP_ENVELOPE | R, \widehat R=r_J(R+C) ; C=b/(2a) ; R_b=r_J(R+C) | R, \widehat R=r_J(R+R_\infty) ; R_\infty=b/(2a) ; \widehat R=r_J(R+R_\infty) |
| D-B4, D-B4-COMPL | I.D.BRANCH_EXPANSION_COEFFS | a_1, a_2, a_{xx}, a_{xg}, a_{gg}, c_1, c_2 ; F_g(x)=x[a_1(g-g_c)+a_2x+a_3x^2+\cdots], a_1<0, a_2<0 | a_g, a_x, a_{xx}, a_{xg}, a_{gg}, c_1, c_2 ; F_g(x)=x[a_{g}(g-g_c)+a_{x}x+a_3x^2+\cdots], a_{g}<0, a_{x}<0 |
| D-C | I.CORE.ADMISSIBLE_INITIAL_CONDITION | P_i(0)\in[0,\Theta]\ \forall i, A(0)\in\mathcal G_N | P_i(0)\in[0,\Theta]\ \forall i, A(0)\in\mathfrak G_N |
| D-C | I.II.APPROPRIATION | \omega_0(y_T)=\mathcal A,\ \omega_0(z_0)=\mathcal A_0,\ \mathcal A\neq\mathcal A_0 | \omega_0(y_T)=\mathcal A_1,\ \omega_0(z_0)=\mathcal A_0,\ \mathcal A_1\neq\mathcal A_0 — attracteur final \mathcal A → \mathcal A_1 (l. 644, 648, 651) ; énoncé conservé |
| S4, C1, D-A1 | I.K.CLASS_RESPONSE | \mathcal R^{\mathfrak B,\rho} | \mathcal R^{\mathfrak B,\mathfrak r}:\mathfrak X\to(\mathcal Y_{\mathfrak r})^{\mathfrak B},\ X\mapsto(\mathcal R_X^{\mathfrak r}(\mathcal H))_{\mathcal H\in\mathfrak B} — application globale de réponse ; codomaine sans symbole ni structure supplémentaire ; définition à introduire dans l'annexe G (G0.7) |

Les notations sans changement (conservations) ne figurent pas ici : elles sont documentées dans les éléments `type_portee` et `distinction` des objets.

### 5.2 Dérogations motivées

| Décisions | Objet | Dérogation |
|---|---|---|
| D-B2 | I.III.TRANSITIONS | Φ-1 : Φ_e, Φ_{\mathcal H} conservés malgré la réservation V5.16 de Φ (paramétrisation locale du volume II, l. 875) ; objet central du cadre des histoires |
| D-B2 | I.C.AMPLITUDE_FACTOR | k = α/β conservé malgré la réservation de k (profondeur) ; portée locale des annexes C–D |
| D-B2 | I.C.PARALLEL_STIFFNESS | r = ‖τ‖ dans m(r) conservé malgré la réservation de r (rang local) ; central aux annexes C–D |

## 6. Dépendances entre décisions

**Ordre d'application.** C1 (𝔯) précède toute notation qui en porte l'indice : C8–C10 (\mathcal Q, 𝔘), C7 (\mathcal F), D-A1 (\mathcal R^{𝔅,𝔯}), S3 (d_𝔯). C9 précède D-A2, qui documente sans renommer. D-B2 (R_∞) et D-C (\widehat R) portent sur la même définition.

**Objets dont la notation cible combine plusieurs décisions :**

| Objet | Décisions |
|---|---|
| I.III.RESPONSE | C1, C8-C10, C8-C10-COMPL |
| I.K.CLASS_RESPONSE | C1, D-A1, S4 |
| I.H.RESPONSE_MAP | C1, C8-C10 |
| I.B.JUMP_ENVELOPE | D-B2, D-C |
| I.III.RESPONSE_REGION | C1, C8-C10, C8-C10-COMPL |
| I.III.NEIGHBOURHOOD_GRAPH | C1, C8-C10, C8-C10-COMPL |
| I.I.SLOW_RESPONSE_MAP | C1, C8-C10 |
| I.I.SLOW_APPROPRIATION_SET | C1, C7 |
| I.J.CELL_RESPONSE | C1, C7, C8-C10, D-B1 |
| I.K.EXTENDED_RESPONSE | C1, C7, C8-C10 |
| II.OPAC.SELECTION_MARGIN | B5, B5-NOT |

**Lignes des manuscrits soumises à plusieurs décisions** [CTRL, relevé sur les sites des interventions G0.5d] :

| Site | Décisions | Expression |
|---|---|---|
| livre I l. 1063 | D-B2, D-C | R_b = r_J(R + C) → \widehat R = r_J(R + R_∞) |
| livre I l. 1133 | D-B2, D-C | e^{−2aδ(R_b)}R + C → e^{−2aδ(\widehat R)}R + R_∞ |
| annexe H l. 203 | C1, C8–C10, D-A3 | Ω_{\mathcal P,ρ} : \mathcal S → \mathcal Y_ρ → \mathcal Q_{\mathcal P,𝔯} : \mathcal C → \mathcal Y_𝔯 |
| annexe H l. 594 | C1, D-A3 | \mathcal S ∖ ∂A_{\mathcal P,ρ} → \mathcal C ∖ ∂A_{\mathcal P,𝔯} |
| annexe J l. 121 | C1, C8–C10, D-B1 | \widehat Ω_ρ : D → \mathcal Y_ρ → \widehat{\mathcal Q}_𝔯 : D_r → \mathcal Y_𝔯 |
| annexe J l. 126 | C1, C8–C10, D-B1 | A = {q ∈ D ∣ \widehat Ω_ρ(q) = 1} |
| annexe J l. 128 | C7, D-B1 | Σ = ∂_D A → \mathcal F = ∂_{D_r} A |

Chaque ligne doit être modifiée en un seul passage, puis contrôlée pour toutes ses décisions.

**Réconciliation des décomptes.** Les inventaires des décisions se comptent par glyphe, pas par expression ni par ligne :
- pour les interventions de G0.5d, 54 occurrences recensées tombent sur 52 lignes distinctes (deux lignes du livre I cumulent D-B2 et D-C) ; 5 de ces lignes portent aussi des renommages antérieurs (C1, C8–C10, C7) ;
- pour C1, C7 et C8–C10, une même expression (par exemple \widehat Ω^{(5)}_{\mathcal P,ρ}) compte une occurrence de Ω et une de ρ : les 395 occurrences de ρ, les 100 de Ω et les 57 de u ne s'additionnent pas en nombre de modifications ;
- le nombre réel de lignes modifiées sera établi en G0.7 par le différentiel de chaque lot, et non par la somme des inventaires.

## 7. Reports structurés

### 7.1 G0.6 — référentiel et macros (non engagées)

| Décisions | Report | Objets |
|---|---|---|
| C1 | macro sémantique de la résolution d'observation \mathfrak r, dissociant identification et rendu | I.III.READING |
| C2 | macro sémantique de \mathfrak X, distincte de celle de l'espace des états complets | I.G.REALIZATION_SPACE, I.III.REALIZATION_SPACE |
| C8-C10 | macros distinctes pour le paramètre de sonde \mathfrak u, le domaine \mathfrak U et la carte de réponse \mathcal Q | I.III.PROBE_FAMILY, I.H.RESPONSE_MAP |
| C9 | macro de la composante diagonale θ_D | I.C.INTERNAL_DIAGONAL |
| D-A1 | macros éventuelles de l'application globale de réponse et de la réponse individuelle | I.K.CLASS_RESPONSE, I.III.RESPONSE |
| D-A3 | macros éventuelles de la mémoire vectorielle \mathbf s et de l'espace des contenus \mathcal C ; \Sstruct inchangée | I.F.INTERFACE_MEMORY, I.H.CONTENT_SPACE |
| C7 | symbole \mathcal F de la famille des frontières (macro éventuelle, à décider en G0.6) | I.I.SLOW_APPROPRIATION_SET |

En G0.6 également : bascule éventuelle des désignations de référence et des notations cibles dans les champs canoniques du registre, après validation.

### 7.2 G0.7 — application aux manuscrits

| Décisions | Intervention | Objets |
|---|---|---|
| C1 | ρ → 𝔯 au volume I : 395 occurrences (81 hors indice, 313 en indice, 1 imbriquée) ; autres ρ préservés | I.III.READING |
| C2 | déclarations doubles de \mathfrak X alignées sur S1 ; libellé de l'annexe G l. 46 | I.G.REALIZATION_SPACE |
| C4, C4-COMPL | « présentation état–loi » : périmètre de contrôle de ≈ 40 occurrences techniques (48 emplois) | I.K.PRESENTATIONS |
| C5 | « non-commutativité des Kairos » : livre I l. 1380 ; table des énoncés l. 27 | I.CORE.STRUCTURAL_HISTORICITY |
| C6, C8-C10-COMPL | désignations complètes de la profondeur (≈ 10 sites du volume I, périmètre de contrôle ; main.tex l. 176) ; volume II l. 318–320 | I.L.SEPARABILITY_DEPTH, II.DEPTH.DEPTH_RANK |
| C7, C7-COMPL | Σ → \mathcal F (frontières) ; suppression des 6 occurrences de Σ_ext et de l'entrée de la table de notation de l'annexe H | I.I.SLOW_APPROPRIATION_SET, I.H.EXTINCTION_REGIME |
| C8-C10, C8-C10-COMPL | u → 𝔲 (57 occurrences : 53 livre III, 4 livre II l. 1822–1827) ; Ω → 𝔘 (28, livre III) ; Ω → \mathcal Q (72, annexes H–K) ; renvoi anticipé du livre II | I.III.PROBE_FAMILY, I.H.RESPONSE_MAP |
| C9, C9-COMPL | annexe C : ϑ → θ_D (groupe A, 18) ; θ direct (groupe B, 17) ; θ^* = (θ_1^*, 0) (groupe C, 5) | I.C.INTERNAL_DIAGONAL |
| B1 | classement des 10 emplois de « fibre d'opacité » (dossier G0.5b § 11.2) | II.OPAC.OPACITY_FIBRE |
| B5-NOT | q → j_0 pour le nœud du bloc du premier franchissement (17 occurrences, l. 1262–1286) ; contenu de la figure margin_first_crossing_N9 à vérifier (R-G0-04) | II.OPAC.SELECTION_MARGIN |
| B9 | titre l. 571 qualifié (B9.1) ; K = 7 → « jusqu'au septième Kairos » (l. 1286 deux fois, l. 1291) (B9.9) | II.HIST.ORDINAL_HISTORICITY |
| S4, D-A1 | définition de l'application globale de réponse dans l'annexe G ; annexe K l. 101 et 348 ; renvoi du livre II | I.K.CLASS_RESPONSE |
| D-A1-COMPL | reformulation du raccord du livre III l. 333–344 ; présentation de la résolution binaire (annexe G l. 293–297) | I.II.HISTORY_RESPONSE_FUNCTION |
| D-A2 | θ qualifié comme composante de trace (annexe F l. 740–744, 862) et comme horloge intermédiaire (près de l'annexe H l. 63) | I.H.SLOW_CLOCK |
| D-A3 | \boldsymbol s → \mathbf s (annexe F, 6) ; \mathcal S → \mathcal C (annexe H l. 203, 293, 594) avec désignation en toutes lettres ; contrôle de l'hypothèse topologique de la l. 594 | I.F.INTERFACE_MEMORY, I.H.CONTENT_SPACE |
| D-A4 | « dans une fibre » au volume II l. 1150 ; renvoi dans l'annexe G rendant visible la clause de domaine ; vérification de l'encadré « Vocabulaire » | II.OPAC.NERODE_EQUIVALENCE, I.G.QUOTIENT_SYSTEM |
| D-B1 | D → D_r dans l'annexe J (12 sites, l. 65–253) | I.J.DOMAINS |
| D-B2 | C = b/(2a) → R_∞ (livre I l. 1057, 1063, 1117, 1133 ; annexe B l. 815, 824, 841, 857, 861) | I.B.JUMP_ENVELOPE |
| D-B4, D-B4-COMPL | a_1, a_2 → a_g, a_x : 12 occurrences (annexe D l. 661–758, 7 ; livre II l. 434–452, 5), même lot ; a_3 du livre II et jeu de Routh–Hurwitz inchangés ; écrire a_{x}x (ou a_x\,x) et non a_xx, qui se confondrait avec a_{xx} | I.D.BRANCH_EXPANSION_COEFFS |
| D-C | R_b → \widehat R (livre I, 14 sites, l. 1049–1177) ; \mathcal G_N → \mathfrak G_N (livre I l. 764) ; \mathcal A → \mathcal A_1 (livre II l. 644, 648, 651) | I.B.JUMP_ENVELOPE, I.CORE.ADMISSIBLE_INITIAL_CONDITION, I.II.APPROPRIATION |
| S7 | convention d'écriture du reset appliquée site par site, sans modification des gardes (A-G02-08) | I.CORE.PRESSURE_RESET |

### 7.3 G0.8 — raccord documentaire Lean (aucune modification de iws-lean)

| Décisions | Correspondance | Objets |
|---|---|---|
| C9, C9-COMPL, D-A2 | correspondances ϑ (Lean) ↔ θ_D, θ, θ_1^* et système forcé, fichier par fichier ; complément du README de iws-lean à la phase prévue | I.C.INTERNAL_DIAGONAL, I.C.SCALAR_DIAGONAL_REDUCTION |
| D-A5 | jumpNode, jumpStep, fullJumpStep ↔ \mathcal K ; cascadeState ↔ K^* ; pas de définition nodale | I.CORE.KAIROS_OPERATOR, II.HYB.CASCADE_MAP |
| D-B2 | LambdaQ (k = α/β) ; ScalarSystem (r = ‖τ‖) ; rP = r_P | I.C.AMPLITUDE_FACTOR, I.C.PARALLEL_STIFFNESS |
| D-B4 | ForcedBranch (a₂, a₁, a₀), charCoeffs, routhHurwitz_gap_eq | I.C.EQUILIBRIUM_JACOBIAN |
| D-C | IsAppropriated ↔ def:D-appropriation | I.D.APPROPRIATION |

## 8. Incohérences empêchant une consolidation fidèle

| Id | Décisions | Objet | Constat | Résolution |
|---|---|---|---|---|
| INC-01 | D-B4, D-B4-COMPL | I.D.BRANCH_EXPANSION_COEFFS | Le livre II (l. 434–452) écrit le même développement F_g(x) = x[a_1(g − g_c) + a_2x + a_3x² + …] (5 occurrences de a_1, a_2 ; a_3 pour le terme quadratique). D-B4 ne renomme que les 7 sites de l'annexe D. Après G0.7, le livre II garderait a_1, a_2 pour les coefficients notés a_g, a_x dans l'annexe D. A-G02-09 citait pourtant le livre II l. 430–446. Décision de l'auteur requise : étendre ou non le renommage au livre II (et le sort de a_3 face à a_{xx}). | résolue par D-B4-COMPL : extension aux cinq occurrences du livre II ; a_3 non concerné |
| INC-02 | D-C, D-C-COMPL | I.D.APPROPRIATION | relations_intra « meme_terme_definition_distincte … équivalence non affirmée » (G0.2bis) entre I.D.APPROPRIATION et I.II.APPROPRIATION, alors que R001 (table intravolume) est ID établie sous les conditions de E6 et que D-C fait de l'annexe D la référence documentaire. Le registre n'est pas modifié sur ce point : aucune décision n'a explicitement requalifié cette relation intra. | résolue par D-C-COMPL : relation actualisée (équivalence conditionnelle établie, R001 et E6), ancienne formulation conservée en révision |

- **INC-01** (résolue) : D-B4-COMPL étend le renommage aux cinq occurrences du livre II ; périmètre de douze occurrences, appliqué et contrôlé dans un même lot G0.7. Contrôle LaTeX : la forme cible du livre II s'écrit a_{x}x, et non a_xx, qui se confondrait avec a_{xx}.
- **INC-02** (résolue) : D-C-COMPL actualise la relation interne des deux définitions (type `equivalence_conditionnelle_etablie`) ; l'ancienne formulation est conservée dans la révision G0.5e de chaque objet ; la table intervolumes n'est pas modifiée.
- **Précision, sans incohérence :** l'annexe C (l. 1722) emploie \mathcal A pour un attracteur autonome générique ; D-C ne vise que les trois sites du livre II. \mathcal A est donc conservé pour l'objet I.II.AUTONOMOUS_ATTRACTORS ; seule la définition du livre II reçoit \mathcal A_1.

## 9. Contrôles

| Contrôle | Résultat |
|---|---|
| Couverture du journal | [CTRL] 49 entrées avant clôture ; les 45 décisions et compléments, ainsi que CLOTURE-G05b, sont rattachés à au moins un objet consolidé ; CLOTURE-G05a, -c et -d n'ont pas d'objet |
| Couverture du catalogue | [CTRL] 65 / 65 collisions avec décision G0.5 et état `etat_G05e` ; chaque collision citée par le journal |
| Traçabilité | [CTRL] `consolidate_G05e.py --check` : chaque élément de la source cite une décision existante ; chaque élément du registre cite une décision ou la table ; objets cités existants |
| Champs historiques | [CTRL] identiques à `reference_305` pour les 305 objets (hors `relations_intra` requalifiées et `revisions` ajoutées) ; ordre des clés conservé ; `notation_canonique` vide |
| Schéma du registre | [CTRL] `link_registry.py` (sortie dans un répertoire temporaire) : aucune erreur de schéma |
| Table | [CTRL] `build_crosswalk.py` exit 0 ; seule X037 diffère de `reference_E` |
| Catalogue | [CTRL] `build_collisions.py` exit 0 ; niveaux inchangés ; `reference_F` intacte |
| Tests | [CTRL] 47 tests OK (37 antérieurs, 10 nouveaux : `tests/test_consolidation.py`) |
| Reproductibilité | [CTRL] deux rejeux complets depuis l'état committé de G0.5d (plus les compléments du catalogue) : empreintes identiques des huit fichiers produits |
| Validité LaTeX des notations cibles | [CTRL] `--check` : accolades équilibrées, aucune macro sans accolades en indice, exposant ou sous accent, aucun double indice |
| Non-régression de l'inventaire | [CTRL] `check_regression.py` exit 0 |
| Références figées | [CTRL] `reference_305`, `reference_E`, `reference_F` sans modification |
| Sources et dépôts | [CTRL] manuscrits, figures, compagnons inchangés ; iws-lean `e9fb1a6`, IWS_minimality_package `b1a9738`, IWS_1 `4240233` propres |

## 10. Validation et clôture (30/11/2026)

- Architecture du § 1 validée : champs historiques conservés, bloc `consolidation_G05` séparé ; trois états distingués : historique (champs du registre), cible arbitrée (bloc), appliqué (G0.7, aucun à ce jour).
- Maintien temporaire des statuts AMBIGUOUS et UNDEFINED validé, requalifications tracées dans le bloc.
- Corrections de décompte du journal et du dossier G0.5d validées.
- INC-01 et INC-02 résolues (D-B4-COMPL, D-C-COMPL) ; consolidation régénérée.
- Journal : entrée CLOTURE-G05e.

**Contrôle impossible à ce stade :** l'effet réel des notations cibles sur les manuscrits (compilation, rendu, capture de variables) ne peut être vérifié qu'en G0.7.
