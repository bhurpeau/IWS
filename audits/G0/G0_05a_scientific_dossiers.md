# G0.5a — Dossiers d'arbitrage scientifique (S1–S7)

**Date :** 28 novembre 2026
**Branche :** `harmonisation/g0` ; base : `2703b44` (clôture de G0.4, catalogue figé `G0_04_collisions/reference_F/`)
**Décisions d'ouverture :** F3 (organisation de G0.5), F4 (ouverture ; validation humaine de chaque arbitrage)
**Statut :** **G0.5a clôturée le 28/11/2026** : S1 à S7 arbitrées et définitivement validées (addenda §§ 12–18, clôture § 19). Les §§ 0–11 conservent les dossiers tels que remis, avant décision. Aucune notation n'est retenue, aucune démonstration nouvelle n'est engagée ; aucun manuscrit, figure ni dépôt connexe n'est modifié.

*Statut à la remise (historique) : dossiers préparés pour décision de l'auteur ; aucune décision prise.*

Conventions : **[CTRL]** contrôle réalisé et reproductible ; **[CONSTAT]** fait relevé dans les sources ; **[HYP]** hypothèse ou lecture proposée, non vérifiée ; **[IMPOSSIBLE]** non réalisable dans le cadre de G0. Les références de lignes portent sur les sources gelées (`c74fa04`, inchangées à `2703b44`).

Types de décision : **SCI** scientifique (énoncé, définition, domaine de validité) ; **SEM** sémantique (identité ou distinction d'objets, sens d'un terme) ; **NOT** notationnelle ; **EDI** éditoriale (formulation, avertissement, renvoi). Dans chaque dossier, la décision attendue est d'abord SCI ou SEM ; les conséquences NOT et EDI sont indiquées pour G0.5b–d, sans choix.

---

## 0. Vue d'ensemble et ordre de traitement

| Ordre | Dossier | Question | Collisions | N4 couvert | Type principal | Dépend de |
|---|---|---|---|---|---|---|
| 1 | **S1** | Niveau d'abstraction de 𝔛 ; conséquences pour X010, X011, X026 | COL-X-01, COL-SYN-06, COL-RESP-01, COL-PRES-01 (terme) | COL-X-01 | SEM, puis SCI | — |
| 2 | **S4** | Lecture de \mathcal R^{𝔅,ρ} dans (P5) et D-08 | COL-RHO-08 | COL-RHO-08 | SCI, EDI | S1 (domaine des réponses) |
| 3 | **S3** | d_ρ (annexe I) | COL-RHO-07 | COL-RHO-07 | SCI, EDI | S4 (lecture des réponses), indépendant de S1 |
| 4 | **S6** | Profondeur de séparabilité ℓ et profondeur de Kairos k | COL-DEPTH-01, COL-EQ-02 | — | SEM | S1 (𝔛 dans l'annexe L) |
| 5 | **S2** | χ, mémoires s et θ entre R2 (livre II, annexes E–F) et les annexes H–K | COL-CHI-01, COL-S-01, COL-S-02, COL-THETA-01 | — | SEM | — |
| 6 | **S7** | Portée R2 du reset de pression | COL-SYN-08 | — | SCI (portée) | — |
| 7 | **S5** | \Reach^{flow} et \Supp (volume II) | COL-SUPP-01 | COL-SUPP-01 | SCI, interne au volume II | — ; préalable à G0.5b |

Motifs de l'ordre :

- S1 conditionne les objets de réponse et de séparabilité du volume I (S4, S6) et trois correspondances candidates (X010, X011, X026). S4 et S3 portent sur des réponses et des observations construites sur 𝔛.
- S2 et S7 relèvent du noyau et de R2 et sont indépendants de S1.
- S5 est interne au volume II. Il est placé en dernier parce qu'il est le préalable direct de G0.5b.

S2, S5 et S7 peuvent être arbitrés en parallèle de S1.

Les quatre N4 du catalogue sont couverts : COL-X-01 (S1), COL-RHO-08 (S4), COL-RHO-07 (S3), COL-SUPP-01 (S5). Le § 8 recense les questions de portée connexes. Le § 9 traite les corrections scientifiques, qui suivent un circuit distinct, ainsi que le constat Lean sur ζ_min.

---

## S1 — Niveau d'abstraction de 𝔛 (états, réalisations, présentations)

**Identifiants.**
- Collisions : COL-X-01 (N4), COL-SYN-06 (N2), COL-RESP-01 (N2), COL-PRES-01 (N3, pour le terme « présentation »).
- Objets : `I.G.REALIZATION_SPACE`, `I.III.REALIZATION_SPACE`, `I.III.TRANSITIONS`, `I.III.EXECUTION`, `I.III.RESPONSE`, `II.HYB.STATE_SPACE`, `II.HIST.END_STATE`, `II.HYB.EXECUTION`, `II.EFF.INTERNAL_RESPONSE`, `II.PRES.PRESENTATION`.
- Relations : X043, X044 (UNK) ; X010, X011 (ID candidates) ; X026 (SPEC candidate).

**Définitions et références.**

| Source | Texte |
|---|---|
| Livre III l. 128–132 | Φ_e : 𝔛 → 𝔛, « où 𝔛 désigne l'espace dans lequel est représentée la réalisation du système » |
| Annexe G l. 46–47 | « Soit 𝔛 l'ensemble des états complets ou, plus généralement, des présentations de systèmes admises dans le Tome III » |
| Annexe G l. 228–232 | lecture terminale τ_ρ : 𝔛 → \mathcal Y_ρ, \mathcal R_X^ρ(\mathcal H) = τ_ρ(Φ_{\mathcal H}(X)), qui « dépend seulement de l'état terminal » |
| Annexe G l. 240–247 | lecture de chemin ω_ρ : Exec → \mathcal Y_ρ, \mathcal R_X^ρ(\mathcal H) = ω_ρ(Exec_{\mathcal H}(X)) |
| Annexe G l. 128–130 | « chaque histoire de 𝔅 possède une exécution et une lecture bien définies » (depuis tout X comparé) |
| Annexe G l. 868 (table) | « Ensemble des états complets ou des présentations de systèmes » |
| Annexe H l. 46–48 | « On écrit l'état complet sous la forme X = (y, p, χ, θ, \mathbf s) » |
| Annexe L l. 22, 500 | « un ensemble de systèmes ou de conditions initiales 𝔛 » |
| Volume II l. 75 | S = (\X, C, F, D, K ; \Exec), \X ensemble des états complets (E3) |
| Volume II l. 135–145 | présentation \mathbf S = (S, ρ_X, (\Madm_x)_{x∈C}), lecture séparée ρ_X = (π_s, ρ_int) : \X → \Sstruct × Y_int |

**Diagnostic.**

[CONSTAT] Classement des 32 occurrences de 𝔛 (`G0_04_collisions/reference_F/mathfrak_X_occurrences.csv`), conservé séparément comme l'exige F4 :

| Catégorie | n | Localisation |
|---|---|---|
| Réalisations | 18 | livre III l. 130 (×2), 132, 150, 179, 353, 441, 849, 1382 ; annexe G l. 74 (×2), 86, 303, 354, 662 ; annexe L l. 39, 103, 242 |
| États d'un système fixé | 2 | annexe G l. 228 (τ_ρ) ; livre III l. 1001 (réalisations au repos du modèle canonique) |
| Indéterminé | 12 | annexe G l. 46 et 868 (déclaration double) ; quotients et projections (G l. 322, 500, 728, 730) ; résumé Z_{𝔅,ρ} (G l. 773) ; annexe L l. 22 et 500 (déclarations « systèmes ou conditions initiales »), l. 185, 193 (pseudo-ultramétrique, quotient), l. 387 (résumé z) |
| Présentations (usage explicite) | 0 | — |

[CONSTAT] Les « présentations » de l'annexe G l. 47 sont celles « admises dans le Tome III », c'est-à-dire au livre III du volume I (`main.tex` l. 216 : « Tome III — La question qui sépare »). Le terme renvoie donc à l'usage du volume I (annexe K : « deux présentations d'un même mécanisme », l. 23), **et non** à la présentation \mathbf S du volume II, que l'annexe G ne pouvait viser. Ce point alimente COL-PRES-01 sans le trancher.

[CONSTAT] Le volume I emploie 𝔛 dans trois rôles qui ne demandent pas le même type :

- domaine de transitions Φ_e et d'exécutions : il faut des objets sur lesquels une histoire peut être exécutée ;
- domaine d'une lecture terminale : il faut des objets qui ont un « état terminal » ;
- support d'un quotient et d'une pseudo-ultramétrique : il suffit d'objets comparés par leurs réponses.

[HYP] L'absence d'occurrence explicite pour les présentations ne permet pas de conclure qu'elles sont exclues du domaine initial (F4). La déclaration de l'annexe G les inclut expressément « plus généralement ».

**Décisions antérieures applicables.**
- E3 : \mathcal X réservé aux états complets ; pas d'identification globale de 𝔛 à \mathcal X ; généralité de 𝔛 préservée ; aucun espace, projection, fibré ni identité postulés.
- E4 : X026 candidate, compatibilités (a)–(e).
- D4 : un blocage par homonymie rend la relation UNK.
- F4 : trois niveaux à distinguer (états complets d'un système fixé, réalisations du volume I, présentations du volume II).

**Conditions et contraintes mathématiques.**
- (C1) Une exécution Exec_{\mathcal H}(X) et une lecture terminale exigent que X détermine une évolution sous \mathcal H. Pour une présentation au sens du volume I (annexe K), cette exigence est satisfaite par construction, puisque deux présentations « engendrent les mêmes exécutions » (annexe K l. 19–20, (P4)).
- (C2) La lecture terminale τ_ρ suppose qu'un état terminal soit défini : c'est le seul usage qui impose localement un niveau « état ».
- (C3) Les quotients 𝔛/∼ et la pseudo-ultramétrique ne demandent que la donnée de réponses \mathcal R_X^ρ : leur domaine peut rester général.
- (C4) Identifier X à x ∈ C (X010, X011, X026 (a)) demande en outre que les histoires de 𝔅 soient admissibles depuis x. Le volume I suppose l'exécutabilité depuis tout X comparé (annexe G l. 128), le volume II la restreint à \Madm_x : c'est la compatibilité (b) de X026.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | **Domaine général déclaré.** 𝔛 reste un ensemble d'objets exécutables (états complets, réalisations ou présentations au sens du volume I), avec une précision textuelle, dans chaque énoncé, du niveau requis (par exemple « lorsque 𝔛 est l'ensemble des états d'un système fixé » pour τ_ρ) | préserve la généralité (E3) ; ne crée pas de structure ; s'adapte aux 12 occurrences indéterminées sans les forcer | X010, X011, X026 restent conditionnelles occurrence par occurrence ; demande une revue des 12 occurrences indéterminées |
| B | **Deux niveaux distingués.** Un objet pour les états d'un système fixé, un autre pour la famille des réalisations ou présentations ; les énoncés de lecture terminale portent sur le premier | lève l'ambiguïté de type ; rend X010, X011 établissables sur le premier niveau | introduit une distinction absente du texte ; risque de postuler implicitement une relation entre niveaux (projection, réalisation), ce qu'E3 interdit sans décision |
| C | **Restriction aux états.** 𝔛 est l'ensemble des états complets d'un système fixé | X043, X044 deviennent GEN (comme X003) ; X010, X011 ID | contredit la déclaration « plus généralement » de l'annexe G et l'usage de l'annexe L (« systèmes ») ; perte de généralité contraire à E3 |
| D | **Statu quo documenté.** Aucune modification du sens ; avertissement documentaire du niveau indéterminé | aucune intervention scientifique | N4 maintenu ; X010, X011, X026 bloquées ; COL-X-01 non résolue |

**Disponibilité des notations** (pour l'option B seulement, à titre d'information, sans sélection) : [CTRL] aucune occurrence, dans les trois corpus, de \mathfrak R, \mathfrak P, \mathfrak S, \mathfrak Y, \mathfrak Z, \mathscr X, \mathbb X. Seul 𝔛 est employé (32 occurrences, volume I).

**Exemple avant et après** (option A, formulation indicative) :
- avant (annexe G l. 228) : « Une lecture terminale dépend seulement de l'état terminal, par une application τ_ρ : 𝔛 → \mathcal Y_ρ » ;
- après : la même phrase précédée de la déclaration du niveau pour lequel elle est posée (par exemple : objets de 𝔛 munis d'un état terminal).

**Conséquences.**
- Volume I : livre III et annexes G, L ; 32 occurrences, dont 12 à revoir pour l'option A.
- Volume II : aucune (\mathcal X inchangé).
- Figures : aucune identifiée. [IMPOSSIBLE] Le contenu textuel des figures PDF n'a pas été inventorié.
- Lean : aucun objet formalisé (annexes G–L non formalisées).

**Dépendances.**
- En amont : aucune.
- En aval : X010, X011, X026 ; S4 (domaine de \mathcal R^{𝔅,ρ}) ; S6 (ℓ est défini sur 𝔛) ; COL-SYN-06, COL-RESP-01 en G0.5c–d ; COL-PRES-01 (le terme « présentation » au volume I).

**Estimation des occurrences.** 32 occurrences de 𝔛 ; sites des énoncés liés : Φ_{\mathcal H}, Exec_{\mathcal H}, \mathcal R_X^ρ (≈ 120 occurrences de \mathcal R au livre III et aux annexes G–L, COL-RESP-01).

**Proposition argumentée** (non décisionnelle). L'option A est la seule qui respecte simultanément E3 (généralité, aucune structure postulée) et F4 (trois niveaux distingués sans exclusion). Elle déplace la précision vers les énoncés qui en ont besoin, au premier rang la lecture terminale (C2) et les correspondances X010, X011, X026 (C4). L'option B est à envisager seulement si l'auteur souhaite rendre X010 et X011 établies ; elle demande alors une décision explicite sur le rapport entre niveaux.

**Décision attendue de l'auteur.**
- (SEM) Quel est le domaine visé par 𝔛 : général (A), deux niveaux (B), états seulement (C), ou indétermination maintenue (D) ?
- (SCI) Si A ou B : le niveau requis par la lecture terminale, et par les énoncés des annexes G et L qui en dépendent.
- (SEM) Les « présentations » de l'annexe G l. 47 sont-elles celles de l'annexe K ? Cette question est à confirmer pour COL-PRES-01.

---

## S4 — Lecture de \mathcal R^{𝔅,ρ} (annexe K, (P5) et D-08)

**Identifiants.**
- Collision : COL-RHO-08 (N4).
- Objets : `I.K.CLASS_RESPONSE`, `I.III.RESPONSE`.
- Anomalie : A-G02-05.

**Définitions et références.**
- Annexe K l. 100–102, (P5) : « La lecture ω_ρ et la réponse \mathcal R^{𝔅,ρ} dépendent de l'exécution produite, non de l'étiquette ``état'' ou ``loi'' attachée à ses coordonnées. »
- Annexe K l. 106 : « (P5) est l'axiome d'observation déjà utilisé dans les Appendices G et H ».
- Annexe K l. 348, D-08 : « Elle ne constitue pas un invariant de \mathcal R^{𝔅,ρ}. »
- Objets définis voisins : \mathcal R_X^ρ(\mathcal H) (annexe G l. 228–247) ; (O1)–(O4) (annexe G l. 266–290), dont (O1) : « Pour tout X et toute histoire admissible \mathcal H, l'exécution Exec_{\mathcal H}(X) et sa lecture \mathcal R_X^ρ(\mathcal H) sont déterminées » ; ∼_{𝔅,ρ} (annexe G l. 302–342).

**Diagnostic.** [CTRL] \mathcal R^{𝔅,ρ} apparaît exactement deux fois (annexe K l. 101, 348) et n'est défini nulle part dans les sources gelées. [CONSTAT] (P5) est dit identique à un axiome des annexes G et H, mais l'annexe G énonce (O1)–(O4) sur \mathcal R_X^ρ, sans indice 𝔅 ni symbole \mathcal R^{𝔅,ρ}. Lectures possibles :

- (L1) la famille des applications \mathcal H ↦ \mathcal R_X^ρ(\mathcal H) restreintes à 𝔅, indexée par X (la « carte de réponse » sur 𝔅) ;
- (L2) l'application qui associe à X sa classe dans le quotient 𝔛/∼_{𝔅,ρ}, c'est-à-dire ce que la réponse permet de distinguer ;
- (L3) la seule réponse \mathcal R_X^ρ, l'indice 𝔅 rappelant la classe d'histoires sur laquelle (P5) est exigée.

Dans (P5), L1 et L3 donnent le même contenu (l'invariance de la réponse par changement de présentation). Dans D-08, la phrase « n'est pas un invariant de » est naturelle sous L1 ou L2 (la frontière espèce/individu n'est pas lisible dans les réponses) ; elle est peu naturelle sous L3.

**Décisions antérieures applicables.** D-08 (manuscrit, frontière déclarative) ; S1 (domaine des X).

**Conditions et contraintes mathématiques.** Les lectures doivent être compatibles avec le théorème d'équivalence de présentation de l'annexe K, qui conclut à l'égalité des réponses des deux présentations sous (P1)–(P6). [HYP] Sous L1, (P5) devient une hypothèse sur la lecture ; sous L2, elle devient une conséquence de l'égalité des réponses. Une hypothèse ne doit pas se lire comme sa propre conclusion : l'auteur doit vérifier qu'aucune des lectures ne rend la preuve circulaire. Aucune vérification de la preuve n'est entreprise ici.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Lecture L1, déclarée par une définition ou un renvoi à l'annexe G | cohérente avec (P5) et D-08 ; aucun objet nouveau (famille de réponses existantes) | ajoute une définition à l'annexe K ou à l'annexe G |
| B | Lecture L3 : remplacer \mathcal R^{𝔅,ρ} par \mathcal R_X^ρ restreinte à 𝔅 dans (P5) ; reformuler D-08 | supprime l'objet non défini | D-08 perd sa portée (« invariant » de quoi ?) ; la reformulation de D-08 devient une décision éditoriale à part |
| C | Lecture L2 dans D-08, L1 ou L3 dans (P5), avec deux écritures distinctes | rend compte des deux usages | deux objets là où le texte n'en écrit qu'un ; risque de synonymie nouvelle |
| D | Statu quo, réserve documentée | aucune intervention | N4 maintenu sur une hypothèse d'un théorème |

**Disponibilité des notations.** [CTRL] La forme \mathcal R^{𝔅,ρ} n'a pas d'autre usage (2 occurrences). \mathcal R est très chargé au volume I (COL-RESP-01, -02, -03) : toute nouvelle forme est à examiner en G0.5d.

**Exemple avant et après** (option A, indicatif) : (P5) inchangé, précédé d'une définition de \mathcal R^{𝔅,ρ} comme la famille (\mathcal R_X^ρ|_{𝔅})_{X∈𝔛}.

**Conséquences.**
- Volume I : annexe K, 2 sites, et éventuellement annexe G pour la définition.
- Volume II : aucune.
- Figures : aucune.
- Lean : aucune.

**Dépendances.**
- En amont : S1 (domaine X ∈ 𝔛).
- En aval : COL-RESP-01 à 03 en G0.5d ; COL-PRES-01 (sens de « présentation » dans le théorème K).

**Estimation des occurrences.** 2.

**Proposition argumentée.** L'option A demande le moindre changement de sens : elle rend (P5) et D-08 lisibles l'un et l'autre avec un objet déjà construit. Le choix entre L1 et L2 dans D-08 reste toutefois une question d'intention de l'auteur.

**Décision attendue.**
- (SCI) Quelle lecture retient-on : L1, L2, L3 ou deux lectures (C) ?
- (SCI) La lecture retenue laisse-t-elle intacte la structure de la preuve du théorème K ? Vérification réservée à l'auteur.
- (EDI) Où placer la définition : annexe K ou annexe G ?

---

## S3 — d_ρ (annexe I l. 497)

**Identifiants.**
- Collision : COL-RHO-07 (N4).
- Objets : `I.I.OBSERVATION_DISTANCE`, voisin `I.L.SEPARABILITY_PSEUDOMETRIC`.
- Anomalie : A-G02-04.

**Définitions et références.**
- Annexe I l. 492–506, paragraphe « Extinction approchée » : « Pour une observable pré-binaire, une borne de la forme d_ρ(\widehat Ω(p,χ,θ,s), Ω(s)) ≤ L_p|p| + L_χ|χ| + L_θ|θ| exige une régularité locale qui n'est pas contenue dans la Proposition [I-état-lent-aligné]. Pour une lecture binaire munie de la distance discrète, une telle borne ne peut pas être uniforme au voisinage de Σ_{\mathcal P,ρ} ; il faut exclure une bande de frontière […] »
- Objet voisin défini : d_{c,𝔅,ρ}(X,Y), pseudo-ultramétrique sur les systèmes (annexe L, `I.L.SEPARABILITY_PSEUDOMETRIC`).

**Diagnostic.** [CTRL] d_ρ apparaît une seule fois, sans définition. [CONSTAT] Les arguments de d_ρ sont des valeurs de cartes de réponse, \widehat Ω(·) et Ω(s), c'est-à-dire des éléments de l'espace de lecture \mathcal Y_ρ. La distance visée est donc une distance sur \mathcal Y_ρ, et non la pseudo-ultramétrique d_{c,𝔅,ρ}, qui compare des systèmes. [CONSTAT] Le paragraphe ne formule pas un énoncé démontré : il décrit une borne qui « exige » une régularité non établie, puis signale le cas de la distance discrète. L'annexe I l. 497 ne mentionne cette distance discrète que pour la lecture binaire.

**Décisions antérieures applicables.** Aucune décision G0 propre. COL-RHO-01 en dépend pour l'indice ρ (G0.5c).

**Conditions et contraintes mathématiques.**
- Une distance sur \mathcal Y_ρ n'est pas fournie par le cadre de l'annexe G, où \mathcal Y_ρ est un ensemble muni seulement des projections π_{21} de (O3)–(O4).
- Pour une lecture binaire, la distance discrète est une distance admissible et la seule mentionnée.
- La borne étant hors énoncé démontré, aucun résultat ne dépend de la définition choisie [CONSTAT, sous réserve de confirmation par l'auteur].

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Déclarer d_ρ comme une distance quelconque sur \mathcal Y_ρ, fixée avec la résolution ρ (hypothèse locale du paragraphe) | minimal ; cohérent avec le caractère conditionnel de la borne | ajoute une donnée à la résolution, localement |
| B | Restreindre le paragraphe à la lecture binaire, avec la distance discrète | aucun objet nouveau | perd la formulation générale « observable pré-binaire » |
| C | Reformuler sans distance : par exemple, l'égalité des lectures hors d'une bande de frontière | évite toute métrique | change la nature de la remarque (quantitative vers qualitative) |
| D | Statu quo, réserve documentée | aucune intervention | N4 maintenu, sur une occurrence hors énoncé |

**Disponibilité des notations.** [CTRL] d porte au volume I les indices 0 (3), ρ (1), c,𝔅,ρ (4) et des variantes de l'annexe L. La forme d_ρ n'a pas d'autre usage. Le risque de confusion avec d_{c,𝔅,ρ} est réel (même lettre, même indice ρ).

**Exemple avant et après** (option A, indicatif) : « Si \mathcal Y_ρ est muni d'une distance d_ρ, une borne de la forme … exige … ».

**Conséquences.**
- Volume I : annexe I, une occurrence.
- Volume II : aucune.
- Figures : aucune.
- Lean : aucune.

**Dépendances.** S4 (statut des réponses Ω), de façon faible. COL-RHO-01 (indice ρ) en G0.5c.

**Estimation des occurrences.** 1.

**Proposition argumentée.** L'option A respecte le caractère conditionnel du paragraphe et ne demande aucune démonstration. L'option C est une alternative si l'auteur préfère ne pas introduire de métrique sur \mathcal Y_ρ.

**Décision attendue.** (SCI) Quelle est la nature de d_ρ (A, B, C, D) ? (EDI) Faut-il distinguer explicitement d_ρ de d_{c,𝔅,ρ} ?

---

## S6 — Profondeur de séparabilité et profondeur de Kairos

**Identifiants.**
- Collisions : COL-DEPTH-01 (N2 ; réexamen N3 conditionnel, F1), COL-EQ-02 (N2).
- Objets : `I.L.SEPARABILITY_DEPTH`, `I.L.COMPLEXITY`, `I.L.BUDGET_FILTRATION`, `II.DEPTH.DEPTH_RANK`, `II.OPAC.DEPTH_EQUIVALENCE`.
- Relations : X037 (UNK), X036 (ANA).

**Définitions et références.**

| Source | Texte |
|---|---|
| Annexe L l. 70–96 | ℓ_{c,𝔅,ρ}(X,Y) = inf{ c(\mathcal H) : \mathcal H ∈ Sep_{𝔅,ρ}(X,Y) }, avec inf ∅ = +∞ ; « La complexité ne définit pas l'équivalence : elle gradue seulement les histoires qui la rompent » |
| Annexe G l. 538–559 | complexité vectorielle \mathbf c(\mathcal H) = (n_ep, T_actif, T_total, Q) ; budgets 𝔅_{\mathbf b} |
| Annexe G l. 564–570 | fonction scalaire c : 𝔐 → R_+ pour ordonner les histoires séparatrices |
| Annexe L l. 235–273 | X ≡_b Y ; filtration décroissante (≡_b)_{b≥0} |
| Volume II l. 320 | « La profondeur k ∈ N compte le nombre de Kairos successifs pris en considération dans la comparaison comportementale », k égal au nombre de Kairos traversés |
| Volume II l. 873 | \mathcal P_k(Σ), partition par le chemin structurel jusqu'au k-ième Kairos |
| Volume II l. 1116–1120 | x ≡_k^{\mathcal H} x' : même chemin structurel pendant les k premiers Kairos à granularité G_1 |

**Diagnostic.** [CONSTAT] Les deux notions mesurent, chacune dans son volume, la « profondeur » à laquelle des histoires séparent deux objets :
- au volume I, ℓ est un infimum de complexités c, et c n'est pas fixé (la complexité vectorielle compte des épisodes, des durées et une intensité Q, pas des Kairos) ;
- au volume II, k compte des Kairos le long d'une exécution, et la comparaison se fait sous une histoire commune.

[CONSTAT] Aucun texte ne déclare que c compte les Kairos ; X037 est UNK pour ce motif. Les relations d'équivalence diffèrent aussi : ≡_b porte sur des classes d'histoires de complexité bornée et sur des réponses ; ≡_k^{\mathcal H} porte sur une histoire fixée et sur le chemin structurel.

**Décisions antérieures applicables.** F1 (réexamen N3 conditionnel de COL-DEPTH-01) ; D4 ; S1 (ℓ est défini sur 𝔛).

**Conditions et contraintes mathématiques.**
- Une relation entre ℓ et k n'est envisageable que si :
  - (i) c compte des Kairos, ou en est une fonction monotone ;
  - (ii) la réponse \mathcal R^ρ détermine le chemin structurel, ou en est déterminée ;
  - (iii) la quantification sur les histoires est comparable : infimum sur Sep_{𝔅,ρ} au volume I, histoire commune fixée au volume II.
- Aucune de ces conditions n'est posée dans les sources. Établir une telle relation serait une **nouvelle démonstration**, non autorisée (F3).

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | **Distinction déclarée.** Les deux profondeurs sont des objets distincts ; X037 passe de UNK à DIST | clarifie ; ouvre la distinction terminologique et notationnelle en G0.5c | COL-DEPTH-01 est alors à réexaminer en N3 (F1) |
| B | **Relation conditionnelle à instruire.** X037 reste UNK, et une question de recherche est ouverte (conditions (i)–(iii)) | n'exclut pas un lien | maintient l'ambiguïté du terme ; pas de démonstration en G0 |
| C | **Statu quo terminologique.** UNK, avec avertissement documentaire | aucune intervention | le même terme continue à désigner deux mesures |

**Disponibilité des notations.** Sans objet pour la décision SEM. Pour mémoire, ℓ est réservé au volume II à l'indice de coordonnées (V5.16) et y désigne ℓ_± dans le bloc conique. Ces deux points relèvent de G0.5c.

**Exemple.** « profondeur de séparabilité ℓ_{c,𝔅,ρ}(X,Y) » et « profondeur comportementale k ». Si l'option A est retenue, la qualification des deux termes devient une décision terminologique en G0.5c.

**Conséquences.**
- Volume I : annexes G, L et livre III l. 2384 (ℓ : 29 occurrences ; « profondeur » : 24 occurrences textuelles au volume I).
- Volume II : section 13.
- Figures : aucune identifiée.
- Lean : aucune.

**Dépendances.** S1 (domaine 𝔛) ; COL-EQ-02.

**Estimation des occurrences.** ℓ 29 ; ≡_b environ 10.

**Proposition argumentée.** Les sources n'offrent aucun appui pour une relation. L'option A décrit fidèlement l'état du texte, à moins que l'auteur ne souhaite ouvrir une question de recherche (option B).

**Décision attendue.** (SEM) Les deux profondeurs sont-elles distinctes (A), ou faut-il ouvrir une question de recherche (B) ? (SEM) Si A est retenue, X037 passe-t-il en DIST ?

---

## S2 — Interface χ, mémoires lentes s et composante θ entre R2 et les annexes H–K

**Identifiants.**
- Collisions : COL-CHI-01 (N2), COL-S-01 (N2), COL-S-02 (N2), COL-THETA-01 (N2).
- Objets : `I.R2.INTERFACE_VARIABLE`, `I.H.FAST_INTERFACE`, `I.F.INTERFACE_MEMORY`, `I.III.SLOW_MEMORY`, `I.H.MEMORY_CONTENT`, `I.H.SLOW_CLOCK`, `I.C.SCALAR_DIAGONAL_REDUCTION`, `I.I.ALIGNED_SLOW_STATE`.
- Relations intra au registre : `homonyme_a_instruire` (χ R2 ↔ χ H ; \vec s III ↔ s F ; s F ↔ \mathbf s H).
- Anomalies : A-G02-10, A-G02-13.

**Définitions et références.**

| Objet | Source | Texte |
|---|---|---|
| χ de R2 | annexe E l. 506–530 ; livre II l. 1019–1056 | χ̇ = gw − λ_χ χ (sur la diagonale positive), \boldsymbol χ = (χ,χ) ; au Kairos, τ⁺ = τ⁻ + κ_Q χ⁻ et χ⁺ = (1 − r_χ) χ⁻ ; ṗ = κ_χ √2 χ − κ_3 p au repos |
| χ des annexes H–K | annexe H l. 46–60 | état complet X = (y, p, χ, θ, \mathbf s) ; « χ désigne la variable d'interface rapide » ; (p, χ, θ) « doivent être éteintes » |
| Mémoire s (scalaire) | annexe F l. 829–837 ; livre II l. 1426 | ṡ = ε_s(χ − s), ε_s = 0,005 ≪ λ_χ |
| Mémoire vectorielle | livre II l. 1585 ; annexe F l. 825–1031 | ṡ = ε_s(\boldsymbol χ − \mathbf s) (livre II), \boldsymbol s (annexe F) |
| \vec s du livre III | livre III l. 582–660 | \dot{\vec s} = ε_s(\vec χ − \vec s), « où \vec χ porte l'écriture produite par l'épisode en cours » ; X_repos[\vec s] |
| \mathbf s des annexes H–K | annexe H l. 46–66 | « contenu mnésique survivant » ; \mathbf s = s \mathbf u_1 pour une famille alignée |
| θ de trace | annexes C–F, livre II ; annexe E l. 571 | « θ désigne ici une composante de la trace diagonale τ = (θ,θ) » |
| θ des annexes H–K | annexe H l. 57 | « l'horloge ou la phase lente intermédiaire » |
| État lent aligné | annexe I l. 70–106 | z = (p, χ, θ, s) ∈ Z ⊆ R⁴ |

**Diagnostic.**

[CONSTAT] Même loi, mêmes symboles : la loi de mémoire ε_s(χ − s) est écrite à l'identique au livre II (l. 1426), à l'annexe F (l. 831) et au livre III (\vec s, \vec χ, l. 651), avec la même constante ε_s. Le livre III ne renvoie pas explicitement à R2.

[CONSTAT] Rôles comparables, sans renvoi : aux annexes H–K, χ est une « variable d'interface rapide » à éteindre avant la sonde et \mathbf s un contenu qui survit, rôles cohérents avec la séparation λ_χ ≫ ε_s de R2. [CTRL] Aucun renvoi à R2, à l'annexe E ni au livre II n'apparaît dans les annexes H–K (recherche de « R2 », « Appendice E », « Appendice F », « livre II », « Tome II » : 0 occurrence).

[CONSTAT] θ joue deux rôles différents :
- dans R2, θ est une composante de la trace τ, écrite au Kairos par τ⁺ = τ⁻ + κ_Q χ⁻ ;
- aux annexes H–K, θ est une « horloge ou phase lente intermédiaire » à éteindre.

Ces deux rôles ne sont pas compatibles sans précision, car une composante de trace n'est pas une horloge. L'identité éventuelle de χ et s est donc plausible par la loi, alors que celle de θ ne l'est pas a priori.

[HYP] Les annexes H–K pourraient avoir été écrites comme une couche abstraite (« Cette écriture est fonctionnelle. Elle ne prétend pas que ces variables constituent l'unique paramétrisation », annexe H l. 60–62), dont R2 serait une réalisation possible. Cette lecture n'est pas déclarée dans les sources.

**Décisions antérieures applicables.** D4 (homonymies internes) ; A-G02-10 (écritures de la réduction scalaire) ; A-G02-13 (θ_0).

**Conditions et contraintes mathématiques.**
- Identifier χ (H–K) au χ de R2 exige que la décomposition X = (y, p, χ, θ, \mathbf s) soit une présentation de l'état de R2. Cela requiert de préciser ce que sont y et θ dans R2, et si p est la pression de R2.
- Identifier \mathbf s à la mémoire du livre II exige les mêmes dimensions : \mathbf s vectoriel (livre II l. 1585) contre s scalaire dans la famille alignée (annexe H).
- La mention « famille alignée dans une direction unitaire \mathbf u_1 » de l'annexe H correspond-elle à ⟨\boldsymbol s, \widehat{\boldsymbol χ}⟩ (annexe F) ? Ce point n'est pas instruit.
- Ces identifications sont des **décisions sémantiques**. Elles ne demandent pas de démonstration si elles sont posées comme lectures déclarées, mais un énoncé des annexes H–K appliqué à R2 en demanderait une.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | **Couche abstraite.** Les annexes H–K sont générales ; χ, θ, \mathbf s y sont des variables génériques ; R2 n'en est pas déclaré une instance. Les homonymies sont maintenues et documentées | aucune identité postulée | les lettres de R2 et de H–K restent en collision (N2), à traiter notationnellement en G0.5d |
| B | **Instance partielle.** χ et s (mémoire) identifiés entre R2, livre III et annexes H–K ; θ distingué (trace contre horloge) | rend compte de la loi commune ; isole le seul conflit de rôle (θ) | demande une déclaration de correspondance ; question dimensionnelle (scalaire, vecteur) à préciser |
| C | **Instance complète.** R2 est une réalisation des annexes H–K, avec θ réinterprété | unifie | contredit le rôle déclaré de θ de part et d'autre ; demanderait une démonstration |
| D | **Statu quo**, homonymies à instruire maintenues | aucune intervention | conserve trois homonymies non instruites |

**Disponibilité des notations.** Sans objet pour la décision SEM. Pour la suite (G0.5d), on relève que la trace porte déjà τ, θ et ϑ (ce dernier réservé au volume II, COL-VTH-01).

**Exemple.** Si l'option B est retenue, une phrase de renvoi aux annexes H–K identifiant χ et \mathbf s aux variables de R2 et distinguant θ.

**Conséquences.**
- Volume I : livre II, livre III, annexes E, F, H–K.
- Occurrences [CTRL] :
  - χ : 209, dont 148 côté R2 (annexe E 108, livre II 26, annexe F 14) et 56 côté H–K (I 24, H 23, K 8, J 1), plus 5 au livre III ;
  - \boldsymbol χ : 21 ;
  - s : 338 (tous rôles) ; \mathbf s : 66 ; \boldsymbol s : 6 ;
  - θ : 236, dont environ 174 côté trace (C 60, livre II 32, D 32, E 31, F 19) et environ 58 côté H–K (I 25, H 23, K 8, J 2), plus 3 au livre III.
- Volume II : aucune.
- Figures : [HYP] les figures de R2 (livre II, `figure_trois_seuils`, `figure_duree_appropriation`) pourraient porter χ ou θ ; à vérifier en G0.7.
- Lean : θ employé dans 24 fichiers pour la composante de trace (annexes C–D) ; aucun objet des annexes H–K formalisé.

**Dépendances.** Indépendant de S1. COL-THETA-01, COL-SYN-01 et COL-SYN-02 dépendent de S2 en G0.5d.

**Proposition argumentée.** L'option B suit au plus près les sources : elle reconnaît l'identité de loi (χ, s) et ne force pas θ. L'option A est la plus prudente si l'auteur veut garder les annexes H–K indépendantes de R2.

**Décision attendue.**
- (SEM) Les annexes H–K sont-elles une couche abstraite (A), ou R2 en est-il une instance partielle (B) ?
- (SEM) θ (trace) et θ (horloge) désignent-ils des objets distincts ?
- (SEM) \vec s (livre III), s ou \boldsymbol s (annexe F, livre II) et \mathbf s (H–K) désignent-ils la même mémoire ?

---

## S7 — Portée R2 du reset de pression (R-G0-16)

**Identifiants.**
- Collision : COL-SYN-08 (N2).
- Objets : `I.CORE.PRESSURE_RESET`, `I.R2.EVENT_CYCLE`.
- Relation : R002 (intravolume, établie pour le noyau, E6).
- Anomalie : A-G02-08.
- Réserve : R-G0-16.

**Définitions et références.**

| Source | Écriture |
|---|---|
| Livre I l. 626 ; compagnon l. 35 | P⁺_{i*} = r_P P⁻_{i*} |
| Annexes A l. 969, B l. 750, C l. 205 | P⁺_{i*} = r_P Θ |
| **Livre II l. 1057 (R2)** | p⁺ = r_P p⁻ |
| **Annexe E l. 564–567 (R2)** | p⁺ = r_P Θ |
| Annexe E l. 719, 726, 800, 822 | p_0 = r_P Θ ; événement à p(Δ) = Θ ; « finit par franchir Θ après chaque relaxation » ; p(t ; χ_n⁺, r_P Θ) − Θ |
| Annexe E l. 543–546 | ṗ = κ_χ √2 χ − κ_3 p (au repos exact du receveur) |
| Livre II l. 1033–1040 | ṗ = ⋯ + κ_χ ‖χ‖ |

**Diagnostic.**

[CONSTAT] R002 est établie pour le noyau par l'argument (a)–(c) : sur une exécution issue d'une condition initiale admissible, chaque saut a lieu avec P⁻ = Θ, si bien que les deux écritures du reset produisent les mêmes exécutions.

[CONSTAT] En R2, les deux écritures coexistent de la même manière : r_P p⁻ au livre II, r_P Θ à l'annexe E.

[CONSTAT] L'annexe E décrit un cycle où l'événement est déclenché à p = Θ (l. 726, 1105) et où p repart de r_P Θ. Au repos, sur ce cycle, p⁻ = Θ à chaque événement.

[CTRL] Le livre II, dans la section R2 (l. 1015–1066), ne mentionne pas Θ : la garde de l'événement n'y est pas écrite.

[CONSTAT] Le flot de p en R2 (« ⋯ + κ_χ‖χ‖ », livre II) n'est pas entièrement explicité au livre II. À l'annexe E, il est donné « au repos exact du système receveur » (x = 0, v = 0).

**Décisions antérieures applicables.** E6 (R002 acceptée pour le noyau, non étendue à R2 ; différence hors de P⁻ = Θ sauf r_P = 0).

**Conditions et contraintes mathématiques.** Transposer l'argument (a)–(c) à R2 demanderait :
- (i) une garde déclarée p ≥ Θ, ou un équivalent ;
- (ii) la continuité de p pendant le flot ;
- (iii) une condition initiale p(0) ≤ Θ ;
- (iv) qu'aucun autre événement (saut de χ, ou d'une autre variable) ne produise un saut avec p⁻ > Θ ;
- (v) un domaine hors du repos exact, si R2 est considéré hors du repos.

Les conditions (i) et (iii) sont déclarées à l'annexe E sur le cycle au repos. (iv) et (v) ne sont pas instruites. **Établir l'équivalence serait une démonstration** : elle n'est pas entreprise.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | **Restreindre la portée.** L'équivalence des écritures en R2 n'est déclarée que sur le cycle au repos de l'annexe E (p⁻ = Θ par construction) ; ailleurs, R-G0-16 reste ouverte | conforme aux sources ; aucune démonstration | le livre II conserve une écriture sans garde explicite |
| B | **Demander une démonstration** (conditions (i)–(v)) | étendrait R002 à R2 | non autorisé sans accord explicite (F3) |
| C | **Choix d'une écriture de référence pour R2** (r_P Θ ou r_P p⁻), indépendamment de l'équivalence, avec la garde déclarée | lève la synonymie, quel que soit le domaine | décision qui modifie potentiellement l'opérateur hors de p⁻ = Θ : l'auteur doit choisir la sémantique voulue |
| D | **Conserver la réserve** en l'état | aucune intervention | COL-SYN-08 non résolue pour R2 |

**Disponibilité des notations.** Sans objet (les symboles r_P, Θ, p sont existants). Pour mémoire, la pression s'écrit P au noyau et p en R2 : c'est une synonymie de casse, à examiner en G0.5d.

**Exemple avant et après** (option C, indicatif) : au livre II l. 1057, « p⁺ = r_P p⁻ » devient l'écriture retenue, et la garde de l'annexe E y est rappelée.

**Conséquences.**
- Volume I : livre II, annexe E ; pour mémoire, les 6 sites du noyau (R002).
- Volume II : aucune.
- Figures : [HYP] figures de R2 à vérifier en G0.7.
- Lean : la formalisation suit r_P Θ avec la garde P_i = Θ (README, annexe A) ; R2 n'est pas formalisé.

**Dépendances.** Indépendant. COL-SYN-08 en G0.5d.

**Proposition argumentée.** L'option A, éventuellement complétée par l'option C, ne demande aucune démonstration. Le choix de l'écriture de référence (C) est une décision de sémantique de l'opérateur que seul l'auteur peut prendre.

**Décision attendue.** (SCI) Quelle portée retient-on pour R2 (A, ou B avec autorisation) ? (SCI ou NOT) Quelle écriture de référence pour R2 et pour le noyau ?

---

## S5 — \Reach^{flow} et \Supp (volume II, interne)

**Identifiants.**
- Collision : COL-SUPP-01 (N4).
- Objets : `II.EFF.SUPPORT`, `II.EFF.REACH`.
- Anomalie : A-G02-02.

**Définitions et références.**
- Volume II l. 41–42 (macros \Supp, \Reach).
- Volume II l. 300 : « Dans le régime maximal constitutif, I = C. Par l'invariance d'admissibilité du socle, \Supp = C. »
- Volume II l. 480–489 : « Le support G_1 doit contenir les phases de flot et les deux bords de chaque cascade : \Reach^{G_1}_{\mathcal B}(I) = \Reach^{flow}_{\mathcal B}(I) ∪ {γ⁻(t), γ⁺(t) : t ∈ \mathcal T_ev(γ)}, \Supp^{G_1}_{\mathcal B}(I) = I ∪ \Reach^{G_1}_{\mathcal B}(I). »

**Diagnostic.**
- [CTRL] \Reach^{flow}_{\mathcal B}(I) n'est défini nulle part. \Supp nu (l. 300) précède la seule définition, donnée à granularité G_1 avec indices \mathcal B et I.
- [CONSTAT] Dans la formule l. 482–486, γ est libre : la quantification sur les exécutions γ issues de I sous \mathcal B (union sur γ) n'est pas écrite.
- [CONSTAT] À la l. 300, \Supp sans indices doit se lire, selon le contexte, comme \Supp_{\mathcal B}(I) avec I = C et \mathcal B la classe maximale (« régime maximal constitutif »), mais la granularité n'est pas précisée.
- [HYP] \Reach^{flow}_{\mathcal B}(I) se lit naturellement comme l'ensemble des points des phases de flot des exécutions issues de I sous \mathcal B. Cette lecture n'est pas déclarée.

**Décisions antérieures applicables.**
- F3 : G0.5b stabilise les conventions du volume II avant l'harmonisation du volume I.
- A-G02-07 (\Hyb : classe contre catégories).
- Granularités G_0, G_1 (volume II l. 461–478).

**Conditions et contraintes mathématiques.**
- La définition doit être compatible avec les deux granularités. À G_1, seuls les bords de cascade sont conservés (l. 477–480).
- L'égalité \Supp = C (l. 300) doit découler de l'invariance d'admissibilité du socle, qui garantit que les exécutions issues de C restent dans C. [CONSTAT] L'inclusion C = I ⊆ \Supp résulte de la forme I ∪ \Reach (l. 489). [HYP] L'inclusion inverse demande que les exécutions issues de C, bords de cascade compris, restent dans C : c'est le rôle invoqué de l'invariance d'admissibilité.
- Aucune démonstration n'est engagée.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Définir \Reach^{flow}_{\mathcal B}(I) comme l'union, sur les exécutions γ issues de I sous \mathcal B, des points de leurs phases de flot ; écrire la quantification sur γ ; indexer \Supp à la l. 300 | lève le N4 ; aucune structure nouvelle | ajout d'une définition au volume II |
| B | Remplacer la l. 300 par un renvoi à la définition des l. 480–489, déplacée en amont | supprime l'usage avant définition | réorganisation éditoriale |
| C | Statu quo, réserve documentée | aucune intervention | N4 maintenu dans le volume de référence |

**Disponibilité des notations.** [CTRL] \Reach et \Supp n'ont aucune occurrence au volume I ni aux compagnons. Les formes indexées sont propres au volume II.

**Exemple avant et après** (option A, indicatif) : \Reach^{G_1}_{\mathcal B}(I) = ⋃_γ ( \Reach^{flow}(γ) ∪ {γ^±(t) : t ∈ \mathcal T_ev(γ)} ), l'union portant sur les exécutions issues de I sous \mathcal B.

**Conséquences.**
- Volume II : l. 300, 480–490 (5 occurrences).
- Volume I : aucune.
- Figures : aucune.
- Lean : aucune.

**Dépendances.** Préalable à G0.5b (conventions du volume II).

**Estimation des occurrences.** 5.

**Proposition argumentée.** L'option A, accompagnée éventuellement de B, est minimale et reste dans la lecture contextuelle évidente. Elle reste toutefois une définition nouvelle du volume II, que l'auteur doit valider.

**Décision attendue.** (SCI) Quelle définition retient-on pour \Reach^{flow} ? (SCI) Quelle lecture de \Supp à la l. 300 (granularité, \mathcal B, I) ? (EDI) Faut-il déplacer la définition ?

---

## 8. Questions de portée connexes (non numérotées S)

Ces questions peuvent conditionner des décisions notationnelles. Elles sont rappelées sans être instruites à nouveau.

| Question | Référence | Effet sur G0.5 |
|---|---|---|
| Appartenance du noyau à \Hyb (réserve de recherche du volume II) | R-G0-15, X002 candidate | conditionne l'emploi des notations du socle (H1–H4, \Hyb) pour le noyau au volume I (G0.5c) ; maintien en réserve compatible avec la cohérence du référentiel |
| Égalité des domaines d'histoires (\Madm_x) | E4 ; X026 (b), X028, X029 | conditionne la synonymie COL-EQ-01 (« Nerode ») et COL-RESP-01 ; réexamen N3 de COL-EQ-01 si X028 est rejetée |
| Usage du terme « présentation » au volume I | S1 (diagnostic) ; COL-PRES-01 | décision terminologique en G0.5c |

---

## 9. Corrections scientifiques et constat Lean (circuit distinct)

Ces points ne relèvent pas de l'harmonisation notationnelle et ne sont pas soumis à l'arbitrage G0.5a. Ils sont présentés pour mémoire et pour éviter qu'une correction notationnelle ne les absorbe.

### 9.1 A-G02-14 et A-G02-15 (branche résistante)

| Id | Contenu | Statut | Référence |
|---|---|---|---|
| A-G02-14 | c₁ = −2,1779, c₂ = 0,3220 ; valeurs anciennes −2,1774 (livre II l. 482, annexe D l. 809, annexe F l. 319) et 0,3216 (livre II l. 484) ; résultat dépendant annexe F l. 330 | instruite (D2), correction en attente de l'auteur | `G0_03_crosswalk/D2_resistant_branch.md` |
| A-G02-15 | annulation exacte des termes en m₂ ; énoncés « s'annulent presque » et « origine non établie » inexacts | instruite, correction en attente | idem |

### 9.2 Constat Lean relatif à ζ_min (non instruit, non résolu)

**Références exactes.**
- Manuscrit, annexe D l. 1903–1932 : « Pour x > 0, cette équation équivaut à ζ = x / (Λ_q(x ; k_eff) tanh x). Définissons ζ_min(k) = min_{x>0} x / (Λ_q(x ; k) tanh x). Un état actif existe si ζ ≥ ζ_min(k). » Sont également concernés l. 1935–1947 (sous-espace antipodal, k = (α − g)/β, seuil ζ_min((α − g_comp)/β) = ζ) et la valeur numérique g_comp = 0,3757.
- Livre II l. 816 et 822 (ζ_min = 0,3986 et 0,3772, couplage aligné), l. 861 (ζ_min((α − g)/β) = ζ, branche antipodale).
- Lean : `iws-lean` à `e9fb1a6` (tag `annex-d-certified-v4.36.0`), fichier `IWS/AnnexD/CompetitionThreshold.lean`, en-tête l. 1–35 :
  - `psiComp` (l. 42) : Ψ_k(x) = 1/(Λ_q(x ; k) tanhc x), prolongée en 0 par 1 ;
  - `zetaInf` (l. 45) : ζ_inf(k) = inf_{x>0} Ψ_k(x) ;
  - théorèmes : `exists_amplitude_of_zetaInf_lt` (l. 113), `not_exists_amplitude_of_lt_zetaInf` (l. 132), `exists_psiComp_eq_zetaInf` (l. 141), `exists_amplitude_iff` (l. 171), `psiComp_zero_k_gt_one` (l. 184) ;
  - `README.md` l. 239 et 242–244 (« Écarts et corrections signalés »).

**Hypothèses de la formalisation.** λ ≥ 0, sous lequel 1 ≤ Λ_q ≤ 1 + λ (lemmes `one_le_LambdaQ`, `LambdaQ_le`) ; q ∈ N ; k réel.

**Énoncés formalisés** (lus, non recompilés) :
1. si ζ > ζ_inf(k), une amplitude active x > 0 existe ;
2. si ζ < ζ_inf(k), aucune n'existe ;
3. si ζ_inf(k) < 1, l'infimum est atteint en un x > 0 ;
4. pour ζ < 1, une amplitude active existe si et seulement si ζ ≥ ζ_inf(k) ;
5. pour k = 0, Ψ_0(x) > 1 sur (0, ∞) : la borne inférieure 1 n'est pas atteinte.

**Nature de la divergence.**
- [CONSTAT] Le manuscrit définit ζ_min(k) par un **minimum** sur x > 0. La formalisation établit que ce minimum n'existe pas pour k = 0, et le remplace par un **infimum** ζ_inf(k).
- [CONSTAT] L'énoncé du manuscrit (« existe si ζ ≥ ζ_min(k) ») est démontré sous la forme d'une équivalence dans le régime ζ < 1 (énoncé 4).
- [CONSTAT] Hors de ce régime, la formalisation fournit les énoncés 1 et 2, mais pas d'équivalence au point ζ = ζ_inf.
- La divergence porte donc sur l'**existence de l'objet défini** (minimum contre infimum) et sur le **domaine de validité de l'énoncé** (ζ < 1). Le mécanisme (seuil d'existence des puits actifs) n'est pas en cause.

**Énoncés du manuscrit concernés.** Annexe D, définition encadrée de ζ_min et énoncé d'existence (l. 1919–1932) ; seuil g_comp (l. 1947 et suivantes) ; livre II l. 816, 822, 861 (valeurs numériques). [HYP] Les valeurs 0,3986 et 0,3772 sont inférieures à 1. Si elles sont des valeurs de ζ_inf, l'énoncé 3 indique que l'infimum y est atteint ; ce point n'est pas vérifié ici (valeurs `[PROP-NUM]`, non recalculées).

**Statut.** Constat seulement ; aucune résolution entreprise (F4). Il relève du circuit de correction scientifique, comme A-G02-14 et A-G02-15. [IMPOSSIBLE] La formalisation n'a pas été recompilée (dépôt connexe en lecture seule).

**Décision attendue (circuit distinct).** Faut-il enregistrer ce constat comme anomalie (A-G02-16 par exemple) dans `RESERVES.md`, et selon quel calendrier de correction ?

> **Suite (clôture de G0.5a, § 19).** Constat enregistré comme **A-G02-16** dans `RESERVES.md` : infimum retenu comme définition générale ; hypothèses exactes des résultats Lean respectées, notamment ζ < 1 pour l'équivalence ; valeurs numériques inchangées sans vérification préalable.

---

## 10. Synthèse des décisions attendues

| Dossier | Décision principale | Type |
|---|---|---|
| S1 | domaine de 𝔛 (options A–D) ; niveau requis par la lecture terminale ; sens de « présentation » à l'annexe G | SEM, SCI |
| S4 | lecture de \mathcal R^{𝔅,ρ} (L1, L2, L3) ; non-circularité de (P5) à confirmer | SCI |
| S3 | nature de d_ρ (A–D) | SCI |
| S6 | distinction des deux profondeurs ; X037 | SEM |
| S2 | statut des annexes H–K par rapport à R2 ; identité de χ et s ; distinction de θ | SEM |
| S7 | portée R2 du reset ; écriture de référence | SCI |
| S5 | définition de \Reach^{flow} ; lecture de \Supp | SCI (volume II) |
| § 9.2 | enregistrement du constat ζ_min | circuit distinct |

## 11. Contrôles

| Contrôle | Résultat |
|---|---|
| Sources | [CTRL] `git diff 2703b44 -- Volume_I Volume_II` vide |
| Dépôts connexes | [CTRL] `iws-lean`, `IWS_minimality_package`, `IWS_1` : arbres propres ; `iws-lean` lu à `e9fb1a6` |
| Registre, table, catalogue | [CTRL] non modifiés (référence 305, `reference_E`, `reference_F`) |
| Décisions | aucune prise ; aucune notation sélectionnée ; aucune démonstration engagée |

G0.5a s'arrête ici, avant toute décision définitive et avant G0.5b.

> **Suite.** Les décisions ont été rendues ensuite : S1 (§ 12), S4 (§ 13), S3 (§ 14), S6 (§ 15), S2 (§ 16), S7 (§ 17), S5 (§ 18) ; clôture § 19. Les §§ 10–11 sont conservés en l'état de la remise.

---

## 12. Addendum — décision S1 (28 novembre 2026)

### 12.1 Décision de l'auteur

**Option A enrichie.** La généralité de 𝔛 est intentionnelle et préservée. Selon la conception initiale d'IWS, des systèmes peuvent évoluer indépendamment, posséder des histoires et des constitutions différentes, se rencontrer, interagir et éventuellement constituer des réseaux.

- 𝔛 désigne un **domaine déclaré de réalisations soumises à comparaison observationnelle**. Il n'est pas restreint aux états complets d'un système fixé.
- La comparaison des états d'un même système est un **cas particulier** du cadre général.
- Des réalisations de systèmes de constitutions distinctes peuvent être comparées, sous réserve des hypothèses d'exécutabilité et de comparabilité des réponses.
- \mathcal X (volume II) reste réservé aux états complets du système considéré ; aucune identification globale entre 𝔛 et \mathcal X n'est retenue.
- **Lecture terminale** : elle exige que la réalisation obtenue après exécution soit bien définie et appartienne au domaine de la lecture. Elle n'impose pas, par elle-même, un état d'un système fixé. Les conditions de définition et de stabilité du domaine sous les transitions sont précisées dans les énoncés qui les requièrent.
- **Présentations** : celles du volume I ne sont pas assimilées automatiquement à la notion formelle du volume II ; leur rapprochement éventuel reste à établir.
- **Contraintes** : ne postuler ni espace fibré, ni projection canonique, ni union disjointe d'espaces d'états ; aucune théorie des interactions ou des réseaux en G0. La structure mathématique générale du domaine des réalisations reste une **question de recherche ouverte**.

La décision est consignée dans `notations/decisions_G05.yaml` (entrée S1), avec ses conséquences sur la table, le registre et le catalogue, qui seront reportées en G0.5e.

### 12.2 Examen des 32 occurrences à la lumière de S1

Fichier : `audits/G0/G0_05_arbitrages/S1_mathfrak_X_review.csv`. La catégorie de G0.4 est conservée dans la colonne `categorie_G04` (F4), à côté de la lecture S1, des hypothèses locales requises, de leur déclaration dans la source et de la précision à examiner.

[CONSTAT] Les **32 occurrences sont compatibles avec S1**. Aucune ne requiert que 𝔛 soit un espace d'états d'un système fixé.

| Catégorie G0.4 | n | Lecture sous S1 |
|---|---|---|
| Réalisations | 18 | conformes ; transitions (7), comparaisons (3), réalisations initiales (2), métriques (2), échelle (1), Acc (1), préfixe (1), carte de réponse (1) |
| États d'un système fixé | 2 | **lecture terminale (annexe G l. 228)** : conforme, la lecture demande une réalisation terminale définie et appartenant au domaine de τ_ρ, et non un état d'un système fixé ; **réalisations au repos (livre III l. 1001)** : cas particulier admis par S1 |
| Indéterminé | 12 | quotients et projections (4), résumés (2), métriques (2) : héritent du domaine déclaré ; déclarations (4) : annexe G l. 46 et 868, libellé « états complets ou, plus généralement, des présentations de systèmes », à rapprocher de S1 ; annexe L l. 22 et 500, « systèmes ou conditions initiales », compatible, « conditions initiales » relevant du cas particulier |

**Hypothèses locales requises** (codes définis dans `decisions_G05.yaml`, nombre d'occurrences concernées) :

| Code | Contenu | n |
|---|---|---|
| H-EXEC | exécutabilité de la classe d'histoires depuis la réalisation | 27 |
| H-COMP | comparabilité des réponses (même 𝔅, même ρ, même \mathcal Y_ρ) | 12 |
| H-STAB | stabilité du domaine sous les transitions | 11 |
| H-RAFF | raffinement et compatibilité des projections ((O3)–(O4)) | 4 |
| H-TERM | réalisation terminale définie dans le domaine de la lecture ; (O2′) | 2 |
| H-RES | résumé défini sur toutes les réalisations comparées | 2 |
| H-REPOS | notion de repos définie pour la réalisation | 1 |
| H-SUFF | compatibilité au suffixe | 1 |

[CONSTAT] H-EXEC est déclarée explicitement à l'annexe G l. 128 (« chaque histoire de 𝔅 possède une exécution et une lecture bien définies »), mais **n'est pas énoncée au livre III**, où elle reste implicite (« toute histoire admissible produit la même réponse à partir de X et de Y », l. 349–360). H-COMP n'est déclarée nulle part ; elle est impliquée par l'annexe G l. 318 (« égalité de deux fonctions sur un même domaine »). H-STAB est déclarée par le typage Φ_e : 𝔛 → 𝔛. Lorsque 𝔛 contient des réalisations de constitutions distinctes, ce typage suppose que chaque épisode soit défini sur chacune d'elles, ce que le texte n'énonce pas.

[CONSTAT] Sites de libellé à examiner sous S1 (hors des 32 occurrences, sans modification) : « dépend seulement de l'état terminal » (annexe G l. 228) ; « depuis l'état atteint après \mathcal H_0 » (annexe G l. 356) ; « l'état atteint à la fin de la sonde » (livre III l. 316). Sous S1, « état » s'y lit comme « réalisation atteinte ». Décision éditoriale ultérieure.

### 12.3 Effets sur la table, le registre et le catalogue

- **Table** (inchangée, `reference_E` intacte) : X043 et X044 restent UNK au niveau général. X010, X011 et X026 restent conditionnelles : elles sont licites dans le cas particulier des états d'un même système, avec H-EXEC restreinte à \Madm_x. Aucune ligne n'est modifiée en G0.5a ; report en G0.5e.
- **Registre** (inchangé, `reference_305` intacte) : à reporter en G0.5e, la désignation de `I.G.REALIZATION_SPACE` et `I.III.REALIZATION_SPACE` et la requalification du motif AMBIGUOUS.
- **Catalogue** (`notations/collisions.yaml`, `reference_F` intacte) : champ `decision_G05` ajouté à COL-X-01, COL-SYN-06, COL-RESP-01 et COL-PRES-01. Le niveau N4 de COL-X-01 est conservé comme diagnostic ; son volet notationnel et éditorial est renvoyé en G0.5c–d. COL-PRES-01 est confirmée comme homonymie.

### 12.4 Conséquences pour les autres dossiers

- **S4** : le domaine des X dans \mathcal R^{𝔅,ρ} est le domaine déclaré de S1 ; les lectures L1–L3 restent ouvertes.
- **S6** : ℓ_{c,𝔅,ρ} est défini sur le domaine déclaré, la comparaison de réalisations de constitutions distinctes comprise ; la question reste inchangée.
- **S3** : sans effet.
- S2, S5, S7 : indépendants de S1.

### 12.5 Contrôles

[CTRL] `build_collisions.py` : 0 erreur ; 37 tests verts ; sources inchangées depuis `2703b44` ; `reference_305`, `reference_E`, `reference_F` intactes ; dépôts connexes propres.

---

## 13. Addendum — décision S4 (28 novembre 2026)

### 13.1 Décision de l'auteur

**Option A, lecture L1.**
- Introduire explicitement dans l'annexe G l'application globale de réponse sur une classe d'histoires déclarée :
  \mathcal R^{𝔅,ρ} : 𝔛 → \mathcal Y_ρ^{𝔅}, X ↦ (\mathcal R_X^ρ(\mathcal H))_{\mathcal H∈𝔅}.
- La définition suppose satisfaites les conditions d'exécutabilité et de comparabilité des réponses de S1 (H-EXEC, H-COMP). Elle n'introduit aucune structure supplémentaire sur l'espace des lectures ni sur le domaine des réalisations.
- L'équivalence observationnelle existante est l'égalité des images par cette application.
- **(P5)** : préciser que la lecture dépend de l'exécution produite et non de la convention de factorisation entre état et loi. (P5) ne suppose pas directement l'égalité des cartes de réponse des deux présentations ; cette égalité reste une conséquence de l'identité des exécutions et de l'invariance de leur lecture.
- **D-08** : contenu scientifique conservé ; la distinction déclarative entre état et loi n'est pas, en général, déterminée par l'application globale de réponse.
- **Réserve** sur (P4), consignée sans modification du théorème.
- Symboles définitifs renvoyés à l'arbitrage notationnel ; aucun manuscrit modifié avant G0.7.

### 13.2 Vérifications dans les sources (lecture seule)

- [CTRL] \mathcal R_X^ρ(\mathcal H) est à valeurs dans \mathcal Y_ρ pour les deux types de lecture : terminale, τ_ρ : 𝔛 → \mathcal Y_ρ (annexe G l. 228), et de chemin, ω_ρ : Exec → \mathcal Y_ρ (l. 243). Le codomaine \mathcal Y_ρ^{𝔅} est donc bien formé dès que H-EXEC et H-COMP valent.
- [CTRL] L'équivalence (annexe G l. 307–315) s'écrit déjà « ∀\mathcal H∈𝔅, \mathcal R_X^ρ(\mathcal H) = \mathcal R_Y^ρ(\mathcal H) », c'est-à-dire l'égalité des images par la nouvelle application : la définition ne modifie pas ∼_{𝔅,ρ}.
- [CTRL] La démonstration du théorème K (l. 193–197) conclut déjà que « les cartes de réponse et les quotients d'observation coïncident » : la lecture L1 est celle qu'emploie la preuve.
- [CTRL] La forme \mathcal Y_ρ^{𝔅} n'a aucune occurrence dans les sources gelées.
- [CONSTAT] Le terme « carte de réponse » désigne déjà d'autres objets : Ω_{\mathcal P,ρ} (annexe H l. 36, 266) et \widehat Ω^{(4)}, \widehat Ω^{(5)} (annexe K l. 274). Ces cartes portent sur des paramètres de sonde, non sur la famille indexée par 𝔅. D'où le libellé « application globale de réponse », à distinguer en G0.5d (COL-OME-01).
- [CONSTAT] Dans le théorème K, les réponses sont notées \mathcal R_{pl}^ρ et \mathcal R_{fig}^ρ (l. 186–188) : l'indice est la présentation, et la condition initiale (x_0, γ_0) reste implicite. Cette écriture est compatible avec L1 ; sa mise en cohérence relève de l'éditorial (G0.7).

### 13.3 Réserve sur (P4) (R-G0-17)

- Texte : (P4), annexe K l. 95–98 : « Pour une condition initiale et une histoire données, les deux présentations définissent une même exécution déterministe. »
- Lemme K (l. 128–139), sous (P1)–(P4) et (P6) : Exec_{pl}(x_0, γ_0 ; \mathcal H) = Exec_{fig}((x_0, γ_0) ; \mathcal H) après identification canonique.
- [CONSTAT] Lu littéralement, (P4) contient la conclusion du lemme. La démonstration (l. 142–161) n'invoque toutefois que l'unicité locale (l. 149), c'est-à-dire le déterminisme de chaque présentation, puis l'identité des mises à jour aux événements.
- [HYP] La formulation visée serait : chaque présentation définit une exécution déterministe (ou, en extension stochastique, les deux sont couplées par la même réalisation du bruit). Cette hypothèse n'est ni vérifiée ni appliquée ici.
- Statut : consignée dans `RESERVES.md` (R-G0-17) et au catalogue (SCI-04) ; circuit de correction scientifique ; théorème non modifié.

### 13.4 Proposition éditoriale indicative (non appliquée)

À valider en G0.7, symboles sous réserve de G0.5d.
- Annexe G, section « Équivalence et quotient d'observation », avant l'éq. (annexe-G-equivalence) : définition de l'application globale de réponse ; puis « X ∼_{𝔅,ρ} Y ⇔ \mathcal R^{𝔅,ρ}(X) = \mathcal R^{𝔅,ρ}(Y) ».
- Annexe K, (P5) : « La lecture ω_ρ ne dépend que de l'exécution produite, et non de la convention de factorisation entre état et loi », avec renvoi à l'annexe G pour \mathcal R^{𝔅,ρ}.
- Annexe K, D-08 : renvoi à la définition de l'annexe G ; contenu inchangé.

### 13.5 Effets

- **Registre** (inchangé, `reference_305` intacte) : à reporter en G0.5e, la désignation de `I.K.CLASS_RESPONSE` et la requalification de son statut AMBIGUOUS.
- **Table** : aucune relation modifiée.
- **Catalogue** (`reference_F` intacte) : `decision_G05` ajouté à COL-RHO-08, COL-RESP-01, -02, -03 et COL-OME-01 ; entrée SCI-04 ajoutée aux corrections scientifiques. Le niveau N4 de COL-RHO-08 est conservé comme diagnostic.
- **Anomalie A-G02-05** : lecture arbitrée ; levée à l'intégration (G0.7).
- **Autres dossiers** : S6 (ℓ_{c,𝔅,ρ}) peut s'appuyer sur l'application globale ; sa question reste ouverte. S2, S3, S5, S7 : sans effet.

### 13.6 Contrôles

Voir STATUS.md (contrôles G0.5a).

---

## 14. Addendum — décision S3 (28 novembre 2026)

### 14.1 Décision de l'auteur

**Option A, avec précision de portée.**
- d_ρ désigne une **distance déclarée** sur l'espace de lecture \mathcal Y_ρ, dans le cadre particulier de l'étude quantitative de l'extinction approchée.
- L'existence et le choix de cette distance ne sont **pas des hypothèses générales** du cadre observationnel d'IWS. La résolution ρ ne détermine pas nécessairement une distance canonique.
- **Portée scientifique** : la borne de l'annexe I reste une estimation conditionnelle ; son établissement exige des hypothèses de régularité supplémentaires, et la déclaration d'une distance ne suffit pas à l'établir. Pour une lecture binaire, la distance discrète est retenue pour la remarque sur le voisinage des frontières de réponse.
- **Distinction** : d_ρ (sur les lectures) est distincte de la pseudo-ultramétrique d_{c,𝔅,ρ} de l'annexe L (sur le domaine des réalisations). Aucune relation n'est postulée.
- **Éditorial** : formulation locale dans le paragraphe « Extinction approchée » de l'annexe I ; caractère conditionnel préservé ; notation définitive avec la famille ρ ; aucun manuscrit modifié avant la phase d'application.

### 14.2 Vérifications dans les sources (lecture seule)

- [CTRL] d_ρ n'a toujours qu'une occurrence (annexe I l. 497), dans un paragraphe qui ne formule aucun énoncé démontré (« exige une régularité locale qui n'est pas contenue dans la Proposition [I-état-lent-aligné] », l. 504).
- [CTRL] La proposition de l'annexe H à laquelle renvoie le paragraphe (`prop:H-extinction-approchee`, l. 646–660) est explicitement un « énoncé conditionnel ». Elle est rattachée à QO-74 et « ne doit pas être utilisée comme théorème acquis » (l. 662–665). Elle ne fait intervenir aucune distance sur les lectures : la conclusion est une **égalité** de la réponse avec Ω_{\mathcal P,ρ}(\mathbf s) hors d'une bande η(ε) autour de la frontière, la distance portant sur les contenus. S3 ne modifie pas ce statut.
- [CTRL] d_{c,𝔅,ρ} est définie à l'annexe L l. 176 et qualifiée de pseudo-ultramétrique l. 184 ; ses arguments sont des réalisations X, Y. Aucune occurrence ne relie les deux objets.
- [CONSTAT] La borne de l'annexe I est énoncée « pour une observable pré-binaire ». À l'annexe H (l. 649), l'observable pré-binaire est une observable **réelle** avant seuillage. Si la lecture considérée est celle d'avant seuillage, les valeurs comparées par d_ρ sont réelles ; si c'est la lecture binaire, la distance discrète s'applique (cas retenu par S3). La formulation locale devra dire sur quelle lecture porte \mathcal Y_ρ dans ce paragraphe. C'est une précision éditoriale, sans question mathématique nouvelle.

### 14.3 Proposition éditoriale indicative (non appliquée)

Annexe I, paragraphe « Extinction approchée », l. 494–507, symboles sous réserve de l'arbitrage de la famille ρ :

> « Si l'espace de lecture \mathcal Y_ρ est muni d'une distance déclarée d_ρ — donnée locale à cette étude, non fournie par la résolution ρ —, une borne de la forme d_ρ(\widehat Ω(p,χ,θ,s), Ω(s)) ≤ L_p|p| + L_χ|χ| + L_θ|θ| exige une régularité locale supplémentaire, qui n'est pas contenue dans la Proposition […]. Pour une lecture binaire munie de la distance discrète, une telle borne ne peut pas être uniforme au voisinage de Σ_{\mathcal P,ρ} […]. »

Une mention de la distinction avec d_{c,𝔅,ρ} pourra être ajoutée à l'annexe L, ou à l'index des notations, lors de l'application.

### 14.4 Effets

- **Registre** (inchangé, `reference_305` intacte) : à reporter en G0.5e, la désignation de `I.I.OBSERVATION_DISTANCE` et la requalification de son statut AMBIGUOUS ; `I.L.SEPARABILITY_PSEUDOMETRIC` inchangé.
- **Table** : aucune relation créée entre d_ρ et d_{c,𝔅,ρ}.
- **Catalogue** (`reference_F` intacte) : `decision_G05` ajouté à COL-RHO-07 (niveau N4 conservé comme diagnostic) et à COL-RHO-01 (d_ρ à intégrer à l'arbitrage de l'indice ρ, G0.5c).
- **Anomalie A-G02-04** : nature arbitrée ; levée à l'intégration.
- **Autres dossiers** : sans effet sur S2, S5, S6, S7. La lecture de \widehat Ω et Ω comme cartes de réponse sur les paramètres de sonde reste distincte de l'application globale de S4 (COL-OME-01).

---

## 15. Addendum — décision S6 (28 novembre 2026)

### 15.1 Décision de l'auteur

**Option A.** La profondeur de séparabilité du volume I et la profondeur événementielle du volume II sont deux objets mathématiques distincts.
- **Volume I** : ℓ_{c,𝔅,ρ}(X,Y) mesure l'infimum des complexités des histoires permettant de distinguer deux réalisations dans un cadre observationnel déclaré.
- **Volume II** : k compte les Kairos successifs pris en considération dans la comparaison des chemins structurels, sous une histoire commune fixée.
- **Relations** : X037 passe de UNK à DIST ; X036 est conservée comme analogie entre les deux mécanismes de raffinement. Aucune identité, spécialisation, monotonie commune ni relation quantitative n'est postulée. La distinction n'affirme pas l'impossibilité d'une relation future.
- **Terminologie** : désignations explicites à privilégier, « profondeur de séparabilité » (volume I), « profondeur événementielle » ou « profondeur en nombre de Kairos » (volume II). Choix définitif en G0.5c.
- **Réserve de recherche** (R-G0-18) : une correspondance entre complexité des histoires et nombre de Kairos traversés exigerait des hypothèses et des résultats supplémentaires ; le nombre de Kairos produits par une histoire peut dépendre de la réalisation initiale, contrairement à une fonction de complexité définie sur les seules histoires. Aucune démonstration engagée.
- Réexaminer le niveau de COL-DEPTH-01 au regard de F1, sans reclassement automatique. Aucun manuscrit modifié.

### 15.2 Réexamen de COL-DEPTH-01 au regard de F1

La règle F1 classe en N3 une collision intervolumes entre objets distincts dont les portées, les rôles ou les contextes sont assez proches pour compromettre l'interprétation du corpus commun. Les critères ont été examinés un à un.

| Critère | Constat | Source |
|---|---|---|
| Portée intervolumes | [CTRL] oui (portée `inter`) | catalogue |
| Objets distincts | [CTRL] établi par S6 (X037 DIST) ; avant S6, la distinction n'était pas établie, ce qui motivait le maintien en N2 | `revue_F1` |
| Proximité des rôles | [CONSTAT] chacune gradue la séparation de deux objets d'un système par des histoires, et chacune indexe une filtration décroissante d'équivalences (≡_b ; \mathcal P_k et ≡_k^{\mathcal H}), analogie consignée en X036 | annexe L l. 235–273 ; volume II l. 873, 1122–1134 |
| Proximité des contextes | [CONSTAT] dans les deux volumes, la profondeur est reliée à l'équivalence « comportementale » : « De la profondeur finie à l'équivalence comportementale » (volume II l. 1114), « Complétude de la profondeur finie » (l. 1161) ; « congruence comportementale » (annexe G l. 14, 457), « taxonomie comportementale » (annexe L l. 298) | sources gelées |
| Emploi du terme sans qualificatif | [CTRL] volume II : 49 emplois de « profondeur », un seul qualifié (« Profondeur comportementale », l. 318) ; volume I : emplois non qualifiés au livre III l. 2382, à l'annexe G l. 617, à l'annexe L l. 18, 283, 294, 343, et dans l'introduction (main.tex l. 174, 176, 265) | recensement |
| Risque d'interprétation | [CONSTAT] un lecteur du corpus commun peut lire ℓ_{c,𝔅,ρ} comme un nombre de Kairos, ou k comme une profondeur de séparabilité ; S6 exclut précisément cette lecture | — |
| Réservation du volume II | ℓ est réservé à l'indice de coordonnées et désigne ℓ_± dans le bloc conique : rôles non proches ; facteur aggravant fixant la priorité, sans effet sur le niveau | V5.16 |

**Conclusion.** COL-DEPTH-01 passe de **N2 à N3**. Le motif est la proximité des rôles et des contextes jointe à l'emploi non qualifié du terme, et non la seule distinction établie par S6. Le reclassement est documenté dans le catalogue (`niveau_G04_initial: N2`, `reclassement_F1`), et la `revue_F1` initiale est conservée. Le traitement terminologique et notationnel relève de G0.5c, où les N3 sont arbitrées.

**COL-EQ-02** (≡_b contre ≡_k^{\mathcal H}) a été réexaminée avec elle : **N2 maintenu**. Les deux relations sont distinctes et portent des indices différents ; le risque d'interprétation est porté par le terme « profondeur », traité dans COL-DEPTH-01, non par le glyphe ≡ indexé.

**Effet sur le bilan courant** (`reference_F` inchangée, qui conserve le bilan figé de G0.4 après F1 : N3 7, N2 32) : N0 4, N1 18, N2 31, N3 8, N4 4. Reclassements consignés : COL-PHI-01 (N3 → N2), COL-C-01 (N3 → N2), COL-DEPTH-01 (N2 → N3).

### 15.3 Effets

- **Table** (inchangée, `reference_E` intacte) : X037 UNK → DIST, X036 maintenue ANA ; report en G0.5e.
- **Registre** (inchangé) : désignations de `I.L.SEPARABILITY_DEPTH` et `II.DEPTH.DEPTH_RANK` à reporter en G0.5e, sous réserve de G0.5c.
- **Catalogue** : COL-DEPTH-01 reclassée N3, avec `decision_G05` ; COL-EQ-02 annotée, N2 maintenu.
- **Réserves** : R-G0-18 ouverte (recherche).
- **Constat incident pour S4** : l'introduction du volume I (main.tex l. 172) écrit déjà que deux systèmes sont équivalents « lorsque leurs cartes de réponse coïncident sur 𝔅 », ce qui corrobore la lecture L1 de S4 et l'emploi du terme « carte de réponse » pour l'application globale (à traiter avec COL-OME-01 en G0.5d).
- **Autres dossiers** : S2, S5, S7 sans effet.

---

## 16. Addendum — décision S2 (28 novembre 2026)

### 16.1 Décision de l'auteur

**Option A enrichie.** Les annexes H–K ont été conçues comme un **cadre observationnel général**, et non comme une abstraction exclusivement fondée sur R2. Cette généralité est intentionnelle et préservée.

- **R2** est un mécanisme dynamique particulier, susceptible de fournir une réalisation du cadre fonctionnel des annexes H–K. Son statut de réalisation effective reste à établir. Il ne faut pas supposer que R2 satisfait automatiquement les hypothèses d'extinction, de survivance mnésique et de réponse de ces annexes, ni imposer ses équations au cadre général.
- **χ** : correspondance fonctionnelle candidate entre la variable d'interface de R2 et celle des annexes H–K. La proximité des rôles ne suffit pas à établir l'identité mathématique.
- **Mémoire s** : correspondance candidate entre les mémoires de R2, du livre III et des annexes H–K. Trois niveaux sont distingués :
  - le mécanisme dynamique de constitution de la mémoire ;
  - le contenu mnésique étudié dans le cadre observationnel ;
  - les représentations scalaires, vectorielles et alignées.
  
  L'identité de certaines lois n'implique pas une identité générale des objets. La séparation des échelles temporelles ne doit pas être confondue avec la persistance asymptotique de la mémoire.
- **θ** : objets déclarés distincts, la composante de trace (annexes C–F, livre II) et l'horloge ou phase intermédiaire (annexes H–K). L'homonymie est traitée en G0.5d, en préservant les identifiants Lean existants.
- **Notation** : ne pas imposer une notation différente à chaque variable générique et à chacune de ses réalisations candidates ; portées et risques examinés en G0.5d.
- **Réserve de recherche** (R-G0-19) : raccord formel entre R2 et les annexes H–K. Aucune démonstration engagée ; aucun manuscrit modifié.

### 16.2 Vérifications dans les sources (lecture seule)

- [CTRL] L'annexe H déclare elle-même la généralité visée : « Cette écriture est fonctionnelle. Elle ne prétend pas que ces variables constituent l'unique paramétrisation possible de l'état » (l. 60–62). L'hypothèse [HYP] du dossier S2 (couche abstraite) est ainsi confirmée par l'auteur.
- [CTRL] Aucun renvoi à R2, à l'annexe E, à l'annexe F ni au livre II dans les annexes H–K : constat du dossier inchangé. S2 n'en demande pas : le raccord est une question de recherche.
- [CONSTAT] **Séparation des échelles et persistance.** La loi ṡ = ε_s(χ − s), avec ε_s = 0,005 ≪ λ_χ (annexe F l. 830–836), fait de s une variable lente qui relaxe vers χ. L'annexe H qualifie \mathbf s de « contenu mnésique survivant », « la composante autorisée à survivre » quand (p, χ, θ) sont éteintes (l. 55–64). La lenteur de s est établie par la loi ; la nature de sa survivance après extinction de χ, persistance asymptotique ou survivance à l'échelle de la sonde, n'est pas tranchée par les sources. C'est l'un des points que S2 renvoie à la réserve R-G0-19. Aucune analyse n'est entreprise.
- [CONSTAT] **Dimensions.** Mémoire scalaire s (annexe F l. 829), vectorielle \boldsymbol s (annexe F) et \mathbf s (livre II l. 1585), \vec s (livre III), alignée \mathbf s = s\mathbf u_1 (annexe H), état lent z = (p, χ, θ, s) ∈ R⁴ (annexe I). Ces représentations relèvent du troisième niveau distingué par S2.
- [CTRL] Les relations intra du registre (`homonyme_a_instruire` : χ R2 ↔ χ H ; \vec s ↔ s F ; s F ↔ \mathbf s H) deviennent des correspondances candidates. Elles seront reportées en G0.5e ; le registre reste inchangé (`reference_305`).

### 16.3 Effets

- **Registre** (inchangé) : à reporter en G0.5e, la requalification des trois relations intra, et la distinction de `I.H.SLOW_CLOCK` d'avec la composante de trace.
- **Table** : sans objet ; correspondances internes au volume I.
- **Catalogue** (`reference_F` intacte) : `decision_G05` ajouté à COL-CHI-01, COL-S-01, COL-THETA-01, COL-SYN-01 et COL-SYN-02. Niveaux inchangés (N2) : S2 ne modifie ni la portée ni la proximité des rôles retenues en G0.4. Le traitement notationnel relève de G0.5d.
- **Anomalies** : A-G02-10 et A-G02-13 restent ouvertes ; S2 précise que leur θ est la composante de trace.
- **Lean** : identifiants θ des annexes C–D préservés (contrainte pour G0.5d).
- **Réserves** : R-G0-19 ouverte (recherche).
- **Autres dossiers** : S1 fournit le cadre de comparabilité des réponses invoqué par R-G0-19 ; S5 et S7 sans effet.

---

## 17. Addendum — décision S7 (28 novembre 2026)

### 17.1 Décision de l'auteur

**Option A, complétée par une convention d'écriture.**
- **Noyau** : l'équivalence entre reset proportionnel et reset au seuil demeure établie dans le cadre des exécutions admissibles déjà instruites (R002, E6).
- **R2** : l'équivalence est retenue **uniquement** sur le cycle au repos de l'annexe E, où les événements interviennent à p⁻ = Θ. Elle n'est pas étendue à l'ensemble des exécutions de R2 sans justification supplémentaire.
- **Convention d'écriture** :
  - p⁺ = r_P p⁻ est l'expression privilégiée du mécanisme général de relaxation ;
  - p⁺ = r_P Θ est conservée là où le déclenchement exact au seuil est explicitement établi, et présentée comme une spécialisation conditionnelle de la première ;
  - aucune modification implicite des domaines de définition ou des gardes.
- **Lean** : définitions et énoncés de l'annexe A conservés ; leur correspondance avec l'écriture proportionnelle, sous déclenchement exact au seuil, est documentée ; aucun fichier Lean modifié.
- **Réserve** : R-G0-16 maintenue pour l'extension au cadre général de R2. Aucune démonstration engagée ; aucun manuscrit modifié.

### 17.2 Correspondance avec la formalisation Lean (lecture seule, `iws-lean` à `e9fb1a6`)

| Élément | Lean | Manuscrit (écriture générale) |
|---|---|---|
| Reset | `jumpStep z Θ rP` : la pression du nœud sélectionné `jumpNode z Θ h` devient `rP * Θ`, les autres sont inchangées (`IWS/Core/NonExplosion/JumpMechanics.lean` l. 463–470) | P⁺_{i*} = r_P P⁻_{i*} (livre I l. 626) |
| Garde | P_i = Θ | P_i ≥ Θ (noyau) |
| Domaine | `ContinuousState.FlowAdmissible Θ` : 0 ≤ P_i ≤ Θ (états de C) ; le théorème final montre que l'exécution reste dans C | condition initiale admissible |
| Correspondance | [CTRL] déjà énoncée au README l. 127–131 : sur C, la garde Lean P_i = Θ coïncide avec P_i ≥ Θ et le reset r_P Θ avec r_P P_i^- ; « Hors de C, les deux sémantiques divergent, et ce cas n'est pas traité ici » | — |

La correspondance demandée par S7 est donc **déjà documentée** côté Lean, dans les termes mêmes de la décision : le reset r_P Θ est la spécialisation de r_P P⁻ sous déclenchement exact au seuil, garanti sur C. Rien n'est à ajouter au dépôt connexe. La formalisation porte sur le noyau ; R2 n'est pas formalisé.

### 17.3 Application de la convention (relevé, non appliqué)

| Site | Écriture actuelle | Lecture sous S7 | Condition à rappeler à l'application |
|---|---|---|---|
| Livre I l. 626 ; compagnon l. 35 | r_P P⁻ | écriture générale | aucune |
| Annexes A l. 969, B l. 750, C l. 205 | r_P Θ | spécialisation conditionnelle ; déclenchement au seuil établi pour le noyau (invariance de C, annexe A) | renvoi à la condition P⁻ = Θ, sans modifier les gardes |
| Livre II l. 1057 (R2) | r_P p⁻ | écriture générale | la garde n'est pas écrite au livre II (l. 1015–1066) ; aucune garde ne doit être ajoutée implicitement |
| Annexe E l. 564–567, 719, 822 (R2) | r_P Θ | spécialisation conditionnelle sur le cycle au repos (événement à p = Θ, l. 726) | portée limitée au cycle au repos |

[CONSTAT] Les sites des annexes A–C relèvent du noyau, pour lequel le déclenchement au seuil est établi (R002). Le relevé de chaque site, et la forme exacte du rappel de la condition, relèvent de la phase d'application.

### 17.4 Effets

- **Catalogue** : `decision_G05` ajouté à COL-SYN-08 ; N2 maintenu. La synonymie de casse P (noyau) / p (R2) est renvoyée en G0.5d.
- **Réserves** : A-G02-08, portée et convention arbitrées ; R-G0-16 maintenue, avec les conditions d'extension précisées.
- **Table** : R002 inchangée.
- **Registre** (inchangé) : écriture générale et spécialisation conditionnelle à reporter en G0.5e pour `I.CORE.PRESSURE_RESET` et `I.R2.EVENT_CYCLE`.
- **Lean** : aucun fichier modifié ; dépôt connexe propre.
- **Autres dossiers** : sans effet.

---

## 18. Addendum — décision S5 (28 novembre 2026)

### 18.1 Décision de l'auteur

**Option A, complétée par B sur le plan éditorial.** L'accessibilité est définie existentiellement, par union sur les exécutions admissibles issues du domaine initial I sous les histoires de la classe considérée.
- **Reach^{flow}_{\mathcal B}(I)** : union des états visités pendant les phases de flot des exécutions admissibles issues de I sous \mathcal B. Les objets d'exécution du volume II sont réemployés ; aucun nouvel objet constitutif.
- **Reach^{G_1}_{\mathcal B}(I)** : états des phases de flot retenues à cette granularité et deux bords de chaque cascade, pour toutes les exécutions admissibles considérées. La quantification est explicitée ; la distinction G_0 / G_1 est strictement préservée.
- **Support** : Supp^{G_1}_{\mathcal B}(I) = I ∪ Reach^{G_1}_{\mathcal B}(I) est conservée. L'égalité Supp^{G_1}_{\mathcal B}(C) = C résulte de l'inclusion de I dans le support et de l'invariance d'admissibilité des états retenus. Ce n'est ni un résultat de contrôlabilité ni d'accessibilité mutuelle.
- **Ligne 300** : préciser la classe d'histoires maximale et la granularité ; ne pas affirmer l'indépendance du support vis-à-vis de la granularité sans justification.
- **Éditorial** : définition avant le premier usage, ou renvoi explicite ; notations Reach et Supp préservées. COL-SUPP-01 et A-G02-02 : résolution sémantique consignée, sous réserve des vérifications ; N4 conservé comme diagnostic historique.

### 18.2 Vérifications demandées (lecture seule)

**Objets réemployables.** [CTRL] γ_{x,\mathcal H} := Exec(x,\mathcal H), sur dom γ ⊆ R_{≥0} × N (l. 87–89) ; \mathcal B_x := \mathcal B ∩ \Madm_x (l. 202) ; régime maximal I = C, \mathcal B = \M (l. 167, 231) ; trajectoire G_1 \bar γ, temps événementiels \mathcal T_ev(γ), bords γ^±(t) et convention γ^-(0) := x_0 (l. 467–477) ; invariance d'admissibilité (l. 91–95). Ces objets suffisent : aucun objet nouveau n'est nécessaire.

**V1 — Segments de durée nulle.**
- [CTRL] La forme du domaine hybride n'est pas précisée (l. 89 : « dom γ ⊆ R_{≥0} × N ») et l'expression « phase de flot », employée l. 91, 249, 333, 793, n'est définie nulle part.
- [CONSTAT] Dans un domaine hybride usuel, une cascade au temps t occupe plusieurs indices j de même temps t ; ses états intermédiaires sont portés par des composantes de durée nulle {t} × {j}. Définir Reach^{flow} comme l'union des valeurs de γ sur **toutes** les composantes de dom γ réintroduirait donc ces états à G_1, contre la l. 467.
- [CONSTAT] Une définition par la trajectoire G_1 hors des temps événementiels les exclut, sans objet nouveau. Indicativement, sous réserve de l'auteur :
  Reach^{flow}_{\mathcal B}(I) = ⋃_{x∈I} ⋃_{\mathcal H∈\mathcal B_x} { \bar γ_{x,\mathcal H}(s) : s ∉ \mathcal T_ev(γ_{x,\mathcal H}) },
  Reach^{G_1}_{\mathcal B}(I) = Reach^{flow}_{\mathcal B}(I) ∪ ⋃_{x∈I} ⋃_{\mathcal H∈\mathcal B_x} { γ^-(t), γ^+(t) : t ∈ \mathcal T_ev(γ_{x,\mathcal H}) }.
  La distinction G_0 / G_1 est ainsi préservée : à G_0, les états intermédiaires restent visibles (l. 463), et aucun support G_0 n'est défini par le volume II.

**V2 — Couverture par l'invariance d'admissibilité.** L'invariance énonce γ_{x_0,\mathcal H}(t,j) ∈ C pour tout (t,j) du domaine, x_0 ∈ C, \mathcal H ∈ \Madm_{x_0} (l. 92–94).

| État retenu à G_1 | Couverture |
|---|---|
| états de flot \bar γ(s), s ∉ \mathcal T_ev | [CONSTAT] valeurs de γ : couverts |
| bord droit γ^+(t) = \bar γ(t) | [CONSTAT] état post-cascade, valeur de γ : couvert |
| γ^-(0) := x_0 | [CONSTAT] x_0 ∈ I = C : couvert |
| bord gauche γ^-(t) = lim_{s↑t} \bar γ(s), t > 0 | [HYP] couvert si cette limite est une valeur de γ sur dom γ (intervalles de flot fermés à droite, continuité des phases de flot), ou si C est fermé. [CTRL] Le socle ne précise pas la forme de dom γ, et la fermeture de C n'y figure que parmi les **conditions suffisantes** (l. 95), « non confondues avec la propriété d'invariance elle-même » |

Conclusion : l'égalité Supp^{G_1}_{\M}(C) = C est couverte par le socle **sous la précision de la forme du domaine hybride** (ou de la fermeture de C). Le point est consigné comme réserve R-G0-20 ; aucune démonstration n'est engagée. Par ailleurs, la quantification « exécutions admissibles sous \mathcal B » se lit avec \mathcal B_x = \mathcal B ∩ \Madm_x, ce qui fait coïncider le domaine de l'union avec celui de l'invariance (\mathcal H ∈ \Madm_{x_0}).

**V3 — Ligne 300.**
- [CTRL] « Régime maximal » : I = C et \mathcal B = \M (l. 167, 231). La l. 300 se lit donc Supp_{\M}(C) = C.
- [CTRL] La l. 300 précède la section des granularités (l. 461). La seule définition du support est à G_1 (l. 489). La lecture cohérente est Supp^{G_1}_{\M}(C) = C ; aucun support G_0 n'est défini, et l'indépendance vis-à-vis de la granularité n'est pas affirmée.
- [CONSTAT] À la l. 300, l'égalité sert à justifier que, dans le régime maximal, les états considérés pour Rep^{max}(s) sont tous ceux de X_s ∩ C (l. 302–308) ; Rep_{I,\mathcal B}(s) retient « les états atteints » dans un régime restreint (l. 310). L'égalité Supp = C exprime ici I ⊆ Supp et la stabilité de C, non une accessibilité mutuelle.
- [CONSTAT] Ordre logique : la l. 300 précède la définition (l. 480–489). Les deux formes de S5, définition déplacée en amont ou renvoi explicite vers la section des granularités, sont compatibles avec le texte ; le choix relève de l'application.

### 18.3 Effets

- **Registre** (inchangé) : `II.EFF.REACH` et `II.EFF.SUPPORT` à reporter en G0.5e (définition existentielle, quantification sur \mathcal B_x, lecture de la l. 300).
- **Table** : sans objet (objets internes au volume II).
- **Catalogue** : `decision_G05` ajouté à COL-SUPP-01 ; N4 conservé comme diagnostic historique.
- **Réserves** : A-G02-02, résolution sémantique consignée ; R-G0-20 ouverte.
- **G0.5b** : S5 fournit la convention du volume II sur l'accessibilité et le support, à stabiliser avec les autres conventions internes (F3).

---

## 19. Clôture de G0.5a (28 novembre 2026)

### 19.1 Validations de l'auteur

- **S1 à S7** : arbitrages définitivement validés.
- **COL-DEPTH-01** : reclassement N2 → N3 définitivement validé. **COL-EQ-02** : maintien en N2.
- **A-G02-16** (ζ_min) : enregistrée dans le circuit de correction scientifique (`RESERVES.md`, catalogue SCI-03). L'infimum est retenu comme définition générale ; les énoncés respecteront les hypothèses exactes des résultats Lean, notamment la restriction ζ < 1 pour l'équivalence d'existence ; les résultats numériques ne sont pas modifiés sans vérification préalable.
- **R-G0-16 à R-G0-20** : maintenues ouvertes.
- **R-G0-21** (réserve documentaire) : références LaTeX non résolues signalées dans le volume I ; compilation propre et comparaison avec G0.0 en G0.7.

### 19.2 Compléments à S5

**Décisions.**
- La définition de Reach^{flow}_{\mathcal B}(I) par la trajectoire G_1, hors des temps d'événement, est validée (forme indicative du § 18.2). La quantification existentielle sur les états initiaux et les histoires admissibles est conservée.
- L'ouverture de R-G0-20 est validée. La fermeture de C n'est pas imposée au socle général.
- L'égalité **Supp^{G_1}_{\M}(C) = C reste conditionnelle** tant que l'admissibilité des bords gauches des cascades n'est pas établie.

**Recensement des énoncés dépendants** (volume II, lecture seule, sans démonstration).

Rep^{max}(s) est **défini directement** sur X_s ∩ C (l. 300–308 : « On pose directement »). Sa définition ne dépend donc pas logiquement de l'égalité. Celle-ci justifie l'**interprétation** de Rep^{max} comme répertoire des états atteints dans le régime maximal, c'est-à-dire l'identification de Rep^{max}(s) avec le répertoire relatif Rep_{C,\M}(s) de la l. 310, qui retient « les états atteints ».

| Énoncé | Lignes | Emploi | Dépendance à Supp^{G_1}_{\M}(C) = C |
|---|---|---|---|
| Égalité Supp = C et définition de Rep^{max} | 300–308 | justification du choix des états | **directe** : la phrase de la l. 300 est l'égalité conditionnelle |
| Répertoire relatif Rep_{I,\mathcal B}(s) | 310 | « états atteints » d'un régime restreint | définition par le support ; sa coïncidence avec Rep^{max} pour (I, \mathcal B) = (C, \M) dépend de l'égalité |
| Choix constitutif du régime maximal | 312 | motivation | interprétative |
| Condition C23^{pot} | 334–340 | Rep^{max}(s_k^{(1)}) ≠ Rep^{max}(s_k^{(2)}) | aucune logique (Rep^{max} défini sur X_s ∩ C) ; interprétative (« structures comportementalement distinctes ») |
| C23^{pot} ⇒ H^{s,ord,max} ⇒ H^{max} | 358–359 | implication | aucune (porte sur les mots et les lectures) |
| Renforcement C23^{act} | 362–370 | états « effectivement atteints » x_k^{(i)} | [CONSTAT] ces états sont des états post-cascade (bords droits γ^+), couverts directement par l'invariance ; pas de dépendance aux bords gauches |
| Crash-test « juxtaposition interne » | 593–595 | comparaison de répertoires | aucune logique |
| Proposition d’identifiabilité structurelle du noyau | 660–686 | R_x ∉ Rep^{max}(A') | aucune : la preuve porte sur x' ∈ X_{A'} ∩ C |
| Corollaire Rep^{max}(A) ≠ Rep^{max}(A') ; C23^{act} pour tout état post-cascade hors de D | 688–690 | conséquence | aucune (états post-cascade et ensemble X_A ∩ (C∖D)) |
| Questions ouvertes (C5, connexions) et état de travail | 1866, 1901, 1916 | mention des répertoires | interprétative |

[CONSTAT] Aucun énoncé démontré du volume II ne dépend logiquement de l'admissibilité des bords gauches. La dépendance porte sur **la phrase de la l. 300** et sur **l'identification de Rep^{max} avec le répertoire des états atteints** (l. 300, 310, 312). Si l'égalité restait conditionnelle, la formulation de la l. 300 devrait le signaler ; la définition de Rep^{max} et les résultats qui l'emploient resteraient inchangés. [HYP] Cette lecture est à confirmer par l'auteur lors de l'application.

### 19.3 Contrôles de clôture

Voir `STATUS.md` (contrôles G0.5a) : cohérence du journal, du catalogue, des réserves, des addenda et de STATUS ; tests et non-régression ; intégrité des références figées, du registre, de la table et des manuscrits ; dépôts connexes.
