<!-- GÉNÉRÉ par notations/scripts/render_registry.py — ne pas éditer. -->
# Référentiel des notations IWS (G0.6 ; état final G0.9)

Référentiel canonique généré à partir du registre consolidé (G0.5e, état final G0.9) et de la politique `notations/policy_G06.yaml`. Les notations **cibles arbitrées** ont été appliquées aux manuscrits en G0.7 ; l'état final effectivement appliqué (G0.9) figure dans les tables d'objets et dans la section « État final appliqué ».

**Champ `notation_canonique` du registre.** Le champ notation_canonique du registre reste vide par décision de validation de G0.6 (30/11/2026), afin de ne pas dédoubler l'information. Ce champ vide ne signifie pas l'absence de notation canonique : le référentiel canonique est notations/canonical.yaml, généré à partir du registre consolidé et de la présente politique.

**Statut `conservee_sans_arbitrage`.** Aucune décision n'a porté sur l'objet ; sa notation historique est conservée sans être présentée comme individuellement arbitrée. **Statut `creation_G09`.** Objet créé en G0.9-b à partir d'une décision appliquée.

**Rôle des macros.** Rôle strictement notationnel : une macro abrège une notation arbitrée et n'introduit aucune hypothèse, identification ni relation scientifique nouvelle. Deux objets rendus par la même macro ou par des macros voisines ne sont pas identifiés pour autant ; les relations entre objets sont celles de la table (crosswalk_relations.yaml) et du journal.

| Statut | Objets |
|---|---|
| cible_arbitree | 42 |
| conservee_arbitree | 135 |
| conservee_sans_arbitrage | 129 |
| creation_G09 | 1 |

## Conventions

- **CONV-01** (B0) : Primauté notationnelle du volume II (V5.17) : ses conventions validées en G0.5b forment le référentiel cible ; ses macros existantes sont conservées telles quelles.
- **CONV-02** (C1, B4) : Résolution : \mathfrak r au volume I ; \rho_X et \rho_{\mathrm{int}} au volume II ; ρ en indice au volume II abrège ρ_X. Les autres ρ du volume I (R1, mode, rayon spectral) sont conservés.
- **CONV-03** (C1) : Toute construction du volume I qui dépend de la résolution porte l'indice \mathfrak r (espaces de lecture, réponses, équivalences, séparateurs, profondeurs, distances, cartes et frontières).
- **CONV-04** (B1, C6) : Désignations complètes dans les définitions, énoncés, tables et passages mobilisant deux notions voisines ; terme générique admis en portée locale non ambiguë.
- **CONV-05** (D-A2, C9) : Trace : τ (ou τ_B) vecteur et θ composante scalaire (annexes D–F, livre II) ; dans l'annexe C, θ vecteur réduit et θ_D composante diagonale. θ des annexes H–K et du livre III : horloge intermédiaire, distincte.
- **CONV-06** (S7) : Reset de pression : P⁺ = r_P P⁻ écriture générale ; P⁺ = r_P Θ spécialisation conditionnelle (noyau ; R2 : cycle au repos seulement).
- **CONV-07** (D-A3) : Mémoire vectorielle de R2 notée \mathbf s ; \vec s et \vec\chi conservés au livre III ; la typographie commune ne vaut pas identité.
- **CONV-08** (B7) : Étiquettes d'hypothèses ((H1)–(H5), (A1)–(A4), (P1)–(P6)…) qualifiées par leur source hors de leur portée locale.
- **CONV-09** (D-B2) : Dérogations motivées à la réservation V5.16 : Φ_e, Φ_{\mathcal H} (transitions), k = α/β, r = ‖τ‖ ; aucune autre lettre réservée n'est employée au volume I dans une portée partagée.
- **CONV-10** (C9, D-A5, D-B2, D-B4, D-C) : Aucun identifiant Lean n'est renommé ; les correspondances manuscrit–Lean sont documentées (G0.8).
- **CONV-11** (CLOTURE-G05e) : Trois états distincts : historique (champs du registre), cible arbitrée (bloc consolidation_G05 et référentiel canonique), appliqué (G0.7). Une notation cible n'est pas encore appliquée aux manuscrits.
- **CONV-12** (D-B4, D-B4-COMPL) : Une notation cible indicée suivie d'une variable s'écrit avec accolades (a_{x}x), pour éviter toute confusion avec un indice double (a_{xx}).

## Macros sémantiques (`notations/latex/iws-notations.sty`)

| Macro | Rendu cible | Catégorie | Objets | Décisions | Usage |
|---|---|---|---|---|---|
| `\IWSRes` | $\mathfrak r$ | objet_structurant | I.III.READING | C1, C2 | résolution d'observation du volume I ; distincte de \rho_X et \rho_{\mathrm{int}} (volume II) |
| `\IWSReal` | $\mathfrak X$ | objet_structurant | I.G.REALIZATION_SPACE, I.III.REALIZATION_SPACE | S1, C2 | domaine déclaré de réalisations soumises à comparaison observationnelle ; distinct de \X (volume II) |
| `\IWSClass` | $\mathfrak B$ | objet_structurant | I.G.ADMISSIBLE_CLASS | C3 | classe admissible d'histoires du volume I ; correspondance candidate avec \mathcal B (X016), sans harmonisation |
| `\IWSObs[…]` | $\mathcal Y_{\mathfrak r}$ | famille_parametree | I.G.OBS_SPACE | C1 | espace des lectures ; argument optionnel : résolution |
| `\IWSResp[…]{…}{…}` | $\mathcal R_X^{\mathfrak r}(\mathcal H)$ | famille_parametree | I.III.RESPONSE | C1, D-A1 | réponse individuelle \mathcal R_X^{\mathfrak r}(\mathcal H) ; arguments : [résolution]{réalisation}{histoire} |
| `\IWSGlobResp[…]` | $\mathcal R^{\mathfrak B,\mathfrak r}$ | famille_parametree | I.K.CLASS_RESPONSE | S4, C1, D-A1 | application globale de réponse ; argument optionnel : classe d'histoires |
| `\IWSEquiv[…]` | $\sim_{\mathfrak B,\mathfrak r}$ | famille_parametree | I.G.OBS_EQUIVALENCE, I.III.RESPONSE_EQUIVALENCE | C1, D-A4 | équivalence observationnelle ; « Nerode » réservé à la classe complète des continuations admissibles |
| `\IWSSepDepth[…]` | $\ell_{c,\mathfrak B,\mathfrak r}$ | famille_parametree | I.L.SEPARABILITY_DEPTH | S6, C6, C1 | profondeur de séparabilité ; distincte de la profondeur événementielle k du volume II (X037 DIST) |
| `\IWSSepDist[…]` | $d_{c,\mathfrak B,\mathfrak r}$ | famille_parametree | I.L.SEPARABILITY_PSEUDOMETRIC | S3, C1 | pseudo-ultramétrique de séparabilité ; distincte de la distance locale d_{\mathfrak r} (annexe I, sans macro) |
| `\IWSProbe` | $\mathfrak u$ | objet_structurant | I.III.PROBE_FAMILY | C8-C10, C8-C10-COMPL | paramètre de sonde ; non assimilé à l'entrée u du noyau |
| `\IWSProbeDom` | $\mathfrak U$ | objet_structurant | I.III.PROBE_FAMILY | C8-C10, C8-C10-COMPL | domaine des paramètres de sonde ; Ω conservé pour le domaine paramétrique des coupes (volume II) |
| `\IWSRespMap` | $\mathcal Q$ | symbole_de_famille | I.H.RESPONSE_MAP, I.I.SLOW_RESPONSE_MAP, I.J.CELL_RESPONSE, I.K.EXTENDED_RESPONSE | C8-C10 | symbole principal des cartes de réponse des annexes H–K ; indices, exposants et chapeaux ajoutés à l'emploi (\IWSRespMap_{\mathcal P,\IWSRes}, \widehat\IWSRespMap) |
| `\IWSFront` | $\mathcal F$ | symbole_de_famille | I.I.SLOW_APPROPRIATION_SET, I.J.CELL_RESPONSE, I.K.EXTENDED_RESPONSE | C7 | symbole principal des frontières du volume I ; Σ conservé pour les coupes du volume II |
| `\IWSDiag` | $\theta_D$ | objet_structurant | I.C.INTERNAL_DIAGONAL, I.C.SCALAR_DIAGONAL_REDUCTION | C9, C9-COMPL | composante scalaire commune de la trace dans la réduction diagonale de l'annexe C ; ϑ en Lean (correspondance fichier par fichier) |
| `\IWSMem` | $\mathbf s$ | objet_structurant | I.F.INTERFACE_MEMORY | D-A3 | mémoire vectorielle de R2 (livre II, annexe F) ; harmonisation locale, non érigée en identification générale des mémoires vectorielles |
| `\IWSContents` | $\mathcal C$ | objet_structurant | I.H.CONTENT_SPACE | D-A3 | espace des contenus survivants (annexe H) ; distinct de \Sstruct |

Macros existantes conservées (volume II) : `\IWS`, `\Hyb`, `\X`, `\Sstruct`, `\M`, `\Madm`, `\Supp`, `\Reach`, `\End`, `\Word`, `\Rep`, `\Exec`, `\Id`.

## Alias historiques (remplacés en G0.7)

| Objet | Historique | Cible | Décisions |
|---|---|---|---|
| I.III.READING | $\rho$ | $\mathfrak r$ | C1 |
| I.III.RESPONSE | $\mathcal R_X^\rho(\mathcal H)$ | $\mathcal R_X^{\mathfrak r}(\mathcal H)$ | C1, C8-C10, C8-C10-COMPL |
| I.III.RESPONSE | $\mathcal R_{\mathcal H_0}(u)$ | $\mathcal R_{\mathcal H_0}(\mathfrak u)$ | C1, C8-C10, C8-C10-COMPL |
| I.G.RESOLUTION | $\mathcal Y_\rho$ | $\mathcal Y_{\mathfrak r}$ | C1 |
| I.G.RESOLUTION | $\tau_\rho:\mathfrak X\to\mathcal Y_\rho$ | $\tau_{\mathfrak r}:\mathfrak X\to\mathcal Y_{\mathfrak r}$ | C1 |
| I.G.RESOLUTION | $\omega_\rho:\operatorname{Exec}\to\mathcal Y_\rho, \omega_\rho^{\mathrm{fin}}$ | $\omega_{\mathfrak r}:\operatorname{Exec}\to\mathcal Y_{\mathfrak r}, \omega_{\mathfrak r}^{\mathrm{fin}}$ | C1 |
| I.G.OBS_EQUIVALENCE | $X\sim_{\mathfrak B,\rho}Y$ | $X\sim_{\mathfrak B,\mathfrak r}Y$ | C1 |
| I.G.OBS_EQUIVALENCE | $\mathfrak X/{\sim_{\mathfrak B,\rho}}, [X]_{\mathfrak B,\rho}$ | $\mathfrak X/{\sim_{\mathfrak B,\mathfrak r}}, [X]_{\mathfrak B,\mathfrak r}$ | C1 |
| I.I.OBSERVATION_DISTANCE | $d_\rho$ | $d_{\mathfrak r}$ | C1 |
| I.K.CLASS_RESPONSE | $\mathcal R^{\mathfrak B,\rho}$ | $\mathcal R^{\mathfrak B,\mathfrak r}:\mathfrak X\to(\mathcal Y_{\mathfrak r})^{\mathfrak B},\ X\mapsto(\mathcal R_X^{\mathfrak r}(\mathcal H))_{\mathcal H\in\mathfrak B}$ | S4, C1, D-A1 |
| I.H.RESPONSE_MAP | $\Omega_{\mathcal P,\rho}$ | $\mathcal Q_{\mathcal P,\mathfrak r}$ | C1, C8-C10 |
| I.L.SEPARATION_GEOMETRY | $\ell_{c,\mathfrak B,\rho}(X,Y)$ | $\ell_{c,\mathfrak B,\mathfrak r}(X,Y)$ | C1 |
| I.L.SEPARATION_GEOMETRY | $d_{c,\mathfrak B,\rho}(X,Y)=\exp[-\ell_{c,\mathfrak B,\rho}(X,Y)]$ | $d_{c,\mathfrak B,\mathfrak r}(X,Y)=\exp[-\ell_{c,\mathfrak B,\mathfrak r}(X,Y)]$ | C1 |
| I.G.OBS_SPACE | $\mathcal Y_\rho$ | $\mathcal Y_{\mathfrak r}$ | C1 |
| I.G.TERMINAL_READING | $\tau_\rho:\mathfrak X\to\mathcal Y_\rho$ | $\tau_{\mathfrak r}:\mathfrak X\to\mathcal Y_{\mathfrak r}$ | C1 |
| I.G.PATH_READING | $\omega_\rho:\operatorname{Exec}\to\mathcal Y_\rho, \omega_\rho^{\mathrm{fin}}$ | $\omega_{\mathfrak r}:\operatorname{Exec}\to\mathcal Y_{\mathfrak r}, \omega_{\mathfrak r}^{\mathrm{fin}}$ | C1 |
| I.II.APPROPRIATION | $\omega_0(y_T)=\mathcal A,\ \omega_0(z_0)=\mathcal A_0,\ \mathcal A\neq\mathcal A_0$ | $\omega_0(y_T)=\mathcal A_1,\ \omega_0(z_0)=\mathcal A_0,\ \mathcal A_1\neq\mathcal A_0$ | D-C |
| I.B.JUMP_ENVELOPE | $R, \widehat R=r_J(R+C)$ | $R, \widehat R=r_J(R+R_\infty)$ | D-B2, D-C |
| I.B.JUMP_ENVELOPE | $C=b/(2a)$ | $R_\infty=b/(2a)$ | D-B2, D-C |
| I.B.JUMP_ENVELOPE | $R_b=r_J(R+C)$ | $\widehat R=r_J(R+R_\infty)$ | D-B2, D-C |
| I.C.INTERNAL_DIAGONAL | $\mathcal D=\{h=(x,x),v=(y,y),\theta=(\vartheta,\vartheta)\}$ | $\mathcal D=\{h=(x,x),v=(y,y),\theta=(\theta_D,\theta_D)\}$ | C9, C9-COMPL |
| I.D.BRANCH_EXPANSION_COEFFS | $a_1, a_2, a_{xx}, a_{xg}, a_{gg}, c_1, c_2$ | $a_g, a_x, a_{xx}, a_{xg}, a_{gg}, c_1, c_2$ | D-B4, D-B4-COMPL |
| I.D.BRANCH_EXPANSION_COEFFS | $F_g(x)=x[a_1(g-g_c)+a_2x+a_3x^2+\cdots], a_1<0, a_2<0$ | $F_g(x)=x[a_{g}(g-g_c)+a_{x}x+a_3x^2+\cdots], a_{g}<0, a_{x}<0$ | D-B4, D-B4-COMPL |
| I.F.INTERFACE_MEMORY | $\boldsymbol s\in\mathbb R^2, \langle\boldsymbol s,\widehat{\boldsymbol\chi}\rangle$ | $\mathbf s\in\mathbb R^2, \langle\mathbf s,\widehat{\boldsymbol\chi}\rangle$ | D-A3 |
| I.III.RESPONSE_EQUIVALENCE | $X\sim_{\mathfrak B,\rho}Y\iff\forall\mathcal H\in\mathfrak B,\ \mathcal R_X^\rho(\mathcal H)=\mathcal R_Y^\rho(\mathcal H)$ | $X\sim_{\mathfrak B,\mathfrak r}Y\iff\forall\mathcal H\in\mathfrak B,\ \mathcal R_X^{\mathfrak r}(\mathcal H)=\mathcal R_Y^{\mathfrak r}(\mathcal H)$ | C1 |
| I.III.SEPARATING_HISTORY | $\mathcal H\in\mathfrak B,\ \mathcal R_X^\rho(\mathcal H)\neq\mathcal R_Y^\rho(\mathcal H)$ | $\mathcal H\in\mathfrak B,\ \mathcal R_X^{\mathfrak r}(\mathcal H)\neq\mathcal R_Y^{\mathfrak r}(\mathcal H)$ | C1 |
| I.III.ACCESSIBILITY | $\operatorname{Acc}_{\mathfrak B,\rho}(X)=\{\mathcal R_X^\rho(\mathcal H);\mathcal H\in\mathfrak B\}$ | $\operatorname{Acc}_{\mathfrak B,\mathfrak r}(X)=\{\mathcal R_X^{\mathfrak r}(\mathcal H);\mathcal H\in\mathfrak B\}$ | C1 |
| I.III.PROBE_FAMILY | $u\in\Omega\subset\mathbb R^m$ | $\mathfrak u\in\mathfrak U\subset\mathbb R^m$ | C8-C10, C8-C10-COMPL |
| I.III.PROBE_FAMILY | $\mathcal H_u$ | $\mathcal H_{\mathfrak u}$ | C8-C10, C8-C10-COMPL |
| I.III.PROBE_FAMILY | $\mathfrak B_\Omega$ | $\mathfrak B_{\mathfrak U}$ | C8-C10, C8-C10-COMPL |
| I.III.RESPONSE_REGION | $S_A(X)=\{u\in\Omega;\mathcal R_X^\rho(\mathcal H_u)=A\}$ | $S_A(X)=\{\mathfrak u\in\mathfrak U;\mathcal R_X^{\mathfrak r}(\mathcal H_{\mathfrak u})=A\}$ | C1, C8-C10, C8-C10-COMPL |
| I.III.RESPONSE_REGION | $\partial_\Omega S_A(X)$ | $\partial_{\mathfrak U} S_A(X)$ | C1, C8-C10, C8-C10-COMPL |
| I.III.NEIGHBOURHOOD_GRAPH | $\mathcal G_{\Omega,\rho}(X)$ | $\mathcal G_{\mathfrak U,\mathfrak r}(X)$ | C1, C8-C10, C8-C10-COMPL |
| I.H.EXTINCTION_REGIME | $\Sigma_{\mathrm{ext}}=\{p=\chi=\theta=0\}$ | $(aucun symbole) régime d'extinction exacte ; p = χ = θ = 0$ | C7, C7-COMPL |
| I.H.CONTENT_SPACE | $\mathcal S$ | $\mathcal C$ | D-A3 |
| I.H.APPROPRIATION_SET | $A_{\mathcal P,\rho}$ | $A_{\mathcal P,\mathfrak r}$ | C1 |
| I.H.APPROPRIATION_SET | $\partial A_{\mathcal P,\rho}$ | $\partial A_{\mathcal P,\mathfrak r}$ | C1 |
| I.I.SLOW_RESPONSE_MAP | $\widehat\Omega_{\mathcal P,\rho}:Z\to\mathcal Y_\rho$ | $\widehat{\mathcal Q}_{\mathcal P,\mathfrak r}:Z\to\mathcal Y_{\mathfrak r}$ | C1, C8-C10 |
| I.I.SLOW_APPROPRIATION_SET | $A_{\mathcal P,\rho}\subseteq Z$ | $A_{\mathcal P,\mathfrak r}\subseteq Z$ | C1, C7 |
| I.I.SLOW_APPROPRIATION_SET | $\Sigma_{\mathcal P,\rho}=\partial_Z A_{\mathcal P,\rho}$ | $\mathcal F_{\mathcal P,\mathfrak r}=\partial_Z A_{\mathcal P,\mathfrak r}$ | C1, C7 |
| I.J.DOMAINS | $D:=D_{\mathrm r}$ | $D_{\mathrm r}\subseteq D_{\mathrm m}\subseteq D_{\mathrm c}\subseteq Q$ | D-B1 |
| I.J.HYBRID_CELLS | $C_k=\operatorname{int}_D\{\kappa=k\}$ | $C_k=\operatorname{int}_{D_{\mathrm r}}\{\kappa=k\}$ | D-B1 |
| I.J.HYBRID_CELLS | $K_\kappa=D\setminus\bigcup_kC_k$ | $K_\kappa=D_{\mathrm r}\setminus\bigcup_kC_k$ | D-B1 |
| I.J.CELL_RESPONSE | $\widehat\Omega_\rho:D\to\mathcal Y_\rho$ | $\widehat{\mathcal Q}_{\mathfrak r}:D_{\mathrm r}\to\mathcal Y_{\mathfrak r}$ | C1, C8-C10, C7, D-B1 |
| I.J.CELL_RESPONSE | $A, \Sigma=\partial_DA$ | $A, \mathcal F=\partial_{D_{\mathrm r}}A$ | C1, C8-C10, C7, D-B1 |
| I.J.CELL_RESPONSE | $\Sigma_C, \Sigma_K$ | $\mathcal F_C, \mathcal F_K$ | C1, C8-C10, C7, D-B1 |
| I.K.PRESENTATIONS | $\mathcal R^\rho_{\mathrm{pl}}, \mathcal R^\rho_{\mathrm{fig}}$ | $\mathcal R^{\mathfrak r}_{\mathrm{pl}}, \mathcal R^{\mathfrak r}_{\mathrm{fig}}$ | C1 |
| I.K.EXTENDED_RESPONSE | $\widehat\Omega^{(5)}_{\mathcal P,\rho}, \widehat\Omega^{(4)}_{\mathcal P,\rho}$ | $\widehat{\mathcal Q}^{(5)}_{\mathcal P,\mathfrak r}, \widehat{\mathcal Q}^{(4)}_{\mathcal P,\mathfrak r}$ | C1, C8-C10, C7 |
| I.K.EXTENDED_RESPONSE | $A^{(5)}, \Sigma^{(5)}, \Sigma^{\gamma}$ | $A^{(5)}, \mathcal F^{(5)}, \mathcal F^{\gamma}$ | C1, C8-C10, C7 |
| I.L.SEPARATORS | $\operatorname{Sep}_{\mathfrak B,\rho}(X,Y)$ | $\operatorname{Sep}_{\mathfrak B,\mathfrak r}(X,Y)$ | C1 |
| II.OPAC.SELECTION_MARGIN | $q (nœud du bloc du premier franchissement, l. 1262–1286)$ | $j_0$ | B5, B5-NOT |
| I.L.SEPARABILITY_DEPTH | $\ell_{c,\mathfrak B,\rho}(X,Y)=\inf\{c(\mathcal H):\mathcal H\in\operatorname{Sep}_{\mathfrak B,\rho}(X,Y)\}$ | $\ell_{c,\mathfrak B,\mathfrak r}(X,Y)=\inf\{c(\mathcal H):\mathcal H\in\operatorname{Sep}_{\mathfrak B,\mathfrak r}(X,Y)\}$ | C1 |
| I.L.SEPARABILITY_PSEUDOMETRIC | $d_{c,\mathfrak B,\rho}(X,Y)=\exp[-\ell_{c,\mathfrak B,\rho}(X,Y)]$ | $d_{c,\mathfrak B,\mathfrak r}(X,Y)=\exp[-\ell_{c,\mathfrak B,\mathfrak r}(X,Y)]$ | C1 |
| I.C.SCALAR_DIAGONAL_REDUCTION | $h=(x,x), v=(y,y), \theta=(\vartheta,\vartheta) ; \dot\vartheta=\alpha\tanh x+gw-\beta\vartheta$ | $h=(x,x), v=(y,y), \theta=(\theta_D,\theta_D) ; \dot{\theta_D}=\alpha\tanh x+gw-\beta\theta_D$ | C9, C9-COMPL |
| I.G.SUFFIX_TRANSPORT | $\mathcal R^\rho_{\Phi_{\mathcal H_0}(X)}(\mathcal H)=\mathcal R_X^{\rho,\mathrm{fin}}(\mathcal H_0\cdot\mathcal H;\cdot)$ | $\mathcal R^{\mathfrak r}_{\Phi_{\mathcal H_0}(X)}(\mathcal H)=\mathcal R_X^{\mathfrak r,\mathrm{fin}}(\mathcal H_0\cdot\mathcal H;\cdot)$ | C1 |
| I.G.RESOLUTION_REFINEMENT | $\rho_1\preceq\rho_2$ | $\mathfrak r_1\preceq\mathfrak r_2$ | C1 |
| I.G.RESOLUTION_REFINEMENT | $(\mathfrak B_1,\rho_1)\preceq(\mathfrak B_2,\rho_2) ; \pi_{21}$ | $(\mathfrak B_1,\mathfrak r_1)\preceq(\mathfrak B_2,\mathfrak r_2) ; \pi_{21}$ | C1 |
| I.G.SUFFICIENT_SUMMARY | $Z_{\mathfrak B,\rho}:\mathfrak X\to\mathcal Z$ | $Z_{\mathfrak B,\mathfrak r}:\mathfrak X\to\mathcal Z$ | C1 |
| I.G.SUFFICIENT_SUMMARY | $Z(X)=Z(Y)\Rightarrow X\sim_{\mathfrak B,\rho}Y$ | $Z(X)=Z(Y)\Rightarrow X\sim_{\mathfrak B,\mathfrak r}Y$ | C1 |
| I.II.HISTORY_RESPONSE_FUNCTION | $\mathcal R_{\mathcal H}(u)=(T^\ast_{\mathcal H}(u),g_{\mathrm{app},\mathcal H}(u),\mathcal A_{\infty,\mathcal H}(u))$ | $\mathcal R_{\mathcal H}(\mathfrak u)=(T^\ast_{\mathcal H}(\mathfrak u),g_{\mathrm{app},\mathcal H}(\mathfrak u),\mathcal A_{\infty,\mathcal H}(\mathfrak u))$ | C8-C10, C8-C10-COMPL |
| I.CORE.ADMISSIBLE_INITIAL_CONDITION | $P_i(0)\in[0,\Theta]\ \forall i, A(0)\in\mathcal G_N$ | $P_i(0)\in[0,\Theta]\ \forall i, A(0)\in\mathfrak G_N$ | D-C |

## Dérogations motivées

| Objet | Dérogation | Décisions |
|---|---|---|
| I.III.TRANSITIONS | Φ-1 : Φ_e, Φ_{\mathcal H} conservés malgré la réservation V5.16 de Φ (paramétrisation locale du volume II, l. 875) ; objet central du cadre des histoires | D-B2 |
| I.C.AMPLITUDE_FACTOR | k = α/β conservé malgré la réservation de k (profondeur) ; portée locale des annexes C–D | D-B2 |
| I.C.PARALLEL_STIFFNESS | r = ‖τ‖ dans m(r) conservé malgré la réservation de r (rang local) ; central aux annexes C–D | D-B2 |

## Correspondances Lean (documentaires, G0.8)

| Objet | Correspondance | Décisions |
|---|---|---|
| II.HYB.CASCADE_MAP | cascadeState : réalisation de la cascade K^* dans le noyau ; conditions et statut candidat de X008 préservés | D-A5 |
| I.CORE.KAIROS_OPERATOR | jumpNode, jumpStep, fullJumpStep : saut sélectionné \mathcal K (sélection P_i = Θ en Lean, P_i ≥ Θ au livre I : différence de présentation) ; aucune définition Lean dédiée aux opérateurs nodaux | D-A5 |
| I.D.APPROPRIATION | IsAppropriated (AnnexD/Appropriation.lean) suit def:D-appropriation (A₀, A₁) ; Lean non modifié | D-C |
| I.CORE.PRESSURE_RESET | rP désigne r_P (coefficient de réinitialisation), non la norme de trace | D-B2 |
| I.C.INTERNAL_DIAGONAL | θ_D (manuscrit) ↔ ϑ (Reduction.lean, ιD) ; identifiants Lean conservés ; correspondance fichier par fichier, pas de correspondance globale θ_D ↔ ϑ | C9, C9-COMPL |
| I.C.AMPLITUDE_FACTOR | LambdaQ lam k (AnnexC/FrozenTrace.lean), appelé avec α/β | D-B2 |
| I.C.PARALLEL_STIFFNESS | r = ‖τ‖ : paramètre de AnnexC/ScalarSystem.lean | D-B2 |
| I.C.EQUILIBRIUM_JACOBIAN | jeu de Routh–Hurwitz de l'annexe D : AnnexD/ForcedBranch.lean (a₂, a₁, a₀), charCoeffs, routhHurwitz_gap_eq | D-B4 |
| I.C.SCALAR_DIAGONAL_REDUCTION | ϑ en Lean pour la réduction diagonale (Reduction.lean), le système scalaire (ScalarSystem.lean), les points d'axe (PlanarSystem.lean) et le système forcé de l'annexe D (écrit θ au manuscrit) | C9-COMPL, D-A2 |

## État final appliqué (G0.9)

Bloc `etat_final_G09` du registre (source `notations/consolidation_G09.yaml`). Les champs historiques et l'arbitrage G0.5e ne sont pas modifiés ; une requalification porte sur le statut définitionnel, non sur la résolution des réserves scientifiques associées.

| Objet | Catégorie | Statut définitionnel final | Éléments | Sources |
|---|---|---|---|---|
| II.PRES.OPACITY_FIBRE_READOUT | precision | EXPLICIT | designation | B1, L4-E16, L4-E17 |
| II.OPAC.OPACITY_FIBRE | precision | EXPLICIT | designation | B1, L4-E19, L4-E20, L4-E21 |
| II.HIST.ORDINAL_HISTORICITY | precision | EXPLICIT | trace | B9, L4-E27 |
| II.EFF.SUPPORT_REACH | qualification | AMBIGUOUS | qualification | A-G02-02, S5 |
| I.K.CLASS_RESPONSE | precision | EXPLICIT (requalifié depuis AMBIGUOUS) | designation ; definition | A-G02-05, D-A1, L5-E01, L5-E03, L5-E04, S4 |
| I.H.RESPONSE_MAP | representation | EXPLICIT | representation | L5-E20 |
| I.D.RESISTANT_BRANCH | precision | EXPLICIT | valeur | A-G02-14, A-G02-15, A-G02-15-ARB, A15-E07, L5-E12, L5-E13 |
| I.D.BRANCH_EXPANSION_COEFFS | precision | EXPLICIT | definition ; valeur | A-G02-14, A-G02-15, A-G02-15-ARB, A15-E01, A15-E02, A15-E06, L5-E13 |
| I.D.EFFECTIVE_WRITE_RATE | notation | EXPLICIT | notation ; definition | A-G02-16, CLOTURE-G05a, L5-E16, L5-E17, L5-E18, L5-E19 |
| I.H.APPROPRIATION_SET | precision | EXPLICIT | statut ; representation | L5-E20 |
| I.H.WRITING_MAP | precision | EXPLICIT | codomaine ; definition | L5-E20 |
| I.H.SWITCH_POINT | precision | EXPLICIT | definition | L5-E20 |
| I.H.ALIGNED_SCALAR_DOMAIN | creation | EXPLICIT | creation | L5-E20, L5-E21 |
| I.K.PRESENTATIONS | precision | EXPLICIT | designation | C4, C4-COMPL, L4-E01, L4-E02, L4-E03 |
| II.EFF.SUPPORT | precision | EXPLICIT (requalifié depuis AMBIGUOUS) | definition | A-G02-02, L5-E22, S5 |
| II.EFF.REACH | precision | EXPLICIT (requalifié depuis AMBIGUOUS) | definition | A-G02-02, L5-E22, S5 |
| I.CORE.STRUCTURAL_HISTORICITY | precision | EXPLICIT | designation | C5, L4-E14, L4-E15 |

Entrées historiques inactives (identifiant conservé, exclues des tables d'objets actifs) : II.EFF.SUPPORT_REACH (entrée historique (famille, G0.2a) décomposée en G0.2bis en II.EFF.SUPPORT et II.EFF.REACH ; sans contenu propre ; identifiant et historique conservés ; statut définitionnel historique (AMBIGUOUS) inchangé ; exclue des tables finales des objets actifs).

## Collisions documentées après G0.7

Distinctes des 65 collisions historiques du catalogue (section `collisions_post_G07` de `notations/collisions.yaml`) ; aucune notation nouvelle.

| Collision | Symboles | Objets | Portées | Décision |
|---|---|---|---|---|
| COL-POST-G07-01 | \Lambda (annexe H : domaine scalaire des contenus alignés) ; \Lambda(h), \Lambda_q(x), \Lambda_q(x;k) (annexes C–D : facteurs d'amplitude) | I.H.ALIGNED_SCALAR_DOMAIN, I.C.AMPLITUDE_FACTOR | annexe H : Λ, partie de ℝ (11 occurrences, corollaire de localisation des bascules et table de notation) ; annexes C–D : Λ(h), Λ_q (toujours avec argument ou indice ; annexe C 9 occurrences, annexe D 4) ; aucune occurrence croisée | G0.9-a, option (a) (01/12/2026) : collision documentaire à portées disjointes ; Λ conservé dans l'annexe H et dans les annexes C–D ; aucun renommage, aucune macro, T-1 non rouvert |

## Contrôles lexicaux (`notations/forbidden_patterns.yaml`)

| Motif | Fichiers | Cible | Attendu avant G0.7 | Décisions |
|---|---|---|---|---|
| P-C1-RHO | Volume_I/main.tex, Volume_I/IWS_PART_III.tex, Volume_I/Annexes/IWS_ANNEXE_[G-L].tex | \mathfrak r | 395 | C1 |
| P-C8-OMEGA-III | Volume_I/IWS_PART_III.tex | \mathfrak U | 28 | C8-C10 |
| P-C8-OMEGA-HK | Volume_I/Annexes/IWS_ANNEXE_[H-K].tex | \mathcal Q | 72 | C8-C10 |
| P-C8-U-III | Volume_I/IWS_PART_III.tex | \mathfrak u | 53 | C8-C10 |
| P-C8-U-II | Volume_I/IWS_PART_II.tex | \mathfrak u | 4 | C8-C10-COMPL |
| P-C9-VTH | Volume_I/Annexes/IWS_ANNEXE_C.tex | \theta_D (groupe A), \theta (groupe B), \theta_1^* (groupe C) | 40 | C9, C9-COMPL |
| P-C7-SIGMA-EXT | Volume_I/Annexes/IWS_ANNEXE_*.tex, Volume_I/IWS_PART_*.tex | (aucun symbole) régime d'extinction exacte | 6 | C7, C7-COMPL |
| P-C7-SIGMA | Volume_I/Annexes/IWS_ANNEXE_[IJK].tex | \mathcal F | 34 | C7 |
| P-DA3-BOLDS | Volume_I/Annexes/IWS_ANNEXE_F.tex | \mathbf s | 6 | D-A3 |
| P-DA3-CALS | Volume_I/Annexes/IWS_ANNEXE_H.tex | \mathcal C | 3 | D-A3 |
| P-DB1-D | Volume_I/Annexes/IWS_ANNEXE_J.tex | D_{\mathrm r} | 12 | D-B1 |
| P-DB2-C-I | Volume_I/IWS_PART_I.tex | R_\infty | 4 | D-B2 |
| P-DB2-C-B | Volume_I/Annexes/IWS_ANNEXE_B.tex | R_\infty | 5 | D-B2 |
| P-DB4-A12-D | Volume_I/Annexes/IWS_ANNEXE_D.tex | a_g, a_x | 8 | D-B4 |
| P-DB4-A12-II | Volume_I/IWS_PART_II.tex | a_g, a_x | 5 | D-B4-COMPL |
| P-DC-RB | Volume_I/IWS_PART_I.tex | \widehat R | 14 | D-C |
| P-DC-GN | Volume_I/IWS_PART_I.tex | \mathfrak G_N | 1 | D-C |
| P-DC-A | Volume_I/IWS_PART_II.tex | \mathcal A_1 | 3 | D-C |
| P-C6-PROF | Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex | profondeur événementielle | 1 | C6 |
| P-B9-K7 | Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex | « jusqu'au septième Kairos » | 3 | B9 |

Contrôles manuels : déclarations doubles de \mathfrak X alignées sur S1 ; libellé de l'annexe G l. 46 (C2) ; « présentation état–loi » : périmètre de contrôle de ≈ 40 occurrences techniques (C4, C4-COMPL) ; « non-commutativité des Kairos » : livre I l. 1380 ; table des énoncés l. 27 (C5) ; « fibre d'opacité » : classement des 10 emplois (B1) ; q → j_0 (17 occurrences, l. 1262–1286) : q reste le paramètre de protocole ; aucun motif lexical sûr (B5-NOT) ; définition de l'application globale (annexe G), raccord du livre III l. 333–344 (D-A1, D-A1-COMPL) ; qualifications de θ (annexe F l. 740–744, 862 ; annexe H l. 63) (D-A2) ; « dans une fibre » (volume II l. 1150) ; renvoi et encadré de l'annexe G (D-A4) ; écriture du reset site par site, sans modification des gardes (S7) ; titre de la l. 571 qualifié (B9.1) (B9).

## Objets — Volume I

| Identifiant | Désignation | Notations canoniques | Statut | Macros |
|---|---|---|---|---|
| I.CORE.HYBRID_SYSTEM | Système hybride du noyau : données (\mathcal X, C, F, D, \mathcal K) | $(\mathcal X,C,F,D,\mathcal K)$ | conservee_sans_arbitrage |  |
| I.CORE.STATE_SPACE | Espace des états du noyau | $\mathcal X$ | conservee_arbitree |  |
| I.CORE.NODAL_VARIABLES | Variables nodales : état rapide, vitesse, trace, pression | $H_i, V_i, \tau_i\in\mathbb R^d ; P_i\in\mathbb R_+$ ; $x=(H,V,\tau,P,A)$ | conservee_sans_arbitrage |  |
| I.CORE.GRAPH | Nœuds, graphe, matrice d'adjacence et matrice relationnelle normalisée | $\mathcal V=\{1,\ldots,N\}, N, d$ ; $A\in\{0,1\}^{N\times N}$ ; $\mathfrak G_N$ ; $\widetilde A(A)=\operatorname{Deg}(A+I)^{-1}(A+I)$ | conservee_sans_arbitrage |  |
| I.CORE.FLOW_JUMP_SETS | Seuil, ensemble de flot et ensemble de saut du noyau | $\Theta>0$ ; $C=\{x:P_i\le\Theta\ \forall i\}$ ; $D=\{x:\exists i,P_i\ge\Theta\}$ | conservee_sans_arbitrage |  |
| I.CORE.KAIROS_OPERATOR | Opérateurs de Kairos nodaux et opérateur sélectionné | $\mathcal K_i:\mathcal D_i\to\mathcal X$ ; $\iota(x), \mathcal K(x)=\mathcal K_{\iota(x)}(x)$ | conservee_arbitree |  |
| I.CORE.REWIRING | Recâblage conservatif : nœud sélectionné, voisinages, similarité, nombre d'arêtes modifiées | $i^\ast, \mathcal N(i^\ast), \mathcal N^c(i^\ast)$ ; $s(i,j)$ ; $m=\min(2,\|\mathcal N(i^\ast)\|,\|\mathcal N^c(i^\ast)\|)$ | conservee_arbitree |  |
| I.CORE.DISSIPATION_PRECONDITIONER | Friction et préconditionneur dépendant de la trace | $\Gamma(\tau)=\gamma_0+\gamma_1\\|\tau\\|$ ; $M(\tau)=Q(\tau)^{-1}$ ; $Q(\tau)=I_d+\frac{\lambda}{1+\\|\tau\\|^2}\tau\tau^\top, \lambda\ge0 ; m_0=\frac1{1+\lambda}$ | conservee_sans_arbitrage |  |
| I.CORE.DYNAMICS_PARAMETERS | Paramètres d'écriture et de couplage de la dynamique nodale | $\alpha, \beta (trace)$ ; $\zeta (couplage \tanh)$ | conservee_sans_arbitrage |  |
| I.B.ENERGY | Énergie sans terme croisé (annexe B) | $E$ | conservee_arbitree |  |
| I.R1.PERMEABILITY | Perméabilité dynamique de l'interface (R1) | $q$ ; $\dot q=\rho(1-q)-\eta qgw$ | conservee_arbitree |  |
| I.R1.REOPENING_RATE | Coefficient de réouverture de la perméabilité (R1) | $\rho$ | conservee_arbitree |  |
| I.C.MODAL_EIGENVALUE | Valeur propre de la matrice relationnelle (mode du réseau) | $\rho$ | conservee_arbitree |  |
| I.E.SPECTRAL_RADIUS | Rayon spectral (analyse de Floquet de R2) | $\rho_{\mathrm{sp}}$ | conservee_arbitree |  |
| I.E.MONODROMY | Matrice fondamentale et matrice de monodromie du bloc réduit (R2) | $\Phi_g(t)$ ; $\mathcal M_g$ ; $A_g(t), R_V=\mathrm{diag}(1,r_V)$ | conservee_arbitree |  |
| I.D.APPROPRIATION | Appropriation d'une interaction (définition par les bassins, annexe D) | $(g,T,\mathcal P)\ \text{appropriée depuis}\ z_0$ | conservee_arbitree |  |
| I.III.EPISODES_HISTORIES | Épisodes, transitions et histoires (livre III) | $\mathcal E, e\in\mathcal E$ ; $\Phi_e:\mathfrak X\to\mathfrak X, \Phi_{\mathcal H}=\Phi_{e_n}\circ\cdots\circ\Phi_{e_1}$ ; $\mathcal H=e_1e_2\cdots e_n, \varepsilon, \mathcal H_1\cdot\mathcal H_2$ | conservee_sans_arbitrage |  |
| I.III.REALIZATION_SPACE | domaine déclaré de réalisations soumises à comparaison observationnelle | $\mathfrak X$ | conservee_arbitree | `\IWSReal` |
| I.III.READING | résolution d'observation | $\mathfrak r$ | cible_arbitree | `\IWSRes` |
| I.III.EXECUTION | Exécution d'une sonde | $\operatorname{Exec}_{\mathcal H}(X)$ | conservee_arbitree |  |
| I.III.RESPONSE | Réponse observée d'une réalisation sous une sonde et une lecture | $\mathcal R_X^{\mathfrak r}(\mathcal H)$ ; $\mathcal R_{\mathcal H_0}(\mathfrak u)$ | cible_arbitree | `\IWSResp` |
| I.G.HISTORY_MONOID | Monoïde libre des histoires sur l'alphabet des épisodes (actifs et délais) | $\mathfrak M=\mathcal E^\ast, (\mathfrak M,\cdot,\varepsilon)$ ; $\mathcal E=\mathcal E_{\mathrm{act}}\cup\mathcal D$ | conservee_arbitree |  |
| I.G.REALIZATION_SPACE | domaine déclaré de réalisations soumises à comparaison observationnelle | $\mathfrak X$ | conservee_arbitree | `\IWSReal` |
| I.G.ADMISSIBLE_CLASS | Classe admissible d'histoires (déclarée) et continuations après un préfixe | $\mathfrak B\subseteq\mathfrak M$ ; $\mathcal H_0^{-1}\mathfrak B$ | conservee_arbitree | `\IWSClass` |
| I.G.RESOLUTION | Résolution : lecture terminale, lecture de chemin, espace d'observation | $\mathcal Y_{\mathfrak r}$ ; $\tau_{\mathfrak r}:\mathfrak X\to\mathcal Y_{\mathfrak r}$ ; $\omega_{\mathfrak r}:\operatorname{Exec}\to\mathcal Y_{\mathfrak r}, \omega_{\mathfrak r}^{\mathrm{fin}}$ | cible_arbitree |  |
| I.G.OBS_EQUIVALENCE | Équivalence observationnelle relative à (\mathfrak B,ρ) et quotient d'observation | $X\sim_{\mathfrak B,\mathfrak r}Y$ ; $\mathfrak X/{\sim_{\mathfrak B,\mathfrak r}}, [X]_{\mathfrak B,\mathfrak r}$ | cible_arbitree | `\IWSEquiv` |
| I.G.ANCHORED_EQUIVALENCE | Équivalences ancrées (en un préfixe fixé ; en tout préfixe) d'une lecture de chemin, relatives à (\mathfrak B,\mathfrak r) | $\mathcal R_X^{\mathfrak r,\mathrm{fin}}(\mathcal H_0\cdot\mathcal H\,;\mathcal H)$ ; $X\sim^{\mathrm{anc}(\mathcal H_0)}_{\mathfrak B,\mathfrak r}Y$ ; $X\sim^{\mathrm{anc}}_{\mathfrak B,\mathfrak r}Y, \mathfrak X/{\sim^{\mathrm{anc}}_{\mathfrak M,\mathfrak r}}$ | conservee_sans_arbitrage |  |
| I.H.SLOW_SUMMARY_VARIABLES | Variables du résumé lent : charge résiduelle, interface rapide, horloge lente, contenu mnésique | $p, \chi, \theta, \mathbf s$ ; $z_4=(p,\chi,\theta,s)$ | conservee_sans_arbitrage |  |
| I.I.OBSERVATION_DISTANCE | distance déclarée sur \mathcal Y_𝔯, locale à l'extinction approchée, non canonique | $d_{\mathfrak r}$ | cible_arbitree |  |
| I.K.CLASS_RESPONSE | application globale de réponse sur 𝔅 | $\mathcal R^{\mathfrak B,\mathfrak r}:\mathfrak X\to(\mathcal Y_{\mathfrak r})^{\mathfrak B},\ X\mapsto(\mathcal R_X^{\mathfrak r}(\mathcal H))_{\mathcal H\in\mathfrak B}$ | cible_arbitree | `\IWSGlobResp` |
| I.K.AUGMENTED_STATE | État augmenté d'une présentation plastique et exécutions plastique / figée | $\widetilde x=(x,\gamma)\in\widetilde X:=X\times\Gamma$ ; $\operatorname{Exec}_{\mathrm{pl}}, \operatorname{Exec}_{\mathrm{fig}}$ | conservee_arbitree |  |
| I.CORE.INPUT | Entrée exogène du noyau | $u_i(t), u, \\|u_i(t)\\|\le u_{\max}$ | conservee_arbitree |  |
| I.CORE.LYAPUNOV | Fonction de Lyapunov pour le flot et sa variation au saut | $\mathcal L, \Delta\mathcal L$ | conservee_arbitree |  |
| I.II.TWO_SYSTEM_COUPLING | Couplage unidirectionnel d'un système source A vers un système B ; intensité du couplage | $g\ge0$ ; $h_X, v_X, \tau_X, X\in\{A,B\}$ | conservee_sans_arbitrage |  |
| I.II.CRITICAL_COUPLING | Seuil critique de couplage (perte de stabilité du repos) | $g_c=\frac{\beta\tau_{\mathrm{ign}}}{\sqrt2\,w}$ | conservee_sans_arbitrage |  |
| I.H.RESPONSE_MAP | Carte de réponse d'une sonde en fonction du contenu survivant | $\mathcal Q_{\mathcal P,\mathfrak r}$ ; $\mathbf s_{\mathrm r}$ ; $\mathcal Q_{\mathcal P,\mathfrak r}(s)=\mathcal Q_{\mathcal P,\mathfrak r}(s\mathbf u_1)$ | cible_arbitree | `\IWSRespMap` |
| I.L.SEPARATION_GEOMETRY | Profondeur de séparabilité et pseudo-ultramétrique d'observation | $\ell_{c,\mathfrak B,\mathfrak r}(X,Y)$ ; $d_{c,\mathfrak B,\mathfrak r}(X,Y)=\exp[-\ell_{c,\mathfrak B,\mathfrak r}(X,Y)]$ | cible_arbitree |  |
| I.CORE.FAST_STATE | État rapide H_i | $H_i\in\mathbb R^d$ | conservee_sans_arbitrage |  |
| I.CORE.VELOCITY | Vitesse V_i (non nécessairement physique) | $V_i\in\mathbb R^d$ | conservee_sans_arbitrage |  |
| I.CORE.TRACE | Trace τ_i | $\tau_i\in\mathbb R^d$ | conservee_arbitree |  |
| I.CORE.PRESSURE | Pression de Kairos P_i (non physique) | $P_i\in\mathbb R_+$ | conservee_sans_arbitrage |  |
| I.CORE.WRITE_RATE | Taux d'écriture interne de la trace α | $\alpha>0$ | conservee_sans_arbitrage |  |
| I.CORE.FORGET_RATE | Taux d'oubli de la trace β | $\beta>0$ | conservee_sans_arbitrage |  |
| I.CORE.COUPLING_GAIN | Gain du couplage relationnel ζ | $\zeta$ | conservee_sans_arbitrage |  |
| I.CORE.PRESSURE_GAIN_H | Coefficient de contribution de ‖H_i‖ à la pression κ_1 | $\kappa_1$ | conservee_sans_arbitrage |  |
| I.CORE.PRESSURE_GAIN_V | Coefficient de contribution de ‖V_i‖ à la pression κ_2 | $\kappa_2$ | conservee_sans_arbitrage |  |
| I.CORE.PRESSURE_RELAXATION | Taux de relaxation de la pression κ_3 | $\kappa_3$ | conservee_sans_arbitrage |  |
| I.CORE.PRESSURE_RESET | Coefficient de relaxation de la pression au saut r_P | $r_P\in[0,1)$ | conservee_arbitree |  |
| I.CORE.VELOCITY_RESET | Coefficient de relaxation de la vitesse au saut r_V | $r_V\in[0,1)$ | conservee_arbitree |  |
| I.CORE.FRICTION | Friction dépendant de la trace Γ(τ) | $\Gamma(\tau)=\gamma_0+\gamma_1\\|\tau\\|$ | conservee_sans_arbitrage |  |
| I.CORE.FRICTION_COEFFS | Friction minimale γ_0 et dépendance de la friction à la trace γ_1 | $\gamma_0>0$ ; $\gamma_1\ge0$ | conservee_sans_arbitrage |  |
| I.CORE.TRACE_METRIC | Matrice Q(τ) | $Q(\tau)=I_d+\frac{\lambda}{1+\\|\tau\\|^2}\tau\tau^\top$ | conservee_sans_arbitrage |  |
| I.CORE.PRECONDITIONER | Préconditionneur M(τ)=Q(τ)^{-1} | $M(\tau)=Q(\tau)^{-1}$ | conservee_sans_arbitrage |  |
| I.CORE.ANISOTROPY | Anisotropie du préconditionneur historique λ | $\lambda\ge0$ | conservee_sans_arbitrage |  |
| I.CORE.COERCIVITY | Constante de coercivité m_0 du préconditionneur | $m_0=\frac1{1+\lambda}$ | conservee_sans_arbitrage |  |
| I.CORE.THRESHOLD | Seuil de déclenchement des Kairos Θ | $\Theta>0$ | conservee_sans_arbitrage |  |
| I.CORE.FLOW_SET | Ensemble de flot du noyau C | $C=\{x\in\mathcal X:P_i\le\Theta\ \forall i\}$ | conservee_arbitree |  |
| I.CORE.JUMP_SET | Ensemble de saut du noyau D | $D=\{x\in\mathcal X:\exists i,P_i\ge\Theta\}$ | conservee_arbitree |  |
| I.CORE.NODES | Ensemble des nœuds \mathcal V et nombre de nœuds N | $\mathcal V=\{1,\ldots,N\}, N$ | conservee_arbitree |  |
| I.CORE.DIMENSION | Dimension interne d d'un nœud | $d$ | conservee_arbitree |  |
| I.CORE.ADJACENCY | Matrice d'adjacence A | $A\in\{0,1\}^{N\times N}$ | conservee_arbitree |  |
| I.CORE.GRAPH_SPACE | Ensemble des graphes admissibles \mathfrak G_N | $\mathfrak G_N$ | conservee_arbitree |  |
| I.CORE.RELATIONAL_MATRIX | Matrice relationnelle normalisée \widetilde A | $\widetilde A(A)=\operatorname{Deg}(A+I)^{-1}(A+I)$ ; $\operatorname{Deg}(B)=\operatorname{diag}(\sum_jB_{ij})$ | conservee_sans_arbitrage |  |
| I.CORE.SIMILARITY | Similarité de traces s(i,j) | $s(i,j)=\frac{\langle\tau_i,\tau_j\rangle}{\\|\tau_i\\|\\|\tau_j\\|}$ | conservee_arbitree |  |
| I.H.RESIDUAL_LOAD | Pression ou charge résiduelle p (résumé lent) | $p$ | conservee_sans_arbitrage |  |
| I.H.FAST_INTERFACE | Variable d'interface rapide χ (résumé lent) | $\chi$ | conservee_arbitree |  |
| I.H.SLOW_CLOCK | Horloge ou phase lente intermédiaire θ (résumé lent) | $\theta$ | conservee_arbitree |  |
| I.H.MEMORY_CONTENT | Contenu mnésique survivant \mathbf s | $\mathbf s$ | conservee_arbitree |  |
| I.G.OBS_SPACE | Espace d'observation \mathcal Y_ρ | $\mathcal Y_{\mathfrak r}$ | cible_arbitree | `\IWSObs` |
| I.G.TERMINAL_READING | Lecture terminale τ_ρ | $\tau_{\mathfrak r}:\mathfrak X\to\mathcal Y_{\mathfrak r}$ | cible_arbitree |  |
| I.G.PATH_READING | Lecture de chemin ω_ρ | $\omega_{\mathfrak r}:\operatorname{Exec}\to\mathcal Y_{\mathfrak r}, \omega_{\mathfrak r}^{\mathrm{fin}}$ | cible_arbitree |  |
| I.III.EPISODES | Épisodes e∈\mathcal E (livre III) | $\mathcal E, e\in\mathcal E$ | conservee_arbitree |  |
| I.III.TRANSITIONS | Transitions Φ_e et Φ_{\mathcal H} | $\Phi_e:\mathfrak X\to\mathfrak X, \Phi_{\mathcal H}=\Phi_{e_n}\circ\cdots\circ\Phi_{e_1}$ | conservee_arbitree |  |
| I.III.HISTORIES | Histoires \mathcal H=e_1\cdots e_n, histoire vide ε, concaténation | $\mathcal H=e_1e_2\cdots e_n, \varepsilon, \mathcal H_1\cdot\mathcal H_2$ | conservee_sans_arbitrage |  |
| I.II.COUPLING_INTENSITY | Intensité du couplage g | $g\ge0$ | conservee_sans_arbitrage |  |
| I.II.TWO_SYSTEM_STATES | Variables réduites des systèmes A et B | $h_X, v_X, \tau_X, X\in\{A,B\}$ ; $w=\tanh(x_A)$ | conservee_arbitree |  |
| I.II.APPROPRIATION | Appropriation d'une interaction (définition par les bassins, livre II) | $(g,T,\mathcal P)\ \text{appropriée depuis}\ z_0 ; y_T=\Phi^T_{g,\mathcal P}(z_0)$ ; $\omega_0(y_T)=\mathcal A_1,\ \omega_0(z_0)=\mathcal A_0,\ \mathcal A_1\neq\mathcal A_0$ | cible_arbitree |  |
| I.II.INTERFACE_PRIMING | Amorçage d'interface | $amorçage d'interface$ | conservee_sans_arbitrage |  |
| I.II.AUTONOMOUS_ATTRACTORS | Attracteurs autonomes du système receveur | $\mathcal A, \mathcal A_0, \mathcal A_1$ | conservee_arbitree |  |
| I.D.CONTACT_PROTOCOL | Protocole de mise sous contact \mathcal P | $\mathcal P$ | conservee_arbitree |  |
| I.D.INTERACTION_MAP | Application d'interaction Φ^T_{g,\mathcal P} | $\Phi^T_{g,\mathcal P}$ | conservee_arbitree |  |
| I.D.LIMIT_SET | Ensemble limite sous la dynamique autonome ω_0(z) | $\omega_0(z)$ | conservee_sans_arbitrage |  |
| I.A.CONTINUOUS_STATE | État continu à graphe fixé z=(H,V,τ,P) | $z=(H,V,\tau,P)$ | conservee_arbitree |  |
| I.A.NORM_INF2 | Norme ‖·‖_{∞,2} | $\\|Y\\|_{\infty,2}=\max_i\\|Y_i\\|_2$ | conservee_sans_arbitrage |  |
| I.A.FIXED_GRAPH_FIELD | Champ de vecteurs à graphe fixé F_A(t,z) | $\dot z=F_A(t,z)$ | conservee_sans_arbitrage |  |
| I.A.PRECOND_SPECTRUM | Valeurs propres parallèles q_∥(τ), m_∥(τ) et constante de Lipschitz L_M(λ) | $q_\parallel(\tau), m_\parallel(\tau)$ ; $L_M(\lambda)=\frac{\lambda}{\sqrt{1+\lambda}}(1+\frac{3\sqrt3}{8})$ | conservee_sans_arbitrage |  |
| I.CORE.TRACE_BOUND | Borne uniforme de trace \bar τ | $\bar\tau_i:=\max(\\|\tau_i(0)\\|,\alpha\sqrt d/\beta)$ ; $\bar\tau (annexes A–B)$ | conservee_sans_arbitrage |  |
| I.A.FORCING_BOUND | Borne du forçage B=ζ√d+u_max | $B=\zeta\sqrt d+u_{\max}$ | conservee_sans_arbitrage |  |
| I.A.FINITE_HORIZON_BOUNDS | Bornes sur horizon fini R_T, K_T, δ_T | $R_T$ ; $K_T$ ; $\delta_T$ | conservee_arbitree |  |
| I.B.CROSS_TERM_PARAMETER | Paramètre du terme croisé ε de la fonctionnelle \mathcal L | $\varepsilon>0$ | conservee_arbitree |  |
| I.B.UNIFORM_BOUNDS | Bornes uniformes \bar Γ, μ et forçage f_i | $\bar\Gamma=\gamma_0+\gamma_1\bar\tau$ ; $\mu=L_M(\lambda)(\alpha\sqrt d+\beta\bar\tau)$ ; $f_i(t)$ | conservee_sans_arbitrage |  |
| I.B.LYAPUNOV_CONSTANTS | Constantes d'équivalence et de décroissance c^±, A_V, A_H, a, b, d_0 | $c^{-}, c^{+}$ ; $A_V, A_H$ ; $a, b, d_0$ | conservee_arbitree |  |
| I.B.JUMP_ENVELOPE | Facteur de saut q, facteur de fenêtre r_J, bornes R et \widehat R, constante C=b/(2a) | $q=\frac{\varepsilon^2}{c^-m_0}$ ; $r_J=(1+q)^N$ ; $R, \widehat R=r_J(R+R_\infty)$ ; $R_\infty=b/(2a)$ ; $\widehat R=r_J(R+R_\infty)$ | cible_arbitree |  |
| I.B.CONDITION_S | Condition suffisante (S) de contrôle pendant le flot | $(S)\ \mu<\frac{3m_0\gamma_0}{4(1+\bar\Gamma^2/m_0)}$ | conservee_arbitree |  |
| I.B.CONDITION_ZR | Condition (Z_R^♯) sur les fenêtres de saut | $(Z_R^\sharp)\ R\ge2r_JC$ | conservee_sans_arbitrage |  |
| I.C.HOMOGENEOUS_MANIFOLD | Variété homogène Δ du réseau | $\Delta=\{H_i=h,V_i=v,\tau_i=\theta,P_i=p\ \forall i\}$ | conservee_arbitree |  |
| I.C.REDUCED_VARIABLES | Variables réduites (h,v,θ,p) sur Δ | $h,v,\theta\in\mathbb R^d, p\in\mathbb R_+$ | conservee_arbitree |  |
| I.C.INTERNAL_DIAGONAL | Diagonale des composantes internes \mathcal D (d=2) | $\mathcal D=\{h=(x,x),v=(y,y),\theta=(\theta_D,\theta_D)\}$ | cible_arbitree | `\IWSDiag` |
| I.C.STRUCTURAL_EQUILIBRIUM | Équilibre structurel (h*,v*,θ*) et amplitude commune x_q | $v^\ast=0, \theta^\ast=k\tanh(h^\ast)$ ; $x=\zeta\Lambda_q(x)\tanh x, x_q$ | conservee_arbitree |  |
| I.C.AMPLITUDE_FACTOR | Facteurs Λ(h), Λ_q(x), Λ_q(x;k) et rapport k=α/β | $k=\alpha/\beta$ ; $\Lambda_q(x)=1+\frac{\lambda qk^2\tanh^2x}{1+qk^2\tanh^2x}$ ; $\Lambda_q(x;k)$ | conservee_arbitree |  |
| I.C.IGNITION_TRACE_THRESHOLD | Seuil de trace τ_ign qui déstabilise le repos | $\tau_{\mathrm{ign}}=\sqrt{\frac{1-\zeta}{\zeta(1+\lambda)-1}}$ | conservee_sans_arbitrage |  |
| I.C.PARALLEL_STIFFNESS | Rappel effectif dans la direction de la trace m(r) | $m(r)=\frac{1+r^2}{1+(1+\lambda)r^2}$ ; $m'(r), m''(r)$ | conservee_arbitree |  |
| I.C.REFERENCE_PARAMETERS | Jeu de paramètres de référence | $ζ=0,8 ; λ=2 ; α=0,45 ; β=0,12 ; γ_0=0,25 ; γ_1=1,25 ; κ_1=0,6 ; κ_2=0,4 ; κ_3=0,5 ; Θ=1,25 ; r_P=0,35 ; r_V=0,5 ; d=2$ | conservee_sans_arbitrage |  |
| I.C.EQUILIBRIUM_JACOBIAN | Jacobien J_* et coefficients de Routh–Hurwitz (a_2,a_1,a_0) | $J_\ast$ ; $p(s)=s^3+a_2s^2+a_1s+a_0$ | conservee_arbitree |  |
| I.C.DIAGONAL_STABILITY_BLOCKS | Blocs transverses J_⊥, J_± et coefficients κ_±, b_±, b_⊥ | $J_\perp^{\mathrm{axe}}, J_\pm$ ; $\kappa_\pm, b_\pm, b_\perp$ | conservee_sans_arbitrage |  |
| I.C.ACTIVE_WELL_CYCLE | Pression asymptotique p_∞ du puits actif et période Δ_p des cascades | $p_\infty=\frac{\kappa_1}{\kappa_3}\\|h^\ast\\|$ ; $\Delta_p$ | conservee_arbitree |  |
| I.C.LYAPUNOV_LAMBDA0 | Fonction de Lyapunov \mathcal V(h,v) du cas λ=0 | $\mathcal V(h,v)=\frac12\\|v\\|^2+\frac12\\|h\\|^2-\zeta\sum_k\log\cosh h_k$ | conservee_arbitree |  |
| I.D.SOURCE_PROJECTION | Projection du système source w=tanh(x_A) | $w=\tanh(x_A)=0{,}98006$ | conservee_sans_arbitrage |  |
| I.D.REST_LOAD | Charge de trace au repos forcé θ_0(g), r_0(g) | $\theta_0(g)=gw/\beta$ ; $r_0(g)=\sqrt2\,gw/\beta$ ; $\theta_\infty=gw/\beta$ | conservee_arbitree |  |
| I.D.EQUILIBRIUM_RESIDUAL | Résidu de la branche F(x,g), F_g(x) et quotient G(x,g) | $F(x,g)=m(r(x,g))x-\zeta\tanh x$ ; $G(x,g)$ ; $F_g(x)$ | conservee_arbitree |  |
| I.D.RESISTANT_BRANCH | Branche résistante x_res(g) | $x_{\mathrm{res}}(g)=-\frac{w}{\alpha}(g-g_c)+0{,}3220(g-g_c)^2+O(\cdot)$ | conservee_sans_arbitrage |  |
| I.D.BRANCH_EXPANSION_COEFFS | Coefficients du développement de la branche (r_c, m_1, m_2, A, B, δ, a_1, a_2, a_xx, a_xg, a_gg, c_1, c_2) | $r_c=\tau_{\mathrm{ign}}, m_1, m_2$ ; $A=\sqrt2\alpha/\beta, B=\sqrt2 w/\beta, \delta=g-g_c$ ; $a_g, a_x, a_{xx}, a_{xg}, a_{gg}, c_1, c_2$ ; $F_g(x)=x[a_{g}(g-g_c)+a_{x}x+a_3x^2+\cdots], a_{g}<0, a_{x}<0$ ; $c_2=-\frac{\zeta c_1^2}{3m_1A}$ | cible_arbitree |  |
| I.D.HOPF_THRESHOLD | Seuil de Hopf g_H et pulsation ω_H de la branche résistante (R0) | $g_H=0{,}1285$ ; $\omega_H=\sqrt{a_1}\simeq0{,}334$ ; $g_H^0 (notation R0, annexe E)$ | conservee_sans_arbitrage |  |
| I.D.CAPTURE_THRESHOLD | Seuil de capture g_ign(x_0,v_0,θ_0;\mathcal P) | $g_{\mathrm{ign}}(x_0,v_0,\theta_0;\mathcal P)\simeq0{,}0556$ | conservee_sans_arbitrage |  |
| I.D.MIN_EXPOSURE_TIME | Durée minimale d'exposition T^*(g;z_0,\mathcal P) | $T^\ast(g;z_0,\mathcal P)=\inf\{T>0:(g,T,\mathcal P)\text{ appropriée}\}$ ; $T^\ast(g)$ | conservee_arbitree |  |
| I.D.LINEAR_PREDICTOR | Prédicteur linéaire de T^* : charge θ^{(0)}_{g,T}, matrice A_{g,T}(t), selle x_u, T^*_lin | $\theta^{(0)}_{g,T}, r^{(0)}_{g,T}$ ; $A_{g,T}(t)$ ; $x_u=0{,}0717$ ; $T^\ast_{\mathrm{lin}}(g)$ | conservee_arbitree |  |
| I.D.EFFECTIVE_WRITE_RATE | Taux d'écriture effectif α_eff=α±g et seuil de compétition g_comp | $\alpha_{\mathrm{eff}}=\alpha\pm g$ ; $k_{\mathrm{eff}}$ ; $\zeta_{\inf}(k)$ ; $g_{\mathrm{comp}}=0{,}3757$ | conservee_arbitree |  |
| I.R1.CLOSURE_RATE | Coefficient de fermeture de la perméabilité η (R1) | $\eta>0$ | conservee_arbitree |  |
| I.R1.EFFECTIVE_COUPLING | Couplage effectif g_eff(t;g)=gq(t), plafond g_eff^∞ | $g_{\mathrm{eff}}(t;g)=gq(t)$ ; $g_{\mathrm{eff}}^\infty(g)=\frac{\rho g}{\rho+\eta gw}$ | conservee_sans_arbitrage |  |
| I.R1.TRANSPORTED_THRESHOLD | Seuil d'un modèle R0 transporté par R1 : g_⋆^0, g_⋆^{R1}, g_c^{R1} | $g_\star^0$ ; $g_\star^{R1}=\frac{\rho g_\star^0}{\rho-\eta wg_\star^0}$ ; $g_c^{R1}$ | conservee_sans_arbitrage |  |
| I.R2.INTERFACE_VARIABLE | Variable d'interface χ de R2 (et vecteur \boldsymbol χ) | $\dot\chi=gw-\lambda_\chi\chi$ ; $\boldsymbol\chi=(\chi,\chi)$ | conservee_arbitree |  |
| I.R2.RELAXATION_RATE | Taux de relaxation λ_χ de l'interface | $\lambda_\chi$ | conservee_sans_arbitrage |  |
| I.R2.QUANTUM_GAIN | Gain des quanta κ_Q | $\kappa_Q$ | conservee_sans_arbitrage |  |
| I.R2.RESET_FRACTION | Fraction de décharge r_χ de l'interface | $r_\chi$ | conservee_sans_arbitrage |  |
| I.R2.PRESSURE_GAIN | Gain de pression κ_χ de l'interface | $\kappa_\chi$ | conservee_sans_arbitrage |  |
| I.R2.PARAMETERS | Paramètres de l'interface R2 | $\lambda_\chi, \kappa_Q, r_\chi, \kappa_\chi$ | conservee_sans_arbitrage |  |
| I.R2.EVENT_CYCLE | Cycle événementiel de R2 : charge χ_∞, période Δ, charges χ_*^±, trace θ_∞^±, moyenne \bar θ | $\chi_\infty(g)=gw/\lambda_\chi$ ; $\Delta, \Delta_n$ ; $\chi_\ast^\pm(\Delta), \chi_n^\pm$ ; $\theta_\infty^\pm, \theta_n^\pm$ ; $\bar\theta=\frac{\kappa_Q\chi_\ast^-}{\beta\Delta}$ | conservee_arbitree |  |
| I.R2.RETURN_MAP | Application de retour \mathcal R_g de la charge d'interface | $\chi_{n+1}^+=\mathcal R_g(\chi_n^+)$ | conservee_arbitree |  |
| I.R2.EVENT_THRESHOLD | Seuil d'activité événementielle soutenue g_K | $g_K=\frac{\Theta\kappa_3\lambda_\chi}{\kappa_\chi\sqrt2w}=0{,}03608$ | conservee_sans_arbitrage |  |
| I.R2.FLOQUET_THRESHOLD | Seuil de Floquet g_F, approximation g_F^{qs}, multiplicateur μ_max, seuil par composante θ_ign | $g_F=0{,}0763$ ; $g_F^{qs}=0{,}0760$ ; $\mu_{\max}(g)=\rho_{\mathrm{sp}}(\mathcal M_g)$ ; $\theta_{\mathrm{ign}}=\tau_{\mathrm{ign}}/\sqrt2$ | conservee_sans_arbitrage |  |
| I.R2.APPROPRIATION_THRESHOLD | Seuil d'appropriation sous R2 g_app^{R2}(x_0;\mathcal P) et borne g_H^{R2} | $g_{\mathrm{app}}^{R2}(x_0;\mathcal P)=0{,}1632$ ; $g_H^{R2}>0{,}30$ ; $\Delta g_{\mathrm{app}}$ | conservee_sans_arbitrage |  |
| I.F.STATUS_LABELS | Étiquettes de statut [PROP-NUM], [NUM], [CTRL] | $[PROP-NUM], [NUM], [CTRL]$ | conservee_sans_arbitrage |  |
| I.F.TWO_EXPOSURE_PROTOCOL | Protocole des deux expositions : délai D, durée sous-critique T_sub, durée T_2 | $g=0{,}18, T_{\mathrm{sub}}=41{,}9, D\in\{2,\ldots,60\}$ ; $T_2, T_1^\ast, T_2^\ast$ | conservee_arbitree |  |
| I.F.PHASE_PREDICTOR | Prédicteur de phase : pulsation ω de la spirale libre, extrapolation x_lib, temps de recharge t_c, charge livrée Q_net | $\omega=\sqrt{(1-\zeta)-\gamma_0^2/4}$ ; $x_{\mathrm{lib}}(t), (x_d,v_d,\theta_d)$ ; $t_c=4{,}74$ ; $Q_{\mathrm{net}}=\sum_n\kappa_Q\chi_n^-$ | conservee_sans_arbitrage |  |
| I.F.INTERFACE_MEMORY | Mémoire lente d'interface : scalaire s (ε_s, c_s) et vectorielle \boldsymbol s | $\dot s=\varepsilon_s(\chi-s)$ ; $\kappa_Q(s)=\kappa_Q(1+c_ss)$ ; $\mathbf s\in\mathbb R^2, \langle\mathbf s,\widehat{\boldsymbol\chi}\rangle$ ; $\dot{\mathbf s}=\varepsilon_s(\boldsymbol\chi-\mathbf s)$ | cible_arbitree | `\IWSMem` |
| I.III.RESPONSE_EQUIVALENCE | Équivalence en réponse X∼_{𝔅,ρ}Y (livre III) | $X\sim_{\mathfrak B,\mathfrak r}Y\iff\forall\mathcal H\in\mathfrak B,\ \mathcal R_X^{\mathfrak r}(\mathcal H)=\mathcal R_Y^{\mathfrak r}(\mathcal H)$ | cible_arbitree | `\IWSEquiv` |
| I.III.SEPARATING_HISTORY | Histoire séparatrice | $\mathcal H\in\mathfrak B,\ \mathcal R_X^{\mathfrak r}(\mathcal H)\neq\mathcal R_Y^{\mathfrak r}(\mathcal H)$ | cible_arbitree |  |
| I.III.FUNCTIONAL_HISTORY_EQUIVALENCE | Équivalence fonctionnelle entre histoires \mathcal H_1≡\mathcal H_2 | $\mathcal H_1\equiv\mathcal H_2$ | conservee_arbitree |  |
| I.III.SURVIVING_CONTENT | Contenu survivant d'une histoire | $contenu survivant$ | conservee_sans_arbitrage |  |
| I.III.SUBCRITICAL_EPISODE | Épisode sous-critique ; histoire compressible | $e_k sous-critique$ | conservee_sans_arbitrage |  |
| I.III.REST_REALIZATION | Réalisation au repos à mémoire lente donnée X_repos[\vec s] | $X_{\mathrm{repos}}[\vec s]$ ; $X^{\mathrm{repos}}_{P,\Delta}$ | conservee_sans_arbitrage |  |
| I.III.SLOW_MEMORY | Mémoire lente \vec s, \vec s_{\mathcal H} (livre III) | $\vec s, \vec s_{\mathcal H}$ ; $\dot{\vec s}=\varepsilon_s(\vec\chi-\vec s)$ | conservee_arbitree |  |
| I.III.RESIDUAL_CONTRIBUTION | Contribution résiduelle \vec r(e), \vec r(e;\vec s) et poids de récence w_k | $\vec s_{\mathcal H}=\sum_k w_k\vec r(e_k)$ ; $\vec r(e;\vec s)$ | conservee_arbitree |  |
| I.III.COMPOSITION_EFFECT | Effet de composition ; épisode conditionnel | $effet de composition$ ; $épisode conditionnel (relatif à X_1, X_2 et au protocole)$ | conservee_arbitree |  |
| I.III.RELAXATION_PROTOCOL | Protocole de relaxation \mathcal L, \mathcal L_Δ | $\mathcal L$ ; $\mathcal L_\Delta$ | conservee_arbitree |  |
| I.III.ACCESSIBILITY | Ensemble des réponses accessibles Acc_{𝔅,ρ}(X) | $\operatorname{Acc}_{\mathfrak B,\mathfrak r}(X)=\{\mathcal R_X^{\mathfrak r}(\mathcal H);\mathcal H\in\mathfrak B\}$ | cible_arbitree |  |
| I.III.PROBE_FAMILY | Famille paramétrée de sondes u∈Ω⊂R^m, \mathcal H_u, \mathfrak B_Ω | $\mathfrak u\in\mathfrak U\subset\mathbb R^m$ ; $\mathcal H_{\mathfrak u}$ ; $\mathfrak B_{\mathfrak U}$ | cible_arbitree | `\IWSProbe` `\IWSProbeDom` |
| I.III.RESPONSE_REGION | Région de réponse S_A(X) et frontière de réponse ∂_Ω S_A(X) | $S_A(X)=\{\mathfrak u\in\mathfrak U;\mathcal R_X^{\mathfrak r}(\mathcal H_{\mathfrak u})=A\}$ ; $\partial_{\mathfrak U} S_A(X)$ | cible_arbitree |  |
| I.III.NEIGHBOURHOOD_GRAPH | Graphe des voisinages \mathcal G_{Ω,ρ}(X) | $\mathcal G_{\mathfrak U,\mathfrak r}(X)$ | cible_arbitree |  |
| I.III.FOLD_SEAM | Pli et couture d'une frontière de réponse | $A\|B\|A (indice de pli)$ ; $couture$ | conservee_sans_arbitrage |  |
| I.III.RESPONSE_GEOMETRY | Géométrie de réponse | $géométrie de réponse de X relative à (𝔅,ρ)$ | conservee_sans_arbitrage |  |
| I.H.REGRAINING | Regraine canonique \mathcal G et configuration mécanique y_0 | $\Phi_{\mathcal G}(y,p,\chi,\theta,\mathbf s)=(y_0,p,\chi,\theta,\mathbf s)$ | conservee_arbitree |  |
| I.H.EXTINCTION_REGIME | Régime d'extinction exacte Σ_ext et état réduit X_r(\mathbf s) | $(aucun symbole) régime d'extinction exacte ; p = χ = θ = 0$ ; $X_{\mathrm r}(\mathbf s)=(y_0,0,0,0,\mathbf s)$ | cible_arbitree |  |
| I.H.REDUCTION_HYPOTHESES | Hypothèses de réduction O1, (E1)–(E3), A-H1 | $O1$ ; $(E1), (E2), (E3)$ ; $A-H1$ | conservee_arbitree |  |
| I.H.CONTENT_SPACE | espace des contenus survivants | $\mathcal C$ | cible_arbitree | `\IWSContents` |
| I.H.PROBE | Sonde \mathcal P (annexes H–K) | $\mathcal P$ | conservee_arbitree |  |
| I.H.APPROPRIATION_SET | Ensemble d'appropriation A_{\mathcal P,ρ}⊆\mathcal S et frontière ∂A_{\mathcal P,ρ} | $A_{\mathcal P,\mathfrak r}$ ; $\partial A_{\mathcal P,\mathfrak r}$ ; $\partial_\Lambda\mathcal Q_{\mathcal P,\mathfrak r}^{-1}(1)$ | cible_arbitree |  |
| I.H.PREFIX | Préfixe complet \mathcal A=\mathcal A_act·\mathcal D·\mathcal G | $\mathcal A$ ; $\mathcal A_{\mathrm{act}}\cdot\mathcal D\cdot\mathcal G$ | conservee_arbitree |  |
| I.H.WRITING_MAP | Carte totale d'écriture S_{\mathcal A} et écriture nette δ_{\mathcal A} | $S_{\mathcal A}:I\to\mathbb R$ ; $S_{\mathcal A}(s_0)=s_0+\delta_{\mathcal A}(s_0)$ ; $S_{\mathcal A}:I\to\Lambda$ | conservee_sans_arbitrage |  |
| I.H.SWITCH_POINT | Commutation de la sonde nue s^⋆ et points de bascule b | $s^\star$ ; $S_{\mathcal A}(b)=s^\star$ | conservee_arbitree |  |
| I.H.ALIGNED_SCALAR_DOMAIN | Domaine scalaire des contenus alignés Λ | $\Lambda=\{s\in\mathbb R\mid s\mathbf u_1\in\mathcal C\}$ | creation_G09 |  |
| I.I.ALIGNED_SLOW_STATE | État lent aligné z=(p,χ,θ,s)∈Z | $z=(p,\chi,\theta,s)\in Z\subseteq\mathbb R^4$ ; $Z_{\mathrm{ext}}=\{(0,0,0,s)\}$ ; $z_4$ | conservee_arbitree |  |
| I.I.ALIGNED_SUBSPACE | Sous-espace aligné \mathcal M_al et direction \mathbf u_1 | $\mathcal M_{\mathrm{al}}$ ; $\mathbf u_1=(1,1)/\sqrt2$ | conservee_arbitree |  |
| I.I.INJECTION | Injection canonique ι(z;ssc) et variable additionnelle ssc | $\iota(z;ssc)=(y_0,p,\chi\mathbf u_1,\theta\mathbf u_1,s\mathbf u_1,ssc)$ | conservee_sans_arbitrage |  |
| I.I.CLOSURE_HYPOTHESES | Hypothèses de fermeture (A1)–(A4) | $(A1), (A2), (A3), (A4)$ | conservee_arbitree |  |
| I.I.SLOW_RESPONSE_MAP | Carte de réponse sur l'état lent aligné \widehat Ω_{\mathcal P,ρ} | $\widehat{\mathcal Q}_{\mathcal P,\mathfrak r}:Z\to\mathcal Y_{\mathfrak r}$ | cible_arbitree | `\IWSRespMap` |
| I.I.SLOW_APPROPRIATION_SET | Ensemble d'appropriation A_{\mathcal P,ρ}⊆Z et frontière Σ_{\mathcal P,ρ}=∂_Z A | $A_{\mathcal P,\mathfrak r}\subseteq Z$ ; $\mathcal F_{\mathcal P,\mathfrak r}=\partial_Z A_{\mathcal P,\mathfrak r}$ | cible_arbitree | `\IWSFront` |
| I.I.DEPOSIT_MAP | Carte de dépôt H:I→Z d'une famille historique | $H:I\to Z$ | conservee_sans_arbitrage |  |
| I.I.COORDINATE_ACTIVITY | Activité ponctuelle, locale, globale d'une coordonnée ; ablation abl_i | $\operatorname{abl}_i(z)$ ; $codage 0 / L / P+L$ | conservee_sans_arbitrage |  |
| I.J.DOMAINS | Domaines causal D_c, markovien D_m, réalisable D_r (D:=D_r) | $D_{\mathrm r}\subseteq D_{\mathrm m}\subseteq D_{\mathrm c}\subseteq Q$ ; $D_{\mathrm r}\subseteq D_{\mathrm m}\subseteq D_{\mathrm c}\subseteq Q$ | cible_arbitree |  |
| I.J.SIGNATURE | Signature combinatoire d'exécution κ(q)∈\mathcal K | $\kappa(q)\in\mathcal K$ | conservee_arbitree |  |
| I.J.HYBRID_CELLS | Cellules hybrides C_k et lieu de recomposition K_κ | $C_k=\operatorname{int}_{D_{\mathrm r}}\{\kappa=k\}$ ; $K_\kappa=D_{\mathrm r}\setminus\bigcup_kC_k$ | cible_arbitree |  |
| I.J.CELL_RESPONSE | Carte de réponse \widehat Ω_ρ sur D, frontière Σ=Σ_K⊔⨆Σ_C, factorisation L_C∘E_C, observable g_C | $\widehat{\mathcal Q}_{\mathfrak r}:D_{\mathrm r}\to\mathcal Y_{\mathfrak r}$ ; $A, \mathcal F=\partial_{D_{\mathrm r}}A$ ; $\mathcal F_C, \mathcal F_K$ ; $E_C, L_C, g_C$ | cible_arbitree | `\IWSRespMap` `\IWSFront` |
| I.J.TRANSITION_TYPES | Types de transition C, K, mixte le long d'un chemin γ | $type C, type K, type mixte$ ; $\gamma:I\to D, t_\ast$ | conservee_sans_arbitrage |  |
| I.K.PLASTIC_VARIABLE | Variable plastique γ∈Γ et sa dynamique (G, K_e ; r_γ, ε_γ) | $\gamma\in\Gamma$ ; $\dot\gamma=G(\gamma,x,u), \gamma^+=K_e(\gamma,x)$ ; $\gamma^+=\gamma(1-r_\gamma), \dot\gamma=\varepsilon_\gamma(1-\gamma)$ | conservee_arbitree |  |
| I.K.PRESENTATIONS | présentation état–loi (sens général de « présentation » conservé) | $\dot x=F_\gamma(x,u), x^+=J_{\gamma,e}(x)$ ; $(\Psi,\mathcal G_{\mathrm{pl}}), (\Psi\oplus\gamma,\mathcal G_{\mathrm{fig}})$ ; $\mathcal R^{\mathfrak r}_{\mathrm{pl}}, \mathcal R^{\mathfrak r}_{\mathrm{fig}}$ | cible_arbitree |  |
| I.K.EQUIVALENCE_HYPOTHESES | Hypothèses (P1)–(P6) de l'équivalence de présentation | $(P1)–(P6)$ | conservee_arbitree |  |
| I.K.FIVE_CLOCK_STATE | Extension plastique z_5=(p,χ,θ,s,γ), Z_5, projection π_4 | $z_5=(p,\chi,\theta,s,\gamma)\in Z_5$ ; $\pi_4:Z_5\to Z_4$ | conservee_sans_arbitrage |  |
| I.K.EXTENDED_RESPONSE | Carte \widehat Ω^{(5)}, ensemble A^{(5)}, frontière Σ^{(5)} et section Σ^γ | $\widehat{\mathcal Q}^{(5)}_{\mathcal P,\mathfrak r}, \widehat{\mathcal Q}^{(4)}_{\mathcal P,\mathfrak r}$ ; $A^{(5)}, \mathcal F^{(5)}, \mathcal F^{\gamma}$ | cible_arbitree | `\IWSRespMap` `\IWSFront` |
| I.K.SPECIES_INDIVIDUAL_DECISION | Décision D-08 : frontière espèce/individu déclarative | $D-08$ | conservee_sans_arbitrage |  |
| I.K.ACTIVE_CLOCK_SPECTRUM | Spectre des horloges actives | $spectre des horloges actives ; hiérarchie p<χ<θ<s<γ$ | conservee_sans_arbitrage |  |
| I.L.SEPARATORS | Ensemble des histoires séparatrices Sep_{𝔅,ρ}(X,Y) | $\operatorname{Sep}_{\mathfrak B,\mathfrak r}(X,Y)$ | cible_arbitree |  |
| I.L.COMPLEXITY | Complexité des histoires c:𝔅→R_+ | $c:\mathfrak B\to\mathbb R_+$ | conservee_arbitree |  |
| I.L.BUDGET_FILTRATION | Budgets stricts \mathfrak B^c_{<b} et indiscernabilité ≡_b | $\mathfrak B_{<b}^{c}$ ; $X\equiv_bY$ | conservee_arbitree |  |
| I.L.SEPARABILITY_TREE | Arbre (dendrogramme) de séparabilité | $dendrogramme$ | conservee_sans_arbitrage |  |
| I.L.SEPARABILITY_DEPTH | profondeur de séparabilité | $\ell_{c,\mathfrak B,\mathfrak r}(X,Y)=\inf\{c(\mathcal H):\mathcal H\in\operatorname{Sep}_{\mathfrak B,\mathfrak r}(X,Y)\}$ | cible_arbitree | `\IWSSepDepth` |
| I.L.SEPARABILITY_PSEUDOMETRIC | Pseudo-ultramétrique de séparabilité d_{c,𝔅,ρ} | $d_{c,\mathfrak B,\mathfrak r}(X,Y)=\exp[-\ell_{c,\mathfrak B,\mathfrak r}(X,Y)]$ | cible_arbitree | `\IWSSepDist` |
| I.C.SCALAR_DIAGONAL_REDUCTION | Réduction scalaire sur la diagonale interne (x, vitesse, composante de trace) | $h=(x,x), v=(y,y), \theta=(\theta_D,\theta_D) ; \dot{\theta_D}=\alpha\tanh x+gw-\beta\theta_D$ ; $h_B=(x,x), v_B=(v,v), \tau_B=(\theta,\theta), r=\sqrt2\|\theta\|$ ; $h=(x,x), v=(\dot x,\dot x), \tau=(\theta,\theta)$ | cible_arbitree | `\IWSDiag` |
| I.D.FORCED_EQUILIBRIUM | Équilibre forcé (x*,0,θ*) et quantités locales r*, Γ_*, s_*, c_*, κ_*, b_* | $(x^\ast,0,\theta^\ast), r^\ast=\sqrt2\theta^\ast$ ; $\Gamma_\ast, s_\ast, c_\ast, \kappa_\ast, b_\ast$ | conservee_sans_arbitrage |  |
| I.G.COMPOSITION_CONVENTION | Convention de composition chronologique Φ_{H_1·H_2}=Φ_{H_2}∘Φ_{H_1} | $\Phi_{\mathcal H_1\cdot\mathcal H_2}=\Phi_{\mathcal H_2}\circ\Phi_{\mathcal H_1}$ ; $\Phi_\varepsilon=\operatorname{Id}_{\mathfrak X}$ | conservee_sans_arbitrage |  |
| I.G.EXECUTION_CONCATENATION | Axiome de concaténation des exécutions (⌢) | $\operatorname{Exec}_{\mathcal H_1\cdot\mathcal H_2}(X)=\operatorname{Exec}_{\mathcal H_1}(X)\frown\operatorname{Exec}_{\mathcal H_2}(\Phi_{\mathcal H_1}(X))$ | conservee_sans_arbitrage |  |
| I.G.SUFFIX_TRANSPORT | Lecture ancrée sur le suffixe \mathcal R_X^{ρ,fin} et transport par préfixe | $\mathcal R^{\mathfrak r}_{\Phi_{\mathcal H_0}(X)}(\mathcal H)=\mathcal R_X^{\mathfrak r,\mathrm{fin}}(\mathcal H_0\cdot\mathcal H;\cdot)$ | cible_arbitree |  |
| I.G.RESOLUTION_REFINEMENT | Raffinement des résolutions ρ_1⪯ρ_2 (condition (O3)) | $\mathfrak r_1\preceq\mathfrak r_2$ ; $(\mathfrak B_1,\mathfrak r_1)\preceq(\mathfrak B_2,\mathfrak r_2) ; \pi_{21}$ | cible_arbitree |  |
| I.G.QUOTIENT_SYSTEM | Quotient d'observation, quotient de Nerode et système inverse des quotients | $quotient d'observation (budget fini)$ ; $quotient de Nerode (classe complète)$ ; $système inverse des quotients$ | conservee_arbitree |  |
| I.G.SUFFICIENT_SUMMARY | Résumé suffisant Z_{𝔅,ρ} à un niveau d'observation | $Z_{\mathfrak B,\mathfrak r}:\mathfrak X\to\mathcal Z$ ; $Z(X)=Z(Y)\Rightarrow X\sim_{\mathfrak B,\mathfrak r}Y$ | cible_arbitree |  |
| I.G.OBSERVATIONAL_RELATIVITY | Principe de relativité observationnelle | $relativité au couple (𝔅,ρ)$ | conservee_sans_arbitrage |  |
| I.II.HISTORY_RESPONSE_FUNCTION | Fonction de réponse d'une histoire \mathcal R_{\mathcal H}(u) (passage vers le tome III) | $\mathcal R_{\mathcal H}(\mathfrak u)=(T^\ast_{\mathcal H}(\mathfrak u),g_{\mathrm{app},\mathcal H}(\mathfrak u),\mathcal A_{\infty,\mathcal H}(\mathfrak u))$ | cible_arbitree |  |
| I.CORE.STATEMENT_TAXONOMY | Taxonomie des statuts d'énoncé | $[DEF], [CHOIX], [PROP], [PROP-COND], [PROP-NUM], [NUM], …$ | conservee_sans_arbitrage |  |
| I.CORE.ADMISSIBLE_INITIAL_CONDITION | Condition initiale admissible | $P_i(0)\in[0,\Theta]\ \forall i, A(0)\in\mathfrak G_N$ | cible_arbitree |  |
| I.CORE.STRUCTURAL_HISTORICITY | non-commutativité des Kairos | $\mathcal K_i(\mathcal K_j(x))\neq\mathcal K_j(\mathcal K_i(x))$ | conservee_arbitree |  |
| I.II.INTERACTION_OUTCOMES | Inertie, résistance et appropriation (trois réponses à une influence) | $inertie, résistance, appropriation$ | conservee_sans_arbitrage |  |
| I.II.INTERFACE_AXIOMS | Axiomes minimaux de l'interface [CHOIX] | $projection de l'état$ ; $co-modification de l'interface$ ; $intégration conditionnelle$ ; $l'influence agit par la trace$ | conservee_sans_arbitrage |  |
| I.II.STATE_PROJECTION | Projection de l'état de la source π(h_A)=σ(h_A), σ=tanh | $\pi(h_A)=\sigma(h_A), \sigma=\tanh$ | conservee_sans_arbitrage |  |
| I.II.INTERACTION_TRANSFORMATIONS | Appropriation, amorçage, mémoire spécifique ; écriture événementielle ; inhibition directionnelle | $\mathcal A_0\to\mathcal A_1$ ; $T_2^\ast\neq T_1^\ast$ ; $T^\ast(\varphi)$ ; $écriture événementielle$ ; $inhibition directionnelle$ | conservee_sans_arbitrage |  |
| I.G.CLOSURE_LEVELS | Niveaux de fermeture des classes : minimale, préfixe-fermée, stable par continuation | $classe minimale$ ; $classe préfixe-fermée$ ; $classe stable par continuation$ | conservee_sans_arbitrage |  |
| I.G.OBSERVATION_CONDITIONS | Conditions de cohérence (O1), (O2), (O2′), (O3) des lectures | $(O1), (O2), (O2'), (O3)$ | conservee_arbitree |  |
| I.G.COMPLEXITY_BUDGETS | Graduations et budgets d'histoires : \|\mathcal H\|_ep, durées, dose, complexité vectorielle \mathbf c, budgets \mathfrak B_{\mathbf b}, \mathfrak B_b^c | $\|\mathcal H\|_{\mathrm{ep}}, \|\mathcal H\|_{\mathrm{dur}}, \|\mathcal H\|_{\mathrm{tot}}$ ; $\mathbf c(\mathcal H)=(n_{\mathrm{ep}},T_{\mathrm{actif}},T_{\mathrm{total}},Q)$ ; $\mathfrak B_{\mathbf b}$ ; $\mathfrak B_b^c=\{c(\mathcal H)\le b\}$ | conservee_sans_arbitrage |  |

## Objets — Volume II

| Identifiant | Désignation | Notations canoniques | Statut | Macros |
|---|---|---|---|---|
| II.HYB.BASE_SYSTEM | Système hybride de base | $S=(\X,C,F,D,K;\Exec)$ | conservee_sans_arbitrage |  |
| II.HYB.STATE_SPACE | Ensemble des états complets | $\X (macro → \mathcal X)$ | conservee_arbitree |  |
| II.HYB.FLOW_SET | Ensemble de flot | $C$ ; $C_S, C_T$ | conservee_arbitree |  |
| II.HYB.FLOW_GENERATOR | Générateur continu | $F$ | conservee_sans_arbitrage |  |
| II.HYB.JUMP_SET | Ensemble de saut | $D$ | conservee_arbitree |  |
| II.HYB.JUMP_OPERATOR | Opérateur de saut (élémentaire, granularité G0) | $K$ | conservee_arbitree |  |
| II.HYB.CASCADE_MAP | Application de cascade (saut agrégé à granularité G1) | $K^*$ | conservee_arbitree |  |
| II.HYB.EXEC_SEMANTICS | Sémantique d'exécution | $\Exec (macro → \operatorname{Exec})$ | conservee_sans_arbitrage |  |
| II.HYB.EXECUTION | Exécution hybride issue de x sous l'histoire H | $\gamma_{x,\mathcal H}$ ; $\gamma$ | conservee_arbitree |  |
| II.HYB.WELL_POSEDNESS | Socle de bonne position H1–H4 | $H1--H4$ | conservee_arbitree |  |
| II.HYB.ADMISSIBILITY_INVARIANCE | Invariance d'admissibilité | $(propriété encadrée)$ | conservee_sans_arbitrage |  |
| II.HYB.AMBIENT_CLASS | classe ambiante | $\Hyb (macro → \mathfrak H)$ | conservee_arbitree |  |
| II.MOR.AMBIENT_CATEGORY | catégorie ambiante à granularité G | $\Hyb_G, \Hyb_{G_0}, \Hyb_{G_1}, \Hyb_G^{\mathrm{obs}}$ | conservee_arbitree |  |
| II.HIST.MONOID | Monoïde des histoires (épisodes) | $(\M,\cdot,\varepsilon)$ ; $\M_S, \M_T$ | conservee_arbitree |  |
| II.HIST.ADMISSIBLE_FAMILY | Famille des histoires admissibles depuis chaque état | $(\Madm_x)_{x\in C}, \Madm_x$ | conservee_sans_arbitrage |  |
| II.HIST.ADMISSIBLE_UNION | Union des histoires admissibles quelque part | $\Madm$ | conservee_sans_arbitrage |  |
| II.HIST.END_STATE | État terminal d'une histoire exécutée | $\End(x,\mathcal H)$ | conservee_arbitree |  |
| II.HIST.CONTINUATIONS | Continuations admissibles après un préfixe | $\mathcal H_0^{-1}\Madm_{x_0}$ ; $\mathcal H_k^{-1}\mathcal B_{x_0}$ | conservee_sans_arbitrage |  |
| II.HIST.PREFIX_STATE_COMPATIBILITY | Compatibilité préfixe–état | $\mathcal H_0^{-1}\Madm_{x_0}=\Madm_{\End(x_0,\mathcal H_0)}$ | conservee_sans_arbitrage |  |
| II.PRES.PRESENTATION | Présentation IWS candidate | $\mathbf S=(S,\rho_X,(\Madm_x)_{x\in C})$ | conservee_arbitree |  |
| II.PRES.READOUT | Lecture séparée (lecture complète de l'état) | $\rho_X=(\pi_s,\rho_{\mathrm{int}})$ ; $\rho_{X,S}, \rho_{X,T}$ | conservee_arbitree |  |
| II.PRES.STRUCT_READOUT | Lecture structurelle | $\pi_s$ | conservee_sans_arbitrage |  |
| II.PRES.INTERNAL_READOUT | Lecture non structurelle (interne) | $\rho_{\mathrm{int}}$ | conservee_arbitree |  |
| II.PRES.STRUCT_VALUES | Espace des valeurs structurelles | $\Sstruct (macro → \mathcal S)$ | conservee_arbitree |  |
| II.PRES.INTERNAL_OBS_SPACE | Espace des lectures internes | $Y_{\mathrm{int}}$ | conservee_sans_arbitrage |  |
| II.PRES.OBS_SPACE | Espace des lectures (codomaine observable) | $Y=\Sstruct\times Y_{\mathrm{int}}$ | conservee_sans_arbitrage |  |
| II.PRES.STRUCT_PROJECTION | Projection structurelle dans l'espace des lectures | $r_s=\operatorname{pr}_1$ ; $r_{s,S}, r_{s,T}$ | conservee_sans_arbitrage |  |
| II.EXP.REGIME | Régime expérimental : états initiaux et classe d'histoires | $(I,\mathcal B), I\subseteq C, \mathcal B\subseteq\M$ | conservee_arbitree |  |
| II.PRES.ADMISSIBLE_PAIRS | Domaine des paires admissibles | $\mathcal E_I^{\mathrm{adm}}$ | conservee_arbitree |  |
| II.PRES.ORGANISATION_FIBRE | Fibre d'organisation | $X_s=\pi_s^{-1}(s)$ ; $X_A, X_{A'}$ | conservee_arbitree |  |
| II.PRES.OPACITY_FIBRE_READOUT | fibre d'opacité complète | $\rho_X^{-1}(s,y_{\mathrm{int}})$ | conservee_arbitree |  |
| II.OPAC.OPACITY_FIBRE | fibre d'opacité admissible au flot | $\mathcal O_y$ | conservee_arbitree |  |
| II.HIST.EFFECTIVE_HISTORICITY | Historicité effective générale | $H_{\rho,I,\mathcal B}$ ; $H_\rho^{\max}$ | conservee_arbitree |  |
| II.HIST.CHRONOLOGICAL_HISTORICITY | Historicité structurelle chronologique | $H_t^s$ | conservee_arbitree |  |
| II.HIST.STRUCTURAL_WORD | Mot structurel d'une exécution | $\Word_s(\gamma)=\operatorname{red}(\pi_s\circ\gamma)$ ; $\mathbf w, w$ | conservee_sans_arbitrage |  |
| II.HIST.PREFIX_ORDER | Ordre préfixe et incomparabilité des mots | $\preceq_{\mathrm{pref}}, \perp$ | conservee_sans_arbitrage |  |
| II.HIST.ORDINAL_HISTORICITY | Historicité structurelle ordinale | $H_\rho^{s,\mathrm{ord}}, H_\rho^{s,\mathrm{ord},\max}, H^{s,\mathrm{ord}}$ | conservee_arbitree |  |
| II.EFF.INTERNAL_RESPONSE | Application partielle de réponse interne | $R_x^{\rho_{\mathrm{int}}}$ | conservee_arbitree |  |
| II.EFF.MAX_REPERTOIRE | Répertoire comportemental maximal d'une structure | $\Rep^{\max}(s)$ ; $\Rep_{I,\mathcal B}(s)$ | conservee_sans_arbitrage |  |
| II.CLASS.IWS_CANDIDATE | Classe IWS — candidat courant (C0, C1, C23^pot, C4) | $\IWS (macro → \mathfrak{IWS})$ ; $C0, C1, C23^{\mathrm{pot}}, C4$ | conservee_arbitree |  |
| II.CLASS.C23_ACT | Renforcement actualisé de C23 | $C23^{\mathrm{act}}$ | conservee_sans_arbitrage |  |
| II.TAX.MECHANISM_WITNESSES | Témoins mécanistiques I1_ρ et I2 (F, D, K^*) | $I1_\rho^F, I1_\rho^D, I1_\rho^{K^*}, I2^F, I2^D, I2^{K^*}$ ; $\mathcal L_F$ | conservee_arbitree |  |
| II.GRAN.G1 | Granularités G0 et G1 ; trajectoire G1, temps événementiels, bords de cascade | $G_0, G_1$ ; $\bar\gamma, \mathcal T_{\mathrm{ev}}(\gamma), \gamma^-(t), \gamma^+(t)$ | conservee_arbitree |  |
| II.MOR.DYNAMIC_MORPHISM | Morphisme dynamique, flèches observationnelles et structurelles | $(f,\eta):S\to T$ ; $\psi_X, \psi_X=\psi_s\times\psi_{\mathrm{int}}$ | conservee_arbitree |  |
| II.DEPTH.DEPTH_RANK | profondeur événementielle (comptée en nombre de Kairos) | $k$ ; $r, 1\le r\le k$ | conservee_arbitree |  |
| II.OPAC.SECTION_PARAM | Coupe d'une fibre d'opacité et sa paramétrisation (Σ, Ω, Φ, ϑ) | $\Sigma\subset\mathcal O_y$ ; $\Omega$ ; $\Phi:\Omega\to\Sigma$ ; $\vartheta\in\Omega$ | conservee_sans_arbitrage |  |
| II.OPAC.WORD_PARTITION | Partition expérimentale à profondeur k ; classes de mot ; chambres | $\mathcal P_k(\Sigma), \mathcal P_k$ ; $\Xi$ ; $\pi_0(\mathcal P_{k-1}), \mathcal P_k^{\mathrm{conn}}$ ; $\Omega_w$ | conservee_arbitree (notation provisoire) |  |
| II.OPAC.DEPTH_EQUIVALENCE | Équivalence à profondeur k sous une histoire commune | $x\equiv_k^{\mathcal H}x'$ | conservee_arbitree |  |
| II.OPAC.NERODE_EQUIVALENCE | Équivalence comportementale de Nerode dans une fibre d'opacité | $x\sim_N x'$ | conservee_arbitree |  |
| II.OPAC.SEPARATING_FAMILY | Famille séparante ; familles emboîtées de protocoles du noyau | $\mathcal U$ ; $\mathcal U_5\subset\mathcal U_4\subset\mathcal U_3$ | conservee_sans_arbitrage |  |
| II.WALLS.SCORES_WALLS | Scores cosinus, candidats, murs actifs et lieux dégénérés au k-ième Kairos | $c_j^{(k)}(x)$ ; $J_k^-, J_k^+ (puis J_r^\pm)$ ; $W_{ij}^{(k)}(\Xi)$ ; $\mathcal D_k$ ; $g_{ij}^{(r)}$ | conservee_arbitree |  |
| II.SA.DEPENDENCE_SUPPORT | Support nodal de dépendance d'une coupe et comptages associés | $\operatorname{Dep}(\Sigma)$ ; $n_r^\varepsilon, \nu_r^\varepsilon$ | conservee_sans_arbitrage |  |
| II.SA.SEMIALGEBRAIC_BLOCK | Bloc semi-algébrique : trace du déclencheur, coefficients, normes, polynômes de signe | $\tau_\star:=\tau_{i_r^*}^{(r)}(z)$ ; $a_i, s_i, \chi_{ij}$ ; $\mathscr F_w$ ; $b_{i,w}, \lambda_{r,w}$ | conservee_arbitree |  |
| II.KERNEL.DECOUPLED_READOUT | Lecture du noyau dans le régime découplé | $\rho_X=(A,H,V,P), \gamma_1=\lambda=0$ ; $y=(A,H,V,P)$ | conservee_sans_arbitrage |  |
| II.KERNEL.EXTERNAL_VARIABLES | Variables et paramètres du noyau employés par le volume II sans redéfinition | $A, H, V, P, \tau, \tau_i, N, d, \Theta, \gamma_1, \lambda, \zeta$ | conservee_sans_arbitrage |  |
| II.CONIC.BLOCK | Bloc de bifurcation conique : paramètre visible, translation, rayon, discriminant | $\mu, \mu_*$ ; $b_{j,w}^{(r)}(\mu), R_j(\mu)=\lambda_{r,w}(\mu)\rho_j$ ; $\rho_j>0$ ; $\Delta_{j,w}^{(r)}(\mu), \varphi, \varphi_*, e(\varphi), \mathcal V_{w^-}$ | conservee_arbitree |  |
| II.KERNEL.ADJACENCY | Matrice d'adjacence A du noyau (usage) | $A$ | conservee_arbitree |  |
| II.KERNEL.FAST_STATE | État rapide H du noyau (usage) | $H$ | conservee_sans_arbitrage |  |
| II.KERNEL.VELOCITY | Vitesse V du noyau (usage) | $V$ | conservee_sans_arbitrage |  |
| II.KERNEL.PRESSURE | Pression P du noyau (usage) | $P$ | conservee_sans_arbitrage |  |
| II.KERNEL.NODE_COUNT | Nombre de nœuds N (témoins N=6, N=9) | $N$ | conservee_sans_arbitrage |  |
| II.KERNEL.THRESHOLD | Seuil Θ du noyau (usage) | $\Theta$ | conservee_sans_arbitrage |  |
| II.KERNEL.COUPLING_GAIN | Gain de couplage ζ du noyau (usage) | $\zeta$ | conservee_sans_arbitrage |  |
| II.KERNEL.TRACE | Trace τ, τ_i du noyau (usage) | $\tau, \tau_i$ | conservee_sans_arbitrage |  |
| II.KERNEL.FRICTION_COEFFS | Coefficients de friction γ_0, γ_1 du noyau (usage) | $\gamma_0, \gamma_1$ | conservee_sans_arbitrage |  |
| II.KERNEL.ANISOTROPY | Anisotropie λ du noyau (usage) | $\lambda$ | conservee_sans_arbitrage |  |
| II.OPAC.SECTION | Coupe Σ⊂\mathcal O_y d'une fibre d'opacité | $\Sigma\subset\mathcal O_y$ | conservee_arbitree |  |
| II.OPAC.PARAM_DOMAIN | Domaine paramétrique Ω | $\Omega$ | conservee_arbitree |  |
| II.OPAC.PARAMETRIZATION | Homéomorphisme de paramétrisation Φ:Ω→Σ | $\Phi:\Omega\to\Sigma$ | conservee_arbitree |  |
| II.OPAC.HIDDEN_PARAMETER | Paramètre caché ϑ∈Ω | $\vartheta\in\Omega$ | conservee_arbitree |  |
| II.OPAC.CHAMBER | Chambre Ξ : composante connexe d'une classe de mot | $\Xi$ | conservee_sans_arbitrage |  |
| II.KERNEL.ANTISYMMETRIC_TRACE_INCREMENT | Incrément antisymétrique de trace Δτ_h écrit par une boucle h | $\Delta\tau_h:=\alpha\int_0^Te^{-\beta(T-s)}\tanh(\widetilde Ah(s))ds$ | conservee_arbitree |  |
| II.KERNEL.HIDDEN_TRACE_DIFFERENCE | Écart de trace Δτ_j(t) entre deux exécutions de même chemin structurel | $\Delta\tau_j(t)=e^{-\beta(t-t_0)}\Delta\tau_j(t_0)$ | conservee_arbitree |  |
| II.SYM.GRAPH_AUTOMORPHISMS | Groupe d'automorphismes du graphe Aut(A), Aut_k, permutation σ et action Π_σ | $\operatorname{Aut}(A), \operatorname{Aut}_k:=\operatorname{Aut}(A_k)$ ; $\sigma\in\operatorname{Aut}(A)$ ; $\Pi_\sigma$ | conservee_sans_arbitrage |  |
| II.SYM.TRACE_STABILISER | Stabilisateur de la trace Aut_k^τ | $\operatorname{Aut}_k^\tau:=\operatorname{Stab}_{\operatorname{Aut}(A_k)}(\tau_k)$ | conservee_sans_arbitrage |  |
| II.OPAC.SELECTION_MARGIN | Marge signée de sélection mar_q^{(r)}, déclencheur i_r^*, nombre d'arêtes échangées m_r, rang k_min | $\operatorname{mar}_q^{(r)}$ ; $i_r^\ast (noté i_r dans la certification)$ ; $m_r=\min(2,d_r,N-1-d_r)$ ; $k_{\min}$ ; $j_0$ | cible_arbitree |  |
| II.OPAC.JOINT_REACHABLE_SET | Angles θ_r(u) de τ_0 et ensemble conjoint atteignable \mathcal R_0^{(1,2)}(\mathcal U_4) | $\theta_r(u)$ ; $\mathcal R_0^{(1,2)}(\mathcal U_4):=\{(\theta_1(u),\theta_2(u)):u\in\mathcal U_4\}\subset S^1\times S^1$ | conservee_arbitree |  |
| II.TRANS.PROTOCOL_PARAMETER | Paramètre de protocole q, point de base q_0=(ϑ,ε)=(0,0), déformation γ_1=εγ̄, λ=ελ̄ | $q_0=(\vartheta,\varepsilon)=(0,0)$ ; $\gamma_1=\varepsilon\bar\gamma, \lambda=\varepsilon\bar\lambda$ | conservee_arbitree |  |
| II.TRANS.EIGHT_KAIROS_NEIGHBOURHOOD | Voisinage de transmission à huit impacts (énoncé conditionnel) | $voisinage ouvert de q_0$ | conservee_sans_arbitrage |  |
| II.QUEST.C5 | Condition C5 — fermeture de la boucle historique (question ouverte) | $C5$ | conservee_sans_arbitrage |  |
| II.GRAN.G2 | Granularité G_2 — temps intrinsèque (question ouverte) | $G_2$ | conservee_arbitree |  |
| II.EFF.SUPPORT | Support d'un régime \Supp, \Supp^{G_1}_{\mathcal B}(I) | $\Supp, \Supp^{G_1}_{\mathcal B}(I)=I\cup\Reach^{G_1}_{\mathcal B}(I)$ | conservee_arbitree |  |
| II.EFF.REACH | Ensembles atteints \Reach^{G_1}_{\mathcal B}(I) et \Reach^{\mathrm{flow}}_{\mathcal B}(I) | $\Reach^{G_1}_{\mathcal B}(I)=\Reach^{\mathrm{flow}}_{\mathcal B}(I)\cup\{\gamma^\pm(t)\}$ | conservee_arbitree |  |
| II.PRES.FIBRE_CONVENTION | Convention : fibre = préimage d'un point, sans structure de fibré | $f^{-1}(b), f:E\to B$ | conservee_sans_arbitrage |  |
| II.KERNEL.INPUT_BOUND | Borne essentielle d'une entrée u_max | $u_{\max}:=\operatorname*{ess\,sup}_t\max_i\\|u_i(t)\\|$ | conservee_arbitree |  |
| II.OPAC.REALIZABLE_WORDS | Mots réalisables de profondeur k \mathcal W_k | $\mathcal W_k$ ; $\Omega=\bigsqcup_{w\in\mathcal W_k}\Omega_w$ | conservee_sans_arbitrage |  |
| II.KERNEL.ADMISSIBLE_READINGS | Lectures admissibles du noyau Y_adm:=ρ_X(C), espace des traces T et famille y↦\mathcal P_k(T;y) | $Y_{\mathrm{adm}}:=\rho_X(C)$ ; $C\simeq Y_{\mathrm{adm}}\times T, T=(\mathbb R^d)^N$ ; $y\mapsto\mathcal P_k(T;y)$ | conservee_arbitree |  |
| II.KERNEL.TRACE_METRIC | Matrice Q(τ) du noyau (reprise par renvoi) | $Q(\tau)=I_d+\frac{\lambda}{1+\\|\tau\\|^2}\tau\tau^\top$ | conservee_sans_arbitrage |  |
| II.KERNEL.PRECONDITIONER | Préconditionneur M(τ)=Q(τ)^{-1} du noyau (reprise par renvoi) | $M(\tau)=Q(\tau)^{-1}$ | conservee_sans_arbitrage |  |
| II.KERNEL.FRICTION | Friction Γ(τ) du noyau (reprise par renvoi) | $\Gamma(\tau)=\gamma_0+\gamma_1\\|\tau\\|$ | conservee_sans_arbitrage |  |
| II.KERNEL.JUMP_SET | Ensemble de saut du noyau D={x:∃i,P_i≥Θ} (reprise par renvoi) | $D=\{x:\exists i,\ P_i\geq\Theta\}$ | conservee_arbitree |  |

## Objets — Preuves compagnons

| Identifiant | Désignation | Notations canoniques | Statut | Macros |
|---|---|---|---|---|
| C.CERT.KERNEL_STATE_PARAMS | État, paramètre caché et données du protocole kept1 (compagnons) | $x'=(H,V,\tau)\in\R^{36}, P\in\R^6$ ; $q=(\vth,\varepsilon)\in\R^{12}\times\R$ ; $\zeta, \alpha, \beta, \gamma_0, \kappa_{1,2,3}, \Theta, r_P, r_V, u_0$ | conservee_sans_arbitrage |  |
| C.CERT.IMPACT_SEQUENCE | Temps d'impact, nœud déclencheur, état post-saut et recâblage par rang (compagnons) | $T_r(q)=\inf\{t>0:\max_jP_j(t)=\Theta\}$ ; $i_r$ ; $y_r^+(q)\in\R^{42}$ ; $A_{r+1}=\mathrm{Rew}(A_r,\tau(T_r))$ | conservee_arbitree |  |
| C.CERT.SECTION_PARAMETER | Paramètre de coupe q=(ϑ,ε) du certificat | $q=(\vth,\varepsilon)\in\R^{12}\times\R$ | conservee_arbitree |  |
| C.CERT.KERNEL_PARAMS | Jeu de paramètres du noyau déclaré par le certificat | $\zeta, \alpha, \beta, \gamma_0, \kappa_{1,2,3}, \Theta, r_P, r_V, u_0$ | conservee_sans_arbitrage |  |
| C.TRANS.HYPOTHESES | Hypothèses (H1)–(H5) au point de base q_0 de la transmission C² | $(H1)–(H5)$ | conservee_arbitree |  |
| C.TRANS.EPISODE_DYNAMICS | Dynamique d'épisode (1)–(2), préconditionneur M_λ et normalisation \tilde A_r=D_r^{-1}(A_r+I) | $(1), (2)$ ; $M_\lambda(\tau)H=H-c(\tau\cdot H)\tau, c=\lambda/(1+(1+\lambda)\\|\tau\\|^2)$ ; $\tilde A_r=D_r^{-1}(A_r+I)$ | conservee_arbitree |  |
| C.TRANS.REGULARITY_NEIGHBOURHOOD | Voisinage de régularité \mathcal N de q_0 | $\mathcal N\ni q_0$ | conservee_sans_arbitrage |  |
| C.TRANS.STATE | État x'=(H,V,τ)∈R^36 et pression P∈R^6 (note de transmission) | $x'=(H,V,\tau)\in\R^{36}, P\in\R^6$ | conservee_sans_arbitrage |  |

