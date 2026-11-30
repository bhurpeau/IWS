# G0.5c — Dossiers d'arbitrage des collisions intervolumes prioritaires

**Date :** 30 novembre 2026
**Statut :** dossiers préparés pour décision de l'auteur ; **C1 à C11 arbitrés le 30/11/2026** (§§ 14–24) ; contrôles de clôture effectués (§ 25) ; **G0.5c clôturée le 30/11/2026** (§ 26). Hors ces dossiers, **aucune décision n'est prise** ; aucune notation n'est retenue ; aucun manuscrit, registre, table, figure, compagnon ni dépôt connexe n'est modifié. Arrêt avant l'application des arbitrages et avant G0.5d.
**Référentiel :** conventions du volume II validées en G0.5b (B0–B9) ; plan § 1.1 (primauté notationnelle du volume II : « objets distincts, collision avec une notation réservée du volume II → adapter le volume I dans la portée de réservation » ; identifiants Lean conservés par défaut, raccord documenté ; toute dérogation motivée, sourcée et validée ; stabilité des annexes A, C, D = contrainte de conservation mathématique, non priorité notationnelle concurrente).
**Marqueurs :** [CTRL] contrôle effectué ; [CONSTAT] constat de lecture ; [HYP] hypothèse non vérifiée ; [IMPOSSIBLE] contrôle impossible ici.

---

## 0. Vue d'ensemble

### 0.1 Périmètre

Selon F3, G0.5c traite les collisions **N3** sous primauté notationnelle du volume II, les définitions du volume I restant inchangées. S'y ajoutent les volets renvoyés explicitement à G0.5c par les décisions antérieures :
- les huit collisions intervolumes N3 : COL-RHO-01, COL-PRES-01, COL-SIG-01, COL-OME-01, COL-VTH-01, COL-HIST-01, COL-DEPTH-01, COL-U-01 ;
- le volet notationnel et éditorial de COL-X-01 (N4 historique ; S1 : « volet notationnel et éditorial en G0.5c–d ») ;
- la relation X016 (\mathfrak B / \mathcal B ; dossier G0.5b, § 0.3) ;
- le réexamen de l'espace des traces T (B6) ;
- la notation de d_ρ, à décider « avec la famille ρ » (S3).

**Hors périmètre (G0.5d) :** collisions N2 et réexamen des N0–N1, y compris les volets intervolumes des collisions dont la composante interne a été arbitrée en G0.5b (COL-EPS-01, COL-D-01, COL-DELTA-01, COL-A-01, COL-S-02, COL-K-01, COL-R-01, etc.) ; symboles de l'application globale de réponse \mathcal R^{𝔅,ρ} et de \mathcal Y_ρ^{𝔅} (S4) ; θ trace / horloge (S2).

### 0.2 Dossiers

| Dossier | Objet | Collisions et relations | Niveau | Type |
|---|---|---|---|---|
| C1 | Résolution d'observation ρ (vol. I) contre lecture ρ_X (vol. II) ; famille indexée ; d_ρ | COL-RHO-01 ; X022–X024 ; lien COL-RHO-05 (B4) ; S3 | N3 | NOT |
| C2 | \mathfrak X : volet notationnel et éditorial | COL-X-01 ; X043, X044 ; S1 | N4 (diagnostic) | NOT, EDI |
| C3 | \mathfrak B (vol. I) et \mathcal B (vol. II) | X016 (ID candidate) | — | NOT |
| C4 | Terme « présentation » | COL-PRES-01 ; X042 (DIST) | N3 | TERM |
| C5 | Terme « historicité structurelle » | COL-HIST-01 ; X033, X034 (DIST) | N3 | TERM |
| C6 | Terme « profondeur » ; ℓ_{c,𝔅,ρ} | COL-DEPTH-01 ; X037 (DIST après S6), X036 | N3 | TERM, NOT |
| C7 | Σ réservé (coupe) contre frontières et régime du vol. I | COL-SIG-01 ; X076 (DIST) | N3 | NOT |
| C8 | Ω réservé (domaine paramétrique) contre espace des sondes et cartes de réponse | COL-OME-01 ; X077 (ANA) | N3 | NOT |
| C9 | ϑ réservé (paramètre caché) contre composante diagonale de la trace | COL-VTH-01 ; X075 (DIST) | N3 | NOT, Lean |
| C10 | u réservé (entrée) contre paramètre de sonde | COL-U-01 ; X020, X021 | N3 | NOT |
| C11 | Espace des traces T = (ℝ^d)^N | COL-T-01 (volet inter) ; X049, X061 | N1 | NOT (B6) |

### 0.3 Ordre de traitement proposé (dépendances)

1. **C1 (ρ)** d'abord : l'indice ρ porte toute la famille du volume I (\mathcal Y_ρ, τ_ρ, ω_ρ, ∼_{𝔅,ρ}, ℓ_{c,𝔅,ρ}, d_{c,𝔅,ρ}, d_ρ, Σ_{\mathcal P,ρ}, Ω_{\mathcal P,ρ}) ; C6, C7, C8 en héritent leur indice.
2. **C2 (\mathfrak X) puis C3 (\mathfrak B)** : cadre formel dont dépendent ρ (τ_ρ : \mathfrak X → \mathcal Y_ρ) et la terminologie de C4 (COL-X-01 dépend de COL-PRES-01).
3. **C4, C5, C6** (terminologie) : indépendants entre eux ; C4 après C2 ; C6 après C1 pour l'indice de ℓ_{c,𝔅,ρ}.
4. **C8 et C10 ensemble** (u ∈ Ω ⊂ ℝ^m, livre III) : renommer l'un sans l'autre laisserait une écriture mixte ; puis **C7** (Σ_{\mathcal P,ρ} partage avec Ω_{\mathcal P,ρ} l'indice et le contexte des annexes H–K).
5. **C9 (ϑ)** : indépendant, mais contraint par Lean.
6. **C11 (T)** en dernier : dépend de C9 (composantes de trace) et du volet intervolumes de COL-T-01.

### 0.4 Règles communes (rappel des décisions applicables)

- **B0** : stabiliser une notation ne valide rien scientifiquement ; une notation commune ne crée aucune identification d'objets ; correspondances candidates et réserves inchangées.
- **Aucune correspondance candidate n'est transformée en identité** pour faciliter l'harmonisation (X016, X020, X023, X024, X026, X028, X029, X077 restent candidates ou ANA).
- **Aucune nouvelle démonstration.** Aucune définition du volume I n'est modifiée sur le fond ; seules sont envisagées des qualifications ou des renommages.
- **Comptes** : inventaire G0.1 (`audits/G0/G0_01_inventory/occurrences_*.csv`) ; [CTRL] les sources n'ont pas changé depuis la référence (`git diff` vide sur `Volume_I`, `Volume_II`).

---

## C1 — Résolution d'observation ρ (volume I) et lecture ρ_X (volume II)

**Identifiants.** COL-RHO-01 (N3) ; objets `I.III.READING`, `I.G.TERMINAL_READING`, `I.G.PATH_READING`, `II.PRES.READOUT`, `II.PRES.INTERNAL_READOUT` ; dépendances COL-RHO-02, COL-RESP-01, COL-EQ-01 ; lien COL-RHO-05 (B4) ; S3 (d_ρ).

**Objets et définitions.**
- Volume I : ρ, « lecture (résolution d'observation) d'une sonde » (livre III l. 298–302) : un choix de protocole ; « Le symbole ρ ne décrit pas une variable interne du système » (livre III l. 302). τ_ρ : \mathfrak X → \mathcal Y_ρ et ω_ρ : Exec → \mathcal Y_ρ (annexe G l. 218–260) portent formellement le rôle d'application.
- Volume II : ρ_X = (π_s, ρ_int) : \X → \Sstruct × Y_int, application des états (l. 143) ; B4 : en indice de lecture, ρ abrège ρ_X (H_ρ, I1_ρ).

**Relations.** X022 (I.III.READING → II.PRES.READOUT) **ANA établie** ; X023 (τ_ρ → ρ_X) et X024 (ω_ρ → ρ_X) **ANA candidates** ; X026 (réponse) SPEC candidate, conditionnée par ce dossier.

**Décisions antérieures.** S3 : d_ρ distance déclarée sur \mathcal Y_ρ, locale à l'extinction approchée, distincte de d_{c,𝔅,ρ}, notation avec la famille ρ. S4 : symboles de \mathcal R^{𝔅,ρ} et \mathcal Y_ρ^{𝔅} en G0.5d. B4 : ρ en indice = ρ_X au volume II ; COL-RHO-01 non arbitrée, symbole de la résolution non préjugé.

**Occurrences et dépendances.** [CTRL]
- Volume I, ρ toutes positions : 455 ; en indice : 313 (annexe G 73, livre III 70, H 51, L 47, I 42, K 22, J 8) ; nu : 114.
- Parmi les ρ nus, ceux des annexes C (8), E (36), F (1) et du livre II (11) relèvent d'autres rôles (COL-RHO-02 à 04, G0.5d) : [CONSTAT] la résolution occupe le livre III, les annexes G–L et `main.tex`, soit au plus ≈ 395 occurrences.
- Volume II : 107 (ρ_X, ρ_int, indices B4, polaire B4) ; compagnons : 3 (sans rapport).
- [CONSTAT] **Collision d'indices directe** depuis B4 : au volume II, H_ρ, I1_ρ lisent ρ = ρ_X ; au volume I, \mathcal Y_ρ, ∼_{𝔅,ρ}, ℓ_{c,𝔅,ρ}, Ω_{\mathcal P,ρ} lisent ρ = résolution.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Conserver ρ au volume I ; qualification systématique (« résolution d'observation ρ ») et avertissement explicite de non-identification (livre III l. 298–302, annexe G l. 218, déclaration B4 du volume II) | aucune modification de symbole ; ≈ 3 sites | collision d'indices maintenue ; contraire à la règle § 1.1 (objets distincts, notation réservée du volume II) |
| B | Renommer la résolution du volume I et toute sa famille indexée (glyphe à choisir) | conforme au § 1.1 ; lève la collision d'indices | ≈ 395 occurrences, dont ≈ 313 indices ; livre III et annexes G–L |
| C | Revenir sur B4 : écrire ρ_X dans tous les indices du volume II | 19 sites au volume II | rouvre une décision validée ; ne lève pas la collision du glyphe de base |

**Disponibilité (option B).** [CTRL] Inventaire, volumes I, II et compagnons :

| Candidat | Vol. I | Vol. II | Compagnons | Observation |
|---|---|---|---|---|
| \varrho | 0 | 0 | 0 | libre, mais variante graphique de ρ : ne lève pas la proximité visuelle ; déconseillé |
| \mathfrak r | 0 | 0 | 0 | libre ; cohérent avec la famille fraktur du cadre observationnel (\mathfrak B, \mathfrak M, \mathfrak X) ; r est réservé au rang (V5.16) mais en police droite |
| \varpi | 0 | 0 | 0 | libre ; peu lisible, sans valeur mnémonique |
| \kappa, \lambda, \eta, \pi | 152 / 121 / 41 / 23 | — | — | pris |

Lean : [CTRL] ρ apparaît dans 6 fichiers `IWS/` (annexe C, analyse locale) comme paramètre sans rapport ; les annexes G–L ne sont pas formalisées : aucun identifiant touché.

**Conséquences.** Manuscrits : volume I seul (A : ≈ 3 sites ; B : ≈ 395). Figures : [CTRL] F-III.3 (`figure_separabilite_budgets.png`) porte \mathfrak B_1–\mathfrak B_3, b_H, s, u_1, sans ρ ; F-III.9 et F-III.10 portent Σ_P sans indice ρ ; les PDF n'ont pas de ρ : aucune figure touchée. Compagnons, Lean : aucun effet.

**Recommandation argumentée.** **B avec \mathfrak r**, sous réserve de l'avis de l'auteur sur la lisibilité. La règle § 1.1 s'applique directement (objets distincts, ANA seulement, notation du volume II dans une portée partagée), et B4 a rendu la collision d'indices effective. d_ρ (S3) suivrait le même renommage (d_{\mathfrak r}). A est l'alternative si le coût (≈ 395 sites) est jugé excessif ; elle exigerait une dérogation motivée.

**Décision attendue.** (NOT) A, B ou C ; si B, le glyphe.

---

## C2 — \mathfrak X : volet notationnel et éditorial

**Identifiants.** COL-X-01 (N4 historique) ; objets `I.G.REALIZATION_SPACE`, `I.III.REALIZATION_SPACE`, `II.HYB.STATE_SPACE`, `I.CORE.STATE_SPACE` ; dépendance COL-PRES-01.

**Objets et définitions.** \mathfrak X : « ensemble des états complets ou, plus généralement, des présentations de systèmes » (annexe G l. 46) ; « espace des réalisations du système » (livre III l. 132). \X (macro → \mathcal X) : espace des états complets d'un système hybride (volume II l. 75) ; le volume I emploie aussi \mathcal X pour l'état du noyau.

**Relations.** X043, X044 : **UNK** (indéterminées, E3).

**Décisions antérieures.** S1 : \mathfrak X est un domaine déclaré de réalisations soumises à comparaison observationnelle, non restreint aux états d'un système fixé ; aucune identification à \mathcal X ; N4 conservé comme diagnostic.

**Occurrences.** [CTRL] \mathfrak X : 32 (annexe G 14, livre III 10, annexe L 8) ; volume II : 0. Déclarations doubles à harmoniser : annexe G l. 46, 868 ; annexe L l. 22, 500 (COL-X-01).

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Conserver \mathfrak X ; aligner les quatre déclarations doubles sur la formulation S1 | aucun symbole nouveau ; applique S1 | 4 sites |
| B | Deux symboles selon le niveau (réalisations / états) | sépare les niveaux | contraire à S1 (généralité voulue) ; présume une partition non établie |
| C | Statu quo | — | déclarations doubles maintenues |

**Disponibilité.** Sans objet (A). [CONSTAT] \mathfrak X n'est pas réservé au volume II ; la collision est graphique (\mathfrak X / \mathcal X).

**Conséquences.** Volume I : 4 sites (A). Figures, compagnons, Lean : aucun.

**Recommandation.** **A.** Elle applique S1 sans créer d'objet ni d'identité.

**Décision attendue.** (NOT, EDI) A, B ou C.

---

## C3 — \mathfrak B (volume I) et \mathcal B (volume II)

**Identifiants.** X016 (ID **candidate**) ; objets `I.G.ADMISSIBLE_CLASS`, `II.EXP.REGIME` ; pas de collision au catalogue (glyphes distincts).

**Objets et définitions.** \mathfrak B ⊆ \mathfrak M : classe admissible d'histoires déclarée par le protocole (annexe G l. 119–178). \mathcal B ⊆ \M : composante du régime expérimental (I, \mathcal B) (volume II l. 163–167).

**Relations.** X016 : ID candidate, sous la condition que \mathfrak B soit exécutable dans le monoïde du volume II (conditions de la table).

**Décisions antérieures.** B0 (une notation commune ne crée aucune identification) ; S5 (Reach, Supp indexés par \mathcal B).

**Occurrences.** [CTRL] \mathfrak B : 195 au volume I (G 91, L 46, livre III 40, K 12) ; \mathcal B : 25 au volume II, 0 au volume I. Figure F-III.3 : \mathfrak B_1–\mathfrak B_3.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Conserver les deux glyphes ; documenter la correspondance candidate | respecte le statut candidat | deux écritures pour des objets peut-être identiques |
| B | Adopter \mathcal B au volume I (règle « même objet ») | une seule notation | **présume l'identité** (interdit tant que X016 est candidate) ; 195 sites et une figure |

**Recommandation.** **A.** La règle « même objet → symbole du volume II » ne s'applique qu'après établissement de l'identité. Même situation pour \mathfrak M / \M, à documenter de la même façon.

> *Correction (30/11/2026, § 16.2).* La dernière phrase est inexacte : la macro \M du volume II produit \mathfrak M ; le monoïde est déjà noté \mathfrak M dans les deux volumes (X013, ID établie). Texte d'origine conservé.

**Décision attendue.** (NOT) A ou B.

---

## C4 — Terme « présentation »

**Identifiants.** COL-PRES-01 (N3) ; objets `I.K.PRESENTATIONS`, `II.PRES.PRESENTATION`, `I.G.REALIZATION_SPACE`.

**Objets et définitions.** Volume I (annexe K l. 23–75) : découpage d'un mécanisme entre état et loi (présentation plastique (Ψ, \mathcal G_pl), à loi figée (Ψ ⊕ γ, \mathcal G_fig)) ; annexe L : présentations P, P′ ; annexe G l. 46 : « présentations de systèmes » (déclaration de \mathfrak X). Volume II (l. 136–146) : présentation IWS candidate \mathbf S = (S, ρ_X, (\Madm_x)).

**Relations.** X042 : **DIST établie**.

**Décisions antérieures.** S1 : présentations du volume I non assimilées à celles du volume II ; arbitrage terminologique en G0.5c. S4 : (P5) porte sur la lecture et non sur la factorisation état/loi.

**Occurrences.** [CTRL] « présentation » au volume I : 55 (annexe K 31, L 9, `main` 6, livre III 3, G 2, B, F, J, table des énoncés 1 chacun) ; volume II : 9. [HYP] Les occurrences des annexes B, F, J et une partie de `main` peuvent être des emplois courants, non techniques ; tri à faire avant application.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Qualifier le terme du volume I : « présentation état–loi » (annexes K, L ; livre III l. 2275) | conforme au § 1.1 ; garde le vocabulaire de l'auteur | ≈ 40 sites techniques |
| B | Renommer au volume I (« découpage état–loi ») | supprime l'homonymie | change la terminologie du théorème K |
| C | Qualifier au volume II (« présentation IWS ») | désignation déjà employée par le registre | contraire à la primauté |

**Disponibilité.** [CTRL] « état–loi » n'est pas employé comme qualificatif dans les deux volumes.

**Conséquences.** Volume I seul ; table des énoncés ; aucune figure, compagnon ni Lean.

**Recommandation.** **A**, avec la règle de B1 : désignation complète dans les définitions, les énoncés et les passages qui touchent les deux notions ; terme seul admis en portée locale non ambiguë (intérieur de l'annexe K).

**Décision attendue.** (TERM) A, B ou C ; qualificatif retenu.

---

## C5 — Terme « historicité structurelle »

**Identifiants.** COL-HIST-01 (N3) ; objets `I.CORE.STRUCTURAL_HISTORICITY`, `II.HIST.ORDINAL_HISTORICITY`, `II.HIST.CHRONOLOGICAL_HISTORICITY`.

**Objets et définitions.** Volume I (livre I l. 1361–1386) : non-commutativité des opérateurs de Kairos, \mathcal K_i(\mathcal K_j(x)) ≠ \mathcal K_j(\mathcal K_i(x)) ; « Cette propriété sera appelée historicité structurelle » (l. 1380). Volume II : H^{s,ord} (l. 259, « Historicité structurelle ordinale », constitutive via C23) et H_t^s (chronologique, l. 241–245).

**Relations.** X033, X034 : **DIST établies**.

**Décisions antérieures.** B9.1 : titre de la l. 571 qualifié (« … ordinale ») ; concept général du volume II inchangé.

**Occurrences.** [CTRL] Volume I : 1 occurrence de définition (livre I l. 1380) et la table des énoncés (l. 27 : « Historicité structurelle des Kairos ») ; étiquette `prop:t1-historicite-structurelle` (non modifiée par une décision terminologique). Volume II : 3.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Qualifier au volume I : « historicité structurelle des Kairos » (déjà employé par la table des énoncés) | 2 sites ; reprend un intitulé existant | garde le terme, que l'on peut lire comme une espèce du concept du volume II |
| B | Renommer au volume I : « non-commutativité des Kairos » | supprime l'homonymie ; désignation descriptive de la propriété | modifie la dénomination introduite par l'auteur (l. 1380) |

**Conséquences.** 2 sites au volume I ; étiquette LaTeX conservée ; aucune figure, compagnon ni Lean.

**Recommandation.** **B.** L'impact scientifique est fort (la proposition du livre I pourrait être lue comme établissant H^{s,ord}, propriété constitutive) et le coût est minimal. A est l'alternative si l'auteur tient au mot « historicité ».

**Décision attendue.** (TERM) A ou B.

---

## C6 — Terme « profondeur » ; ℓ_{c,𝔅,ρ}

**Identifiants.** COL-DEPTH-01 (N3 depuis la clôture de G0.5a) ; objets `I.L.SEPARABILITY_DEPTH`, `II.DEPTH.DEPTH_RANK`, `II.CONIC.BLOCK`.

**Objets et définitions.** Volume I (annexe L l. 70–96) : profondeur de séparabilité ℓ_{c,𝔅,ρ}(X,Y) = inf{c(\mathcal H) : \mathcal H ∈ Sep_{𝔅,ρ}(X,Y)}. Volume II (l. 318–320) : profondeur k, nombre de Kairos ; rang local r, 1 ≤ r ≤ k ; un seul emploi qualifié (« comportementale », l. 318).

**Relations.** X037 : DIST (S6 ; report en G0.5e) ; X036 : ANA (filtrations).

**Décisions antérieures.** S6 : deux profondeurs distinctes ; termes à favoriser « profondeur de séparabilité » et « profondeur événementielle / en nombre de Kairos » ; choix définitif en G0.5c ; R-G0-18. B9.2 : ℓ interne au volume II conservé.

**Occurrences.** [CTRL] « profondeur » : volume I 26 (annexe L 14, G 5, `main` 3, livre III 2, table des énoncés 2) ; volume II 58. ℓ : volume I 29 (L 22, G 6, livre III 1) ; volume II 18 (indice de coordonnées, bloc conique).

**Options.**

| Point | Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|---|
| Terme vol. II | T1 | « profondeur événementielle » à la définition (l. 318–320), à la place de « comportementale » | terme favorisé par S6 ; le mot « comportementale » reste réservé à l'équivalence (l. 1114) | 1 site de définition |
| | T2 | « profondeur en nombre de Kairos » | descriptif | plus long |
| | T3 | conserver « comportementale » | aucune modification | proche de « équivalence comportementale » ; non retenu par S6 |
| Terme vol. I | V1 | conserver « profondeur de séparabilité » (déjà employé) | aucune modification de la définition | — |
| Emploi | E1 | règle B1 : qualification dans les définitions, les énoncés et les passages qui touchent les deux notions ; « profondeur » seul en portée locale | cohérent avec B1 et S6 | sites non qualifiés à recenser (volume I : livre III l. 2382, annexe G l. 617, annexe L l. 18, 283, 294, 343, introduction l. 174, 176, 265) |
| Symbole | L1 | conserver ℓ_{c,𝔅,ρ} (toujours indicé) ; son indice ρ suit C1 | aucun nouveau symbole ; types distincts de ℓ_± | réservation locale de ℓ au volume II |

**Conséquences.** Volume II : 1 site (T1) ; volume I : ≈ 10 qualifications (E1). Figures : [CTRL] F-III.3 ne porte pas le mot « profondeur ». Lean : aucun.

**Recommandation.** **T1, V1, E1, L1.**

**Décision attendue.** (TERM, NOT) T1, T2 ou T3 ; E1 ; L1.

---

## C7 — Σ réservé (coupe) contre frontières et régime d'extinction (volume I)

**Identifiants.** COL-SIG-01 (N3) ; objets `II.OPAC.SECTION`, `I.H.EXTINCTION_REGIME`, `I.I.SLOW_APPROPRIATION_SET`, `I.J.CELL_RESPONSE`, `I.K.EXTENDED_RESPONSE`.

**Objets et définitions.** Volume II (l. 871–875) : coupe Σ ⊂ \mathcal O_y, réservée par V5.16. Volume I : Σ_ext = {p = χ = θ = 0}, régime d'extinction exacte (annexe H l. 103–140) ; Σ_{\mathcal P,ρ} = ∂_Z A_{\mathcal P,ρ}, frontière d'appropriation (annexe I l. 285–341) ; Σ = ∂_D A, Σ_C, Σ_K, pièces de frontière (annexe J l. 116–190) ; Σ^{(5)}, Σ^γ (annexe K l. 251–338).

**Relations.** X076 : **DIST établie**.

**Occurrences.** [CTRL] Volume I : 40 (J 21, I 9, H 6, K 4) ; par forme : Σ nu 14, Σ_{\mathcal P,ρ} 12 (dont ^{(5)} 2, ^γ 1), Σ_ext 6, Σ_C 4, Σ_K 3, Σ^{(5)} 1. Volume II : 28.

**Figures.** [CTRL] (lecture des images) F-III.9 (`figure_frontiere_reponse.png`, titre « frontière d'appropriation Σ_P ») et F-III.10 (`figure_raccord_frontiere.png`, « les nappes de Σ_P ») portent **Σ_P**. [IMPOSSIBLE] Sources des PNG non localisées dans le dépôt (R-G0-04) : une modification exigerait de régénérer les figures (G0.7).

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Conserver (dérogation motivée : indices discriminants) | aucune modification ; figures intactes | Σ nu (14, annexe J) heurte directement la réservation ; proximité de rôle (lieux où l'on localise les changements d'issue) |
| B | Frontières écrites par ∂ (∂_D A, ∂_Z A_{\mathcal P,ρ}) ; Σ_ext renommé | aucun nouveau symbole pour les frontières, écriture exacte de leur définition | Σ_C, Σ_K désignent des pièces de frontière, sans écriture en ∂ immédiate ; deux figures |
| C | Famille de frontières renommée en bloc (glyphe à choisir) ; Σ_ext renommé | une famille homogène ; conforme au § 1.1 | ≈ 40 sites ; deux figures |

**Disponibilité.** [CTRL]

| Candidat | Vol. I | Vol. II | Compagnons | Observation |
|---|---|---|---|---|
| \mathcal F (frontière) | 0 | 0 | 0 | libre ; voisin graphique de \mathscr F_w (volume II, 3 occurrences locales, autre police) |
| \mathcal Q | 0 | 0 | 0 | libre ; sans valeur mnémonique |
| ∂ | 19 | 9 | 16 | opérateur déjà employé pour ces frontières (définitions) |
| \Gamma, \Theta, \Lambda, \Xi | pris (Γ 87 ; Θ seuil ; Λ 13 ; Ξ chambre réservée) | | | |
| pour Σ_ext : \mathcal Z_ext | 1 | 0 | 0 | [CTRL] \mathcal Z est le codomaine de Z_{𝔅,ρ} : \mathfrak X → \mathcal Z (annexe G l. 773) : **à exclure** |
| pour Σ_ext : \mathcal Q_ext | 0 | 0 | 0 | libre, mais proposé ci-dessous pour les cartes de réponse (C8) : à ne pas cumuler |

**Conséquences.** Volume I : annexes H–K ; deux figures PNG (régénération en G0.7) ; compagnons : aucun ; Lean : [CTRL] Σ apparaît 3 fois dans un fichier `IWS/`, sans rapport (annexes H–K non formalisées).

**Recommandation.** **C avec \mathcal F** pour la famille des frontières (\mathcal F_{\mathcal P,ρ}, \mathcal F_C, \mathcal F_K, \mathcal F^{(5)}, \mathcal F^γ, et \mathcal F = ∂_D A), et un symbole à choisir par l'auteur pour Σ_ext (\mathcal Z exclu ; aucun candidat libre et mnémonique n'a été identifié : la conservation de Σ_ext par dérogation motivée, ou l'écriture explicite {p = χ = θ = 0}, restent possibles). Le régime d'extinction est un ensemble d'états, comme la coupe : la proximité de type justifie aussi son renommage. B est l'alternative la plus économe en symboles nouveaux.

**Décision attendue.** (NOT) A, B ou C ; glyphes.

---

## C8 et C10 — Ω et u réservés contre espace et paramètre de sonde ; cartes de réponse (traités ensemble)

**Identifiants.** COL-OME-01 (N3), COL-U-01 (N3) ; objets `II.OPAC.PARAM_DOMAIN`, `I.III.PROBE_FAMILY`, `I.H.RESPONSE_MAP`, `I.I.SLOW_RESPONSE_MAP`, `I.J.CELL_RESPONSE`, `I.K.EXTENDED_RESPONSE`, `II.KERNEL.INPUT_BOUND`, `I.CORE.INPUT`.

**Objets et définitions.**
- Volume II : Ω, domaine paramétrique semi-algébrique de la coupe (l. 871–875 ; réservé V5.16) ; u, entrée du noyau (réservé V5.16), u_max borne essentielle (l. 652–659).
- Volume I : u ∈ Ω ⊂ ℝ^m, famille paramétrée de sondes, \mathcal H_u, \mathfrak B_Ω (livre III l. 1654–1690) ; cartes de réponse Ω_{\mathcal P,ρ}, \widehat Ω_{\mathcal P,ρ}, \widehat Ω^{(5)}, Ω_ρ (annexes H–K) ; u entrée du noyau (livre I l. 455–460), conforme ; u_1, u_⊥ directions (annexe F).

**Relations.** X077 (espace des sondes → domaine paramétrique) **ANA candidate** ; X020 (entrée → famille d'histoires admissibles) GEN candidate ; X021 DER établie (u_max).

**Décisions antérieures.** S4 : « carte de réponse » désigne déjà Ω_{\mathcal P,ρ} et \widehat Ω ; l'application globale \mathcal R^{𝔅,ρ} en est distinguée (symbole en G0.5d).

**Occurrences.** [CTRL] Ω au volume I : 100 (livre III 28, nus ; H 36 dont Ω_{\mathcal P,ρ} 27 ; I 20 ; K 9 ; J 7 dont Ω_ρ 6) ; volume II 25 ; compagnons 4 (Ω local de la note de transmission). u au volume I : 105 (livre III 53, dont 51 nus ; livre I 11, conforme ; annexes A, B, C, F, K) ; volume II 21 ; compagnons 18.

**Figures.** [CTRL] F-III.3 porte u_1 (direction de l'annexe F, « contenu mnésique s (le long de u_1) ») : hors du paramètre de sonde ; non touchée si seul le paramètre de sonde est renommé. Aucune figure ne porte Ω.

**Options.**

| Point | Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|---|
| Sondes (u ∈ Ω) | S-A | Conserver (dérogation) | aucune modification | double collision réservée dans une seule écriture ; proximité de rôle forte (les sondes du noyau sont réalisées par des entrées u, X020) |
| | S-B | Renommer le couple (paramètre, espace) en bloc | conforme au § 1.1 ; lève les deux collisions | ≈ 80 sites (livre III) ; \mathcal H_u, \mathfrak B_Ω suivent |
| Cartes de réponse | R-A | Conserver Ω_{\mathcal P,ρ} (dérogation) | aucune modification | collision avec la réservation |
| | R-B | Renommer la famille des cartes de réponse (glyphe à choisir) | conforme au § 1.1 | ≈ 70 sites (annexes H–K) |

**Disponibilité.** [CTRL]

| Candidat | Vol. I | Vol. II | Compagnons | Observation |
|---|---|---|---|---|
| (\mathfrak u, \mathfrak U) | 0 / 0 | 0 / 0 | 0 / 0 | libres ; cohérents avec la famille fraktur du cadre (\mathfrak B_{\mathfrak U}) ; \mathfrak u peu lisible |
| (\mathsf u, \mathsf U) | 0 / 0 | 0 / 0 | 0 / 0 | libres ; proches de u, U (police seule) |
| \upsilon, \Upsilon | 0 / 0 | 6 / 0 | 0 / 0 | υ_cone au volume II (l. 1689–1768) : déconseillé |
| \mathcal U | 0 | 24 | 0 | familles de protocoles \mathcal U_4, \mathcal U_5 au volume II : **proximité conceptuelle**, à exclure |
| cartes : \mathcal Q | 0 | 0 | 0 | libre ; sans valeur mnémonique |
| cartes : \mathfrak R | 0 | 0 | 0 | libre ; voisin de \mathcal R (réponse, 120) et de \mathcal R^{𝔅,ρ} (S4) : proximité de rôle |
| Π, Ξ, \mathcal P, w, p, a | pris | | | Ξ réservé (chambre) ; \mathcal P protocole ; w chemin visible (volume II) |

**Conséquences.** Volume I : livre III (sondes), annexes H–K (cartes) ; figures : aucune pour Ω ; compagnons, Lean : [CTRL] Ω apparaît dans un fichier `IWS/` (`OmegaSet`, annexe C, ensemble de sous-niveau sans rapport) : aucun effet.

**Recommandation.** **S-B avec (\mathfrak u, \mathfrak U)**, ou (\mathsf u, \mathsf U) si l'auteur privilégie la lisibilité ; **R-B avec \mathcal Q**. Le cas des sondes est le plus sensible (« \mathcal R_{\mathcal H_0}(u) peut être lu comme réponse à une entrée ») ; les cartes de réponse relèvent de la seule réservation.

**Décision attendue.** (NOT) S-A ou S-B ; R-A ou R-B ; glyphes.

---

## C9 — ϑ réservé (paramètre caché) contre composante diagonale de la trace (annexe C)

**Identifiants.** COL-VTH-01 (N3) ; objets `II.OPAC.HIDDEN_PARAMETER`, `C.CERT.SECTION_PARAMETER`, `I.C.INTERNAL_DIAGONAL`, `I.C.SCALAR_DIAGONAL_REDUCTION`.

**Objets et définitions.** Volume II : paramètre caché ϑ ∈ Ω d'une coupe (l. 871–875), réservé V5.16 ; compagnons : q = (ϑ, ε), préservé par B5. Annexe C (l. 61–97) : diagonale interne \mathcal D = {h = (x,x), v = (y,y), θ = (ϑ,ϑ)} ; ϑ composante commune de la trace.

**Relations.** X075 : **DIST établie** ; proximité conceptuelle forte (deux coordonnées de trace).

**Occurrences.** [CTRL] Annexe C : 40 ; volume II : 27 ; compagnons : 7. **Lean** : ϑ dans **11 fichiers** `IWS/AnnexC` et `IWS/AnnexD` (456 occurrences) ; README de iws-lean (correspondances, l. 188, 206).

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Dérogation motivée : ϑ conservé à l'annexe C | manuscrit et Lean restent alignés | contraire au § 1.1 ; la stabilité de l'annexe C n'est pas, selon le plan, une priorité notationnelle concurrente |
| B | Renommer la composante diagonale dans l'annexe C ; Lean inchangé ; raccord documenté (README) | conforme au § 1.1 et à la règle Lean | divergence manuscrit / Lean sur 456 occurrences, à documenter |
| C | Renommer le paramètre caché du volume II | — | contraire à B0 et B5 (compagnons) ; exclu |

**Disponibilité (B).** [CTRL] θ_D (θ indicé par la diagonale \mathcal D) : 0 occurrence dans les trois corpus ; les indices de θ au volume I sont ∞, 0, *, n, ign, d, res, init, 1, (g,T). Écriture type : θ = (θ_D, θ_D).

**Conséquences.** Volume I : annexe C (40 sites) ; [HYP] l'annexe D peut citer la composante diagonale (Lean AnnexD l'emploie ; l'inventaire ne compte ϑ que dans l'annexe C) ; Lean : identifiants conservés, README à compléter (G0.7) ; figures : aucune.

**Recommandation.** **B avec θ_D**, conformément au plan (§ 1.1 : identifiant Lean conservé par défaut et raccord documenté). A ne se justifie que si l'auteur juge l'alignement manuscrit–Lean prioritaire ; ce serait alors une dérogation explicitement motivée.

**Décision attendue.** (NOT) A ou B ; glyphe.

---

## C11 — Espace des traces T (réexamen demandé par B6)

**Identifiants.** COL-T-01 (N1 ; volet intervolumes) ; objets `II.KERNEL.ADMISSIBLE_READINGS`, `I.CORE.TRACE` ; X049 (τ : ID établie), X061 (C ≃ Y_adm × T : DER établie).

**Objets et définitions.** Volume II (l. 1775–1777, remarque « Variation du présent observable ») : à N fixé et dans le noyau particulier, C ≃ Y_adm × T avec T = (ℝ^d)^N, et y ↦ \mathcal P_k(T; y). Volume I : **aucun espace des traces nommé** [CTRL] ; τ_i ∈ ℝ^d (livre I l. 127–140) ; H, V, τ ∈ ℝ^{N×d} (annexe A l. 39).

**Relations.** X049 : même trace (ID établie). X061 : construction DER (la contrainte P_i ≤ Θ ne dépend pas de la trace). [CONSTAT] (ℝ^d)^N et ℝ^{N×d} sont deux présentations d'ensembles canoniquement en bijection ; B6 interdit de présumer l'identité des « espaces de traces » des deux volumes avant vérification de leurs définitions et domaines : le volume I ne définit pas d'espace des traces comme objet, il n'y a donc **pas d'objet à identifier**.

**Décisions antérieures.** B6 : T = (ℝ^d)^N notation cible actuelle ; aucune propriété géométrique nouvelle ; aucune généralisation de la décomposition du noyau à la classe IWS.

**Occurrences.** [CTRL] T comme espace des traces : 3 au volume II. T nu au volume I : 108 (durée, horizon : annexe D 29, livre I 21, annexe A 21, livre II 16…) ; figure `figure_duree_appropriation.pdf` : [CTRL] « durée critique T*(g) ». Lean : `T*` de `minExposure` (1 fichier, 6 occurrences), horizon T de l'annexe A.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Conserver T (volume II), local à une remarque ; documenter l'absence d'espace des traces nommé au volume I | aucune modification ; aucune identité présumée | T reste partagé avec la durée et l'horizon du volume I (rôles locaux, N1) |
| B | Renommer l'espace des traces au volume II (glyphe à choisir) | lève l'homonymie avec la durée du volume I | modifie une convention cible validée en B6 ; 3 sites |
| C | Introduire un symbole d'espace des traces au volume I | — | aucun besoin établi ; crée un objet nouveau ; écarté |

**Disponibilité (B).** [CTRL] \mathsf T, \mathscr T : libres ; \mathbb T : libre mais usuellement le tore (le volume II emploie S^1 × S^1, l. 1245) : déconseillé ; \mathcal T : pris (\mathcal T_ev, volume II).

**Recommandation.** **A.** La collision porte sur des rôles locaux (durée, horizon) et non sur deux espaces de traces ; il n'existe pas d'objet du volume I avec lequel aligner T. À réexaminer seulement si une rédaction future introduit un espace des traces au volume I.

**Décision attendue.** (NOT) A ou B.

---

## 12. Synthèse

| Dossier | Recommandation | Volume I (ordre de grandeur) | Volume II | Figures | Lean |
|---|---|---|---|---|---|
| C1 | B, \mathfrak r (alternative A) | ≈ 395 | 0 | aucune | aucun |
| C2 | A | 4 | 0 | aucune | aucun |
| C3 | A | 0 (documentation) | 0 | aucune | aucun |
| C4 | A, « présentation état–loi » | ≈ 40 | 0 | aucune | aucun |
| C5 | B, « non-commutativité des Kairos » (alternative A) | 2 | 0 | aucune | aucun |
| C6 | T1, V1, E1, L1 | ≈ 10 | 1 | aucune | aucun |
| C7 | C, \mathcal F ; Σ_ext à choisir, \mathcal Z exclu (alternative B) | ≈ 40 | 0 | F-III.9, F-III.10 (régénération) | aucun |
| C8 + C10 | S-B (\mathfrak u, \mathfrak U), R-B (\mathcal Q) | ≈ 150 | 0 | aucune | aucun |
| C9 | B, θ_D (alternative A) | 40 | 0 | aucune | README (raccord) |
| C11 | A | 0 | 0 | aucune | aucun |

## 13. Contrôles

| Contrôle | Résultat |
|---|---|
| Sources | [CTRL] manuscrits, figures, compagnons inchangés ; dépôts connexes propres |
| Registre, table, catalogue | [CTRL] non modifiés par G0.5c |
| Relations | [CTRL] aucune correspondance candidate ou indéterminée n'est requalifiée ; recommandations fondées sur les statuts actuels |
| Figures | [CTRL] PDF : texte extrait ; PNG : images lues (F-III.3, F-III.9, F-III.10) ; [IMPOSSIBLE] sources des PNG non localisées (R-G0-04) |
| Décisions | aucune prise ; aucune notation retenue ; aucune démonstration engagée |

G0.5c s'arrête ici, avant toute décision définitive, avant l'application des arbitrages et avant G0.5d.

---

## 14. Addendum — décision C1 (30 novembre 2026)

### 14.1 Décision de l'auteur

**Option B : la résolution d'observation du volume I est notée \mathfrak r.**
- \mathfrak r (résolution, volume I), ρ_X (lecture complète, volume II), ρ_int (composante interne), ρ en indice au volume II (abréviation de ρ_X, B4) : objets distincts.
- Définition et portée inchangées ; aucune structure numérique, métrique, topologique ou ordonnée attribuée par la notation ; raffinements déclarés préservés.
- Propagation à toute la famille dépendante (espaces de lecture, lectures terminales et de chemin, réponses, équivalences et quotients, séparateurs, filtrations par budget, profondeurs de séparabilité, résumés, distances et pseudo-ultramétriques, cartes et frontières de réponse) ; d_{\mathfrak r} (S3), distincte de d_{c,\mathfrak B,\mathfrak r} ; indice \mathfrak r pour l'application globale de S4, symbole principal et codomaine en G0.5d.
- Aucun remplacement global de ρ ; X022, X023, X024, X026 inchangées ; C6, C7, C8, C10 héritent de l'indice sans que leurs autres propositions soient validées ; macro sémantique en G0.6 ; N3 historique conservé.

### 14.2 Réconciliation des occurrences (lecture seule)

- [CTRL] **395 occurrences** de ρ rattachées à la résolution, toutes dans `main.tex`, le livre III et les annexes G–L, exactement couvertes par les trois sélecteurs de COL-RHO-01 (G0.4, `collision_occurrences.csv`) :

| Position | `main` | livre III | G | H | I | J | K | L | Total |
|---|---|---|---|---|---|---|---|---|---|
| hors indice (sélecteur 0) | 1 | 17 | 36 | 4 | 4 | 1 | 7 | 11 | 81 |
| en indice (sélecteur 1) | — | 70 | 73 | 51 | 42 | 8 | 22 | 47 | 313 |
| indice imbriqué (sélecteur 2) | — | — | — | 1 | — | — | — | — | 1 |

- [CTRL] **Hors indice** : les 81 occurrences désignent toutes la résolution, y compris les résolutions raffinées ρ_1, ρ_2, ρ_3 (annexe G l. 281–287, 633–721 ; annexe L l. 313, 332 : 23 occurrences indicées par un entier) et les **tables de notation** (annexe G l. 900–911 ; annexe H l. 839 ; annexe L l. 502).
- [CTRL] **En indice** : porteurs relevés : \mathcal R_X^ρ et ses variantes (réponses individuelles, ≈ 90), Ω_{\mathcal P,ρ}, \widehat Ω_{\mathcal P,ρ}, \widehat Ω^{(5)}_{\mathcal P,ρ}, \widehat Ω_ρ, Ω_{80,ρ}, \mathcal G_{Ω,ρ} (cartes de réponse), A_{\mathcal P,ρ}, A^{(5)}, A^{ext} (ensembles d'appropriation), Σ_{\mathcal P,ρ}, Σ^{(5)} (frontières), Acc_{𝔅,ρ}, Sep_{𝔅,ρ}, C_{𝔅,ρ}, Z_{𝔅,ρ}, ∼_{𝔅,ρ}, ∼_{𝔐,ρ}, [X]_{𝔅,ρ} (équivalences, quotients, séparateurs, résumés), ℓ_{c,𝔅,ρ}, d_{c,𝔅,ρ}, d_ρ, \mathcal Y_ρ, \mathcal Y_{ρ_1}, \mathcal Y_{ρ_2}, τ_ρ, ω_ρ, ω_ρ^{fin}, \mathcal R^{𝔅,ρ}. Toutes dépendent de la résolution ; 45 occurrences sans porteur identifié par l'inventaire ont été lues : ce sont des indices de ∼_{𝔅,ρ}, ∼_{𝔐,ρ}, ∼_{𝔅_i,ρ_i} et [X]_{𝔅,ρ}.
- [CTRL] **Indice imbriqué** : A_{\mathcal P,ρ} dans \mathbf 1_{A_{\mathcal P,ρ}} (annexe H l. 286).
- [CTRL] **Hors périmètre** : les 60 autres occurrences de ρ au volume I relèvent d'autres rôles et ne sont pas touchées : coefficient de réouverture R1 (livre II l. 889–983 ; annexe E l. 55–475, 1554 ; annexe F l. 158), mode modal (annexe C l. 1844–1888), rayon spectral ρ_sp (annexe E l. 1238–1248 ; annexe F l. 479). Aucune occurrence de la résolution hors des fichiers sélectionnés ; `TABLE_ENONCES.tex` ne contient pas ρ.
- [CONSTAT] **Déclarations textuelles** : le volume I nomme la résolution « résolution d'observation » (annexes G, H, I, J, K) et « résolution de lecture » (`main` l. 170 ; annexe L l. 24, 502) ; le livre III emploie « lecture » (l. 298–302). C1 ne porte que sur le symbole ; l'uniformisation éventuelle de la désignation n'a pas été décidée et n'est pas appliquée.
- [CTRL] Figures : aucune ne porte ρ (F-III.3, F-III.9, F-III.10 lus ; PDF extraits). Lean : aucun identifiant touché (annexes G–L non formalisées). Compagnons : aucune occurrence de la résolution.

### 14.3 Effets

- **Catalogue** : COL-RHO-01 (arbitrée, N3 historique), COL-RHO-07 (d_{\mathfrak r}), COL-RHO-08 (indice \mathfrak r) annotées.
- **Registre, table, manuscrits, figures, compagnons, Lean** : inchangés ; reports en G0.5e ; macro en G0.6 ; application en G0.7.

---

## 15. Addendum — décision C2 et complément C1 (30 novembre 2026)

### 15.1 Décision de l'auteur

**Option A.** \mathfrak X conservé (« domaine déclaré de réalisations soumises à comparaison observationnelle », désignation de référence) ; \mathcal X conservé (espace des états complets du système considéré). Généralité S1 intégralement préservée ; la comparaison des états d'un système fixé est un cas particulier, sous les conditions d'exécutabilité et de comparabilité applicables.
- **Éditorial** : aligner les quatre déclarations doubles, définition de référence en annexe G, rappels ou renvois ailleurs ; vérifier la portée du livre III l. 132 et ne la modifier qu'en cas de restriction générale incompatible avec S1 ; préserver les spécialisations locales légitimes.
- **Scientifique** : pas d'identification globale de \mathfrak X et \mathcal X ; X043, X044 UNK ; X010, X011, X026 conditionnelles ; ni structure fibrée, ni projection canonique, ni partition, ni union disjointe ; hypothèses locales non généralisées ; C4 non anticipé ; structure générale du domaine : question de recherche ouverte.
- **Intégration** : macro sémantique dédiée en G0.6 ; N4 historique ; résolution notationnelle et éditoriale consignée distinctement de S1.
- **Complément C1** : « résolution d'observation », désignation de référence de \mathfrak r ; déclarations formelles et tables harmonisées sans remplacement lexical systématique ; résolution distinguée des applications de lecture.

### 15.2 Vérifications (lecture seule)

**Déclarations de \mathfrak X.**

| Site | Texte actuel | Nature | Proposition indicative (non appliquée) |
|---|---|---|---|
| annexe G l. 46–47 | « l'ensemble des états complets ou, plus généralement, des présentations de systèmes admises dans le Tome III » | définition | **référence** : « Soit \mathfrak X le domaine déclaré de réalisations soumises à comparaison observationnelle. La comparaison des états complets d'un système fixé en est un cas particulier, sous les conditions d'exécutabilité et de comparabilité applicables. » (mention des présentations suspendue à C4) |
| annexe G l. 868 (table) | « Ensemble des états complets ou des présentations de systèmes » | table de notation | « Domaine déclaré de réalisations soumises à comparaison observationnelle (définition, début de l'annexe). » |
| annexe L l. 22 | « un ensemble de systèmes ou de conditions initiales \mathfrak X » | déclaration de cadre | « un domaine déclaré de réalisations \mathfrak X (annexe G), par exemple des systèmes ou des conditions initiales » : la spécialisation locale est conservée comme illustration |
| annexe L l. 500 (table) | « systèmes ou conditions initiales comparés » | table de notation | « réalisations comparées (domaine déclaré, annexe G) » |
| livre III l. 132 | « l'espace dans lequel est représentée la réalisation du système » | description | **non modifiée** |

- [CTRL] **Livre III l. 132** : la formulation est descriptive ; « du système » s'y lit génériquement, et la revue S1 (`G0_05_arbitrages/S1_mathfrak_X_review.csv`) classe l. 130–132 « conforme S1 : domaine déclaré de réalisations ». Aucune restriction générale incompatible avec S1 : la condition de modification posée par l'auteur n'est pas remplie. [CONSTAT] Le typage Φ_e : \mathfrak X → \mathfrak X (l. 130) déclare localement H-STAB et suppose H-EXEC (explicite à l'annexe G l. 128) : hypothèses locales, non propriétés du domaine.
- [CTRL] **Spécialisations locales** : la revue S1 recense 32 occurrences (18 réalisations, 12 indéterminées héritant des déclarations doubles, 2 de type état : annexe G l. 228, livre III l. 1001) ; les deux occurrences de type état sont des spécialisations légitimes, conservées.
- [CONSTAT] L'alignement ne crée aucun objet ni aucune identité ; la désignation de référence ne mentionne ni présentations (C4) ni états du volume II.

**Déclarations de la résolution (complément C1).**

| Site | Texte actuel | Nature | Harmonisation |
|---|---|---|---|
| livre III l. 300 | « ρ désignera donc une \emph{lecture}, ou de manière équivalente une résolution d'observation » | définition | **à harmoniser** : la définition identifie « lecture » et résolution, alors que l'annexe G distingue la résolution (l. 220) des lectures terminale et de chemin τ, ω |
| annexe G l. 220 | « Une résolution ρ associe à une exécution une observation » | définition | conforme |
| annexe G l. 900, 904 (table) | « Résolution d'observation » ; ω_ρ : « Lecture d'une exécution à la résolution ρ » | table | conforme ; modèle de la distinction |
| annexe L l. 24 | « une résolution de lecture ρ » | déclaration de cadre | **à harmoniser** (« résolution d'observation ») |
| annexe L l. 502 (table) | « résolution de lecture » | table | **à harmoniser** |
| annexe H l. 839 (table) ; annexe I l. 553–556 (table) | « carte de réponse … à la résolution ρ » ; entrées indexées par ρ sans désignation de la résolution | tables | conformes |
| `main.tex` l. 170 | « une résolution de lecture (ρ) » | introduction, non formelle | hors du périmètre (pas de remplacement lexical systématique) ; à signaler en G0.7 |
| livre III l. 335, 356, 383, 1385, 1740 | « la lecture ρ » dans des énoncés et définitions | emplois | non modifiés par la règle ; [CONSTAT] l. 356 (équivalence en réponse) et l. 1385 (Acc) sont des définitions : leur libellé suivra la définition de la l. 300 si l'auteur le souhaite en G0.7 |

### 15.3 Effets

- **Catalogue** : COL-X-01 (résolution notationnelle et éditoriale, N4 historique) ; COL-RHO-01 (complément C1) annotées.
- **Registre, table, manuscrits, figures, compagnons, Lean** : inchangés ; reports en G0.5e ; macros en G0.6 ; application en G0.7.

---

## 16. Addendum — décision C3 et compléments (30 novembre 2026)

### 16.1 Décision de l'auteur

**Option A.** \mathfrak B (classe d'histoires du cadre observationnel, volume I) et \mathcal B (classe d'histoires du régime expérimental, volume II) conservés ; correspondance candidate documentée sans harmonisation.
- X016 maintenue ID candidate avec ses conditions ; deux symboles ne valent ni déclaration de non-identité, ni préjugé sur une identité ultérieure, ni modification des domaines d'exécutabilité ; S1, S5, C2 préservées.
- Monoïdes : notations conservées ; correspondance selon son statut propre, indépendamment de X016 ; aucune déduction de l'identité des classes à partir de celle des monoïdes ; aucune relation créée ni requalifiée.
- 195 occurrences de \mathfrak B et figure F-III.3 préservées ; Reach, Supp préservés ; indices C1 applicables ; aucun renommage supplémentaire ; précisions au registre en G0.5e.
- **Compléments** : C2, l. 132 du livre III et spécialisations locales conservées (validé) ; C1, définitions du livre III l. 356 et 1385 incluses dans le contrôle éditorial de G0.7.

### 16.2 Vérifications (lecture seule)

- [CTRL] **Monoïdes** : la macro \M du volume II (l. 39) produit \mathfrak M, et \Madm produit \mathfrak M^{adm} (l. 40). Le monoïde des histoires est donc **déjà noté \mathfrak M dans les deux volumes** (26 occurrences au volume I, annexe G 24 et livre III 2 ; 49 au volume II). Statuts dans la table : X013 (I.G.HISTORY_MONOID → II.HIST.MONOID) **ID établie**, pour un système donné, le volume II indexant \M_S par le système ; X014 (histoires du livre III → monoïde) ID candidate, correspondance élément ↔ ensemble ambiant ; X015 (épisodes → monoïde) DER candidate. La conservation décidée est conforme à X013 et à la règle « même objet » du § 1.1 : il n'y a pas de dérogation. La phrase du dossier C3 sur « \mathfrak M / \M » est corrigée.
- [CTRL] **Classes** : \mathfrak B, 195 occurrences au volume I (annexe G 91, L 46, livre III 40, K 12, `main` 2, H 2, I 2), aucune au volume II ; \mathcal B, 25 occurrences au volume II, aucune au volume I : glyphes disjoints entre volumes.
- [CTRL] **Relations voisines inchangées** : X017 (classe → famille (\Madm_x), GEN candidate), X018 (continuations, GEN candidate), X020 (entrées → \Madm_x, GEN candidate).
- [CONSTAT] \mathcal M au volume I (12 occurrences, annexes E, F, I) désigne d'autres objets (matrices de monodromie, etc.) : sans rapport avec le monoïde ; hors périmètre.

### 16.3 Effets

- **Catalogue, table, registre, manuscrits, figures** : inchangés ; précisions documentaires en G0.5e ; contrôle éditorial des l. 356 et 1385 du livre III en G0.7.

---

## 17. Addendum — décision C4 (30 novembre 2026)

### 17.1 Décision de l'auteur

**Option A, avec la règle de qualification locale de B1.** « Présentation état–loi » est la désignation technique de référence de la notion du volume I ; la notion et la notation du volume II sont conservées ; « présentation plastique » et « présentation à loi figée » sont préservées. Désignation qualifiée dans les définitions, énoncés, titres de résultats, tables de notation et des énoncés, et passages à deux notions ; terme seul en portée locale identifiée ; pas d'alourdissement des désignations déjà discriminantes ; « équivalence de présentations état–loi » pour le théorème K hors de sa portée. X042 DIST ; aucune assimilation ni déduction ; S1, S4, C2, R-G0-17 préservées. Identifiants LaTeX et démonstrations préservés ; N3 historique ; registre en G0.5e ; application en G0.7.

### 17.2 Classement des occurrences (lecture seule)

[CTRL] Les 55 occurrences recensées au dossier C4 comprennent **7 faux positifs** (« représentation » : annexe L l. 215, 303 ; `main` l. 152, 170, 174, 176, 247). Restent **48 emplois** du terme :

| Catégorie | Nombre | Sites |
|---|---|---|
| Usage courant (exposé, arrondi) | 2 | annexe B l. 939 (« cette présentation était trop rapide ») ; annexe F l. 123 (« arrondi de présentation ») |
| Technique, état–loi, **à qualifier** (titres, énoncés, tables, hors portée de K) | 13 | annexe K l. 4 (résumé), 23 (titre de section), 69 (encadré « Convention de présentation »), 163 (titre de section), 167 (titre du théorème), 459, 461 (liste des résultats) ; `TABLE_ENONCES` l. 77 ; `main` l. 316 (titre de chapitre) ; annexe L l. 7, 363 (corollaire : « les deux présentations du Théorème K »), 484 (tableau) ; annexe J l. 474 (annonce de l'annexe K) |
| Technique, état–loi, **déjà discriminant** (conservé) | 7 | annexe K l. 26, 48 (« Présentation plastique », « Présentation à loi figée ») ; l. 168, 172 (énoncé du théorème : présentation plastique, à état augmenté et loi figée) ; l. 302 (« sous présentation plastique ») ; livre III l. 2275 (deux occurrences : « présentation à loi plastique », « à loi figée ») |
| Technique, état–loi, **portée locale identifiée** (conservé) | 19 | corps de l'annexe K : l. 19 (deux), 20 (deux), 29, 39, 92, 96, 122, 126, 142, 195, 210, 335, 345, 356, 425, 453, 483 |
| **Sens général**, non restreint à l'état–loi (point ouvert) | 5 | livre III l. 50 (« distinguer les propriétés du comportement de celles de sa présentation ») ; annexe L l. 345 (titre « Invariance sous changement de présentation »), 348 (« deux présentations P et P′ » à réponses égales), 361 (« toute équivalence de présentation qui conserve les cartes de réponse »), 518 (« tout changement de présentation qui conserve les exécutions, notamment sous l'équivalence plastique ») |
| Déclarations de \mathfrak X (sens non déterminé) | 2 | annexe G l. 47, 869 (« présentations de systèmes ») |

Total : 2 + 13 + 7 + 19 + 5 + 2 = 48.

- [CONSTAT] **Sens général (annexe L, livre III l. 50).** L'annexe L énonce l'invariance pour **tout** changement de présentation conservant les réponses ou les exécutions ; l'équivalence de l'annexe K n'en est qu'un cas (« notamment », l. 518 ; « en particulier », l. 363). Qualifier ces sites par « état–loi » **restreindrait** la portée des énoncés. Ce point n'est pas tranché par C4 : l'auteur peut y conserver le terme seul, avec identification locale explicite (« présentation d'un système » au sens de l'annexe L), ou choisir une autre désignation. Il relève d'un arbitrage terminologique, sans incidence sur les démonstrations.
- [CONSTAT] **Cohérence avec C2.** Les déclarations de \mathfrak X de l'annexe G (l. 47, 869) mentionnent des « présentations de systèmes ». La définition de référence proposée en C2 (§ 15.2) ne les mentionne pas, et sa généralité les couvre. Si l'auteur souhaite conserver la mention, son sens (présentations état–loi comparées comme réalisations, ainsi en annexe L l. 363, ou sens général de l'annexe L) devra être fixé ; [HYP] le sens général est le plus probable. Aucune incohérence avec C2.
- [CTRL] **Identifiants LaTeX préservés** : `thm:K-equivalence-plasticite`, `lem:K-identite-executions`, `annexe-L-invariance`, `cor:L-invariance-rebapteme` (posés par `\resultstep`, annexe K l. 128, 166 ; annexe L l. 359), `annexe-equivalence-presentation-plasticite` (`main` l. 316).
- **Propositions indicatives (non appliquées)** : titres « Théorème d'équivalence de présentations état–loi » (K l. 163) et « Équivalence de présentations état–loi de la plasticité » (K l. 167, `TABLE_ENONCES` l. 77, `main` l. 316) ; encadré « Convention de présentation état–loi » (K l. 69) ; annexe L l. 7 « l'équivalence de présentations état–loi » ; l. 363 « les deux présentations état–loi du Théorème K ».

### 17.3 Effets

- **Catalogue** : COL-PRES-01 annotée (N3 historique).
- **Registre, table, manuscrits, figures, compagnons, Lean** : inchangés ; registre en G0.5e ; application en G0.7. Point ouvert : sens général de l'annexe L et du livre III l. 50.

---

## 18. Addendum — complément C4 : sens général de « présentation » (30 novembre 2026)

### 18.1 Décision de l'auteur

Sens général conservé, sans restriction à la présentation état–loi. Trois usages distingués : **présentation d'un système** (sens général, annexe L notamment) ; **présentation état–loi** (construction particulière de l'annexe K) ; **présentation formelle du volume II**. Les cinq emplois généraux sont conservés (annexe L l. 345, 348, 361, 518 ; livre III l. 50), avec précision locale si nécessaire et sans nouvelle définition constitutive ; la généralité des énoncés d'invariance est préservée et non assimilée au cas de l'annexe K. Déclarations de \mathfrak X (annexe G l. 47, 869) : formulation générale de C2, sans mention spécifique des présentations, sans les exclure du domaine. Classement des 48 occurrences validé ; 7 faux positifs documentés ; 13 sites à qualifier et identifiants LaTeX confirmés.

### 18.2 Vérification : catégories de réalisations mobilisées

- [CTRL] **Les présentations sont effectivement mobilisées comme réalisations comparées** : annexe L l. 348–355 (« deux présentations P et P′ » à réponses \mathcal R_P^ρ = \mathcal R_{P'}^ρ, qui « possèdent exactement les mêmes histoires séparatrices relativement à tout troisième système comparé ») ; l. 361–364 (les deux présentations du théorème K « induisent la même ultramétrique sur leurs classes ») ; annexe K, corollaire `cor:K-invariance-frontiere` (l. 333–337 : même ensemble d'appropriation et même frontière).
- [CTRL] **Couverture par la formulation générale** : S1 déclare \mathfrak X « domaine déclaré de réalisations soumises à comparaison observationnelle », non restreint aux états d'un système fixé, et admet la comparaison de « réalisations de systèmes de constitutions distinctes ». Des présentations distinctes d'un même mécanisme, comparées par leurs réponses, relèvent de cette formulation : la suppression de la mention aux l. 47 et 869 **n'exclut aucune catégorie mobilisée**.
- [CONSTAT] L'annexe K n'emploie pas \mathfrak X : l'appartenance des présentations au domaine n'est explicite que par l'usage de l'annexe L. **Précision locale indicative (non appliquée)**, annexe L l. 348 : « Soient deux présentations P et P′ d'un système, comparées comme réalisations du domaine \mathfrak X, telles que… ». Elle n'introduit aucune définition constitutive.
- [CTRL] Les autres catégories mobilisées (états d'un système fixé, annexe G l. 228, livre III l. 1001 ; systèmes ou conditions initiales, annexe L l. 22) restent couvertes (C2, § 15.2).

### 18.3 Faux positifs de l'inventaire lexical

[CTRL] La recherche du terme « présentation » relevait 7 occurrences de « représentation » : annexe L l. 215, 303 ; `main` l. 152, 170, 174, 176, 247. Elles sont sans rapport avec COL-PRES-01 et hors du périmètre de C4.

---

## 19. Addendum — décision C5 (30 novembre 2026)

### 19.1 Décision de l'auteur

**Option B : « non-commutativité des Kairos ».** Appliquée aux deux sites (livre I l. 1380 ; table des énoncés l. 27) ; hypothèses, quantificateurs, domaines et démonstrations préservés ; identifiant `prop:t1-historicite-structurelle` conservé ; désignations du volume II préservées (ordinale, chronologique) ; X033, X034 DIST ; aucune assimilation à une propriété constitutive du volume II ; aucune implication, équivalence ni spécialisation postulée ; filiation conceptuelle admise dans les commentaires existants, sans statut de relation démontrée ; aucune démonstration ni réserve nouvelle ; N3 historique.

### 19.2 Vérifications (lecture seule)

- [CTRL] **Sites** : « historicité » n'apparaît au volume I qu'aux deux sites recensés : livre I l. 1380 (« Cette propriété sera appelée \textbf{historicité structurelle} ») et `TABLE_ENONCES` l. 27 (« Historicité structurelle des Kairos ») ; l'étiquette `prop:t1-historicite-structurelle` (livre I l. 1377, posée par `\resultheading`) n'est référencée que par la table des énoncés.
- [CTRL] **Énoncé préservé** : la proposition (l. 1377) énonce que la famille des opérateurs nodaux de Kairos n'est pas commutative et que la structure dépend de l'ordre des événements locaux ; la désignation retenue la décrit exactement.
- [CONSTAT] **Commentaires existants** (l. 1382–1386) : « Elle établit que l'ordre des transformations locales peut modifier la structure atteinte » ; « La dépendance à l'histoire et l'absence d'objectif global sont donc deux propriétés distinctes. Le présent résultat établit la première. » La filiation vers la dépendance à l'histoire y est formulée comme commentaire ; elle est conservée telle quelle, sans statut de relation démontrée avec H^{s,ord} ou H_t^s.
- **Propositions indicatives (non appliquées)** : l. 1380 « Cette propriété sera appelée \textbf{non-commutativité des Kairos}. » ; table des énoncés « Non-commutativité des Kairos ».
- [CONSTAT] Le titre de section (l. 1361, « L'ordre des Kairos modifie le graphe ») n'emploie pas le terme : inchangé.

### 19.3 Effets

- **Catalogue** : COL-PRES-01 (complément) et COL-HIST-01 (C5, N3 historique) annotées.
- **Registre, table, manuscrits, figures, compagnons, Lean** : inchangés ; registre en G0.5e ; application en G0.7.

---

## 20. Addendum — décision C6 (30 novembre 2026)

### 20.1 Décision de l'auteur

**T1, V1, E1, L1.** « Profondeur événementielle » pour k (volume II), comptée en nombre de Kairos à la première définition, sans élargissement à d'autres événements hybrides ; « profondeur comportementale » remplacée sans modifier la définition ; terminologie de l'équivalence comportementale préservée. « Profondeur de séparabilité » conservée (volume I). Règle B1 ; les ≈ 10 sites du volume I forment un périmètre de contrôle. k, r, ℓ_{c,𝔅,\mathfrak r} conservés (ℓ indicé : distinction de type, de portée et d'écriture) ; B9 préservée. S6 maintenue (X037 DIST en G0.5e ; X036 ANA candidate ; COL-DEPTH-01 N3 ; COL-EQ-02 N2 ; R-G0-18) ; aucune relation entre les deux profondeurs ; aucune démonstration. **Complément C4** : rédaction indicative de l'annexe L l. 348 validée.

### 20.2 Vérifications (lecture seule)

**Volume II.**
- [CTRL] « Profondeur comportementale » n'apparaît qu'au **titre** de la sous-section (l. 318, « Profondeur comportementale et raffinement des fibres »). La définition (l. 320) énonce déjà : « La profondeur k ∈ ℕ compte le nombre de Kairos successifs pris en considération dans la comparaison comportementale » et précise que k coïncide avec le nombre de Kairos traversés pour toute branche atteignant cette profondeur.
- [CONSTAT] « Comportementale » qualifie ailleurs la comparaison, l'équivalence, la partition et l'efficacité (l. 312, 320, 346, 594, 915, 1116, 1899, 1920) : ces emplois relèvent de la terminologie de l'équivalence comportementale et sont **préservés**.
- **Proposition indicative (non appliquée)** : titre « Profondeur événementielle et raffinement des fibres » ; l. 320 « La profondeur événementielle k ∈ ℕ compte le nombre de Kairos successifs pris en considération dans la comparaison comportementale. » (seul le nom change ; « Kairos » n'est pas élargi à d'autres événements).
- [CONSTAT] Le volume II ne mentionne jamais la profondeur de séparabilité : ses 58 emplois de « profondeur » sont locaux et non ambigus (E1).

**Volume I.** [CTRL] 26 occurrences de « profondeur » :

| Catégorie | Nombre | Sites |
|---|---|---|
| Déjà qualifiées (« profondeur de séparabilité ») | 12 | annexe G l. 33, 795, 920 ; annexe L l. 9, 11, 30, 71, 506, 516, 518 ; livre III l. 2384 ; `TABLE_ENONCES` l. 82 (titre) |
| Identifiants LaTeX (conservés) | 2 | `def:L-profondeur-separabilite` (annexe L l. 70 ; `TABLE_ENONCES` l. 82) |
| Portée locale non ambiguë (conservées) | 11 | annexe L l. 18, 145, 220 (titre « Filtration par profondeur »), 283, 294 (encadré « profondeur commune de décision »), 343 ; annexe G l. 579 (« la profondeur à laquelle une paire est séparée dépend de c »), 617 (question à laquelle répond ℓ) ; livre III l. 2382 (suivie de « La profondeur de séparabilité », l. 2384) ; `main` l. 174 (définie dans la phrase par la complexité minimale), 265 (« la profondeur à laquelle deux réalisations deviennent séparables ») |
| Candidat à qualification | 1 | `main` l. 176 : « jusqu'à quelle profondeur expérimentale deux systèmes restent interchangeables » ; le qualificatif « expérimentale », non défini, peut être lu comme un nombre d'événements ; [HYP] « profondeur de séparabilité » ou « complexité d'histoire » lèverait l'ambiguïté (décision éditoriale en G0.7) |

Total : 12 + 2 + 11 + 1 = 26.

### 20.3 Effets

- **Catalogue** : COL-DEPTH-01 annotée (N3 historique).
- **Registre, table, manuscrits, figures, compagnons, Lean** : inchangés ; désignations au registre et X037 DIST en G0.5e ; application en G0.7 (volume II l. 318–320 ; volume I `main` l. 176 à examiner ; annexe L l. 348, complément C4).

---

## 21. Addendum — décision C8 et C10 (30 novembre 2026)

### 21.1 Décision de l'auteur

**S-B avec (\mathfrak u, \mathfrak U) ; R-B avec \mathcal Q.** \mathfrak u paramètre de sonde, \mathfrak U domaine des paramètres de sonde ; propagation aux histoires paramétrées, classes d'histoires et expressions de réponse ; dimensions, domaines, quantificateurs, hypothèses préservés ; pas d'assimilation à une entrée ; aucune structure supplémentaire. \mathcal Q symbole principal des cartes de réponse des annexes H–K, indice \mathfrak r, décorations préservées ; indices indirects modifiés seulement si le rattachement est établi. Trois niveaux de S4 préservés ; symbole de l'application globale en G0.5d ; X020, X021, X026, X077 inchangées ; aucune identification sonde / entrée / paramètre caché / domaine de coupe. Conservés : u (entrée), u_max, u_1, u_⊥, Ω du volume II, usages locaux ; aucun remplacement lexical global. Figure F-III.3, compagnons, Lean préservés. Macros sémantiques distinctes en G0.6 ; N3 historiques. **Complément C6** : `main` l. 176, « profondeur de séparabilité » à la place de « profondeur expérimentale », sous condition.

### 21.2 Réconciliation des occurrences (lecture seule)

**Paramètre de sonde u.** [CTRL] Inventaire : u au volume I, 105 occurrences.

| Groupe | Nombre | Sites | Rattachement | Traitement |
|---|---|---|---|---|
| Livre III, famille u ∈ Ω ⊂ ℝ^m et ses dépendances | 32 | l. 1662–2370 : u ∈ Ω, \mathcal H_u (7 en indice), seuils u^*, u^*_{\mathcal H_0}, S_A(X) = {u ∈ Ω ; …}, \mathfrak B_Ω = {\mathcal H_u ; u ∈ Ω} | paramètre de sonde | → \mathfrak u |
| Livre III, écriture \mathcal R_{\mathcal H}(u) (« intervention u ») | 21 | l. 8–13 (rappel du livre II), 80–99, 187–191, 223–227, 335–339, et \mathcal H_u l. 344 | [CTRL] établi par le livre III l. 333–344 : « L'écriture employée à la fin du Tome II peut maintenant être précisée. Lorsque […] une famille de sondes paramétrées par u […], \mathcal R_{\mathcal H_0}(u) désigne la réponse obtenue […] soumise à la sonde associée à u » = \mathcal R^ρ_{Φ_{\mathcal H_0}(X_0)}(\mathcal H_u) | → \mathfrak u |
| Livre II l. 1822–1827 (fonction de réponse \mathcal R_{\mathcal H}(u)) | 4 | chapitre « Passage vers le Tome III » | [CONSTAT] u n'y est pas défini localement ; son rattachement au paramètre de sonde est établi par le livre III l. 333–339 | → \mathfrak u, **signalé à l'auteur** (hors livre III) |
| Entrée du noyau | 35 | livre I 11 ; annexe A 7 ; annexe K 8 (« u est l'entrée causale », l. 36) ; annexe C 5 (u(t), l. 129–345) ; annexe B 4 | entrée | conservé |
| Directions u_1, u_⊥ (annexe F) | 6 | annexe F l. 1042–1131 | directions | conservé |
| Indice u de valeurs locales (x_u, x_{u,q}) | 7 | livre II l. 739 ; annexe C l. 604 ; annexe D l. 1612–1673 | sans rapport | conservé |

Total livre III : 32 + 21 = 53 (toutes rattachées au paramètre de sonde, dont 8 en indice de \mathcal H_u) ; avec le livre II : 57 occurrences à renommer. Contrôle : 53 + 4 + 35 + 6 + 7 = 105, égal à l'inventaire.

**Domaine Ω du livre III → \mathfrak U.** [CTRL] 28 occurrences, toutes rattachées au domaine des sondes : Ω nu (18 : u ∈ Ω, Ω ⊂ ℝ^m, S_A(X) ⊂ Ω, (X, Ω, ρ), u^* ∈ Ω…), ∂_Ω (5 : frontières de régions dans l'espace des sondes, l. 1750–1804), \mathcal G_{Ω,ρ} (4, l. 1974–2002), \mathfrak B_Ω (1, l. 2368).
- [CONSTAT] **\mathcal G_{Ω,ρ} n'est pas indexé par une carte de réponse** mais par le domaine des sondes : c'est le graphe des voisinages des régions de réponse S_A(X) ⊂ Ω (livre III l. 1962–1975). Son indice devient \mathcal G_{\mathfrak U,\mathfrak r}, par rattachement au domaine (C10) et à la résolution (C1), non à \mathcal Q.

**Cartes de réponse des annexes H–K → \mathcal Q.** [CTRL] 72 occurrences, toutes rattachées aux cartes :

| Annexe | Formes | Nombre | Nouvelle écriture |
|---|---|---|---|
| H | Ω_{\mathcal P,ρ} (27) ; Ω_{80,ρ}, carte de la sonde 80 (2) ; Ω abrégé (7 : titre l. 262, l. 449, 457, 465, 576, 579, 601) | 36 | \mathcal Q_{\mathcal P,\mathfrak r} ; \mathcal Q_{80,\mathfrak r} ; \mathcal Q |
| I | \widehat Ω_{\mathcal P,ρ} (16) ; Ω_{\mathcal P,ρ} (2) ; \widehat Ω, Ω abrégés (2, l. 498–499, dans d_ρ) | 20 | \widehat{\mathcal Q}_{\mathcal P,\mathfrak r} ; \mathcal Q_{\mathcal P,\mathfrak r} ; \widehat{\mathcal Q}, \mathcal Q (dans d_{\mathfrak r}) |
| J | \widehat Ω_ρ (6) ; \widehat Ω abrégé (1, l. 432) | 7 | \widehat{\mathcal Q}_{\mathfrak r} ; \widehat{\mathcal Q} |
| K | \widehat Ω_{\mathcal P,ρ} (2) ; \widehat Ω^{(5)}_{\mathcal P,ρ} (6) ; \widehat Ω^{(4)}_{\mathcal P,ρ} (1) | 9 | \widehat{\mathcal Q}_{\mathcal P,\mathfrak r}, \widehat{\mathcal Q}^{(5)}, \widehat{\mathcal Q}^{(4)} |

Total Ω du volume I : 28 + 72 = 100, égal à l'inventaire.

**Dépendances indirectes.**
- **Ensembles d'appropriation et frontières** (A_{\mathcal P,ρ}, A^{(5)}, A^{ext}, Σ_{\mathcal P,ρ}, Σ^{(5)}, Σ^γ) : définis par la carte (A = {\mathcal Q = 1}), mais indexés par (\mathcal P, ρ) et non par la carte ; seul l'indice de résolution change (C1). Le symbole des frontières relève de C7.
- **Déclarations et tables de notation** : annexe H l. 838 (Ω_{\mathcal P,ρ}, « carte de réponse de la sonde nue ») ; annexe I l. 553–554 ; [CTRL] ces entrées suivront la nouvelle écriture ; le livre III ne comporte pas de table.
- **Identifiants LaTeX contenant « omega »**, conservés : `eq:annexe-H-definition-omega` (l. 244), `annexe-H-nature-Omega` (l. 263), `eq:annexe-H-omega-seuil` (l. 411, cité l. 424, 448), `annexe-H-verification-omega` (l. 675), `eq:annexe-I-definition-Omega` (annexe I l. 227). Le titre « Nature de la fonction Ω » (annexe H l. 262, `\texorpdfstring`) suivra \mathcal Q.
- [CTRL] **Hors périmètre, conservés** : Ω du volume II (25, domaine des coupes) ; Ω des compagnons (4, note de transmission) ; `OmegaSet` (Lean, annexe C) ; \mathcal U_4, \mathcal U_5 (volume II) ; F-III.3 (u_1, annexe F).

### 21.3 Complément C6

[CTRL] `main` l. 176 : « Le dendrogramme sert seulement à représenter la filtration des classes d'indiscernabilité lorsque l'on augmente la complexité des histoires disponibles. Sa hauteur […] indique jusqu'à quelle profondeur expérimentale deux systèmes restent interchangeables […]. Cette restriction est explicite dans l'Annexe [L] » : la hauteur est celle de l'ultramétrique définie par la profondeur de séparabilité (annexe L). La condition est satisfaite : « profondeur de séparabilité » s'y applique (G0.7). Aucune troisième notion de profondeur.

### 21.4 Effets

- **Catalogue** : COL-OME-01 et COL-U-01 annotées (N3 historiques).
- **Registre, table, manuscrits, figures, compagnons, Lean** : inchangés ; registre en G0.5e ; macros en G0.6 ; application en G0.7. Point signalé : 4 occurrences du livre II (l. 1822–1827).

---

## 22. Addendum — compléments C8–C10, C6 et décision C7 (30 novembre 2026)

### 22.1 Compléments

- **Livre II l. 1822–1827** : les quatre occurrences de u sont renommées en \mathfrak u ; le raccord du livre III (l. 333–344) justifie le rattachement ; **périmètre définitif : 57 occurrences sur 105** ; renvoi anticipé du livre II vers la définition du livre III, sans duplication. Ce renommage **ne résout pas** COL-RESP-03 (lecture associée au triplet du livre II ; S4, G0.5d).
- **\mathcal G_{Ω,ρ} → \mathcal G_{\mathfrak U,\mathfrak r}** validé : indice du domaine des sondes.
- Identifiants LaTeX et autres usages de u et Ω conservés.
- **C6** : « profondeur de séparabilité » dans `main` l. 176, validé définitivement.

### 22.2 Décision C7 et examen de Σ_ext (lecture seule)

**Décision.** Option C : \mathcal F, symbole principal de la famille des frontières du volume I (décorations préservées, indice \mathfrak r, définitions par l'opérateur frontière conservées) ; Σ conservé pour les coupes du volume II ; aucune identification. Régime d'extinction exacte : suppression du symbole Σ_ext sans nouveau symbole. Figures selon la séquence régénération / correction graphique / légende de raccord, R-G0-04 maintenue. X076 DIST ; N3 historique ; macro en G0.6.

**Décompte.** [CTRL] 40 occurrences de Σ au volume I, égal à l'inventaire :

| Groupe | Annexe | Formes (occurrences) | Nouvelle écriture |
|---|---|---|---|
| Frontières | I (9) | Σ_{\mathcal P,ρ} = ∂_Z A_{\mathcal P,ρ}, frontière relative (définition l. 301, emplois l. 315–535, table l. 556) | \mathcal F_{\mathcal P,\mathfrak r} |
| | J (21) | Σ = ∂_D A (14 : définition l. 128, décomposition l. 182, emplois l. 208–442) ; Σ_C = Σ ∩ C (4) ; Σ_K = Σ ∩ K_κ (3) ; tables l. 496–497 | \mathcal F, \mathcal F_C, \mathcal F_K |
| | K (4) | Σ^{(5)}_{\mathcal P,ρ} = ∂_{Z_5} A^{(5)}_{\mathcal P,ρ} (l. 311, 319) ; Σ^γ_{\mathcal P,ρ} = Σ^{(5)} ∩ {γ = const} (l. 317) ; Σ^{(5)} (l. 329) | \mathcal F^{(5)}_{\mathcal P,\mathfrak r}, \mathcal F^γ_{\mathcal P,\mathfrak r}, \mathcal F^{(5)} |
| Régime d'extinction exacte | H (6) | Σ_ext | symbole supprimé |

Total : 9 + 21 + 4 + 6 = 40. Le livre III, `main` et les autres annexes ne contiennent pas Σ.

**Examen des six occurrences de Σ_ext.**

| Ligne | Contexte | Rôle | Réécriture indicative (non appliquée) | Bilan |
|---|---|---|---|---|
| 118 | après eq:annexe-H-extinction (p = 0, χ = 0, θ = 0) : « On le note Σ_ext = {(y,p,χ,θ,\mathbf s) \| p = χ = θ = 0} » | définition | « Ce régime d'extinction exacte est l'ensemble des états {(y,p,χ,θ,\mathbf s) \| p = χ = θ = 0}. » | type (ensemble d'états) et domaine ambiant préservés |
| 200 | énoncé du théorème `thm:H-contenu-survivant` : « pour tout système dont l'état au moment de la regraine appartient à Σ_ext » | hypothèse d'appartenance | « … dont l'état au moment de la regraine est dans le régime d'extinction exacte (p = χ = θ = 0) » | équivalent par définition |
| 223 | démonstration : « supposons que son état au moment de la regraine appartienne à Σ_ext. Par (E2), on a p = χ = θ = 0 » | hypothèse d'appartenance | « … soit dans le régime d'extinction exacte. Par (E2), on a p = χ = θ = 0. » | l'appel à (E2) (« au départ de la sonde, (p,χ,θ) sont nulles ») est conservé tel quel |
| 323 | « Lorsque le protocole rejoint Σ_ext, il induit une application S_{\mathcal A} » | atteinte du régime | « Lorsque le protocole conduit au régime d'extinction exacte, il induit… » | préservé |
| 628 | « Le Théorème … est exact sur Σ_ext. En pratique, les variables (p,χ,θ) peuvent n'être que petites » | portée du théorème | « … est exact dans le régime d'extinction exacte p = χ = θ = 0. » | préservé ; prépare l'extinction approchée |
| 832 | table de notation : « Σ_ext & régime d'extinction exacte p = χ = θ = 0 » | table | entrée retirée, ou remplacée par « p = χ = θ = 0 & régime d'extinction exacte » | à trancher en G0.7 |

- [CTRL] **Aucune manipulation ensembliste** (union, intersection, image réciproque, fermeture, frontière) ne porte sur Σ_ext : toutes les occurrences expriment l'appartenance de l'état au régime ou la portée d'un énoncé. La suppression préserve types, domaines, lisibilité et contenu ; **aucune dérogation n'est nécessaire**.
- [CONSTAT] L'annexe I emploie Z_ext = {(0,0,0,s) : s ∈ I}, la « section éteinte » dans l'état lent aligné Z (l. 244–250, 335, 339) : symbole distinct, non concerné par C7 et conservé ; il n'est pas identifié à l'ancien Σ_ext (domaines ambiants différents).
- [CTRL] **Identifiants LaTeX** conservés : `eq:annexe-H-extinction` (H l. 110), `eq:annexe-I-Sigma` (I l. 300, non cité ailleurs), `thm:H-contenu-survivant`.
- [CTRL] **Dépendances indirectes** : A_{\mathcal P,ρ}, A^{(5)} (ensembles d'appropriation) conservés, seul l'indice de résolution change ; H^{-1}(Σ_{\mathcal P,ρ}) (I l. 315) et γ^{-1}(Σ) (J l. 442) suivent \mathcal F ; tables : H l. 832, I l. 556, J l. 496–497.
- [CTRL] **Légendes** : les légendes LaTeX de F-III.9 et F-III.10 (livre III l. 1704, 2179) ne contiennent pas Σ ; seules les images portent « Σ_P » (sans indice de résolution).

### 22.3 Effets

- **Catalogue** : COL-SIG-01 (C7, N3 historique), COL-U-01 et COL-RESP-03 (compléments) annotées.
- **Registre, table, manuscrits, figures, compagnons, Lean** : inchangés ; R-G0-04 ouverte ; registre en G0.5e ; macro en G0.6 ; application en G0.7.

---

## 23. Addendum — complément C7 et décision C9 (30 novembre 2026)

### 23.1 Complément C7

Suppression des six occurrences de Σ_ext validée définitivement, selon les rédactions indicatives (§ 22.2) ; aucune dérogation ni nouveau symbole ; entrée de la table de l'annexe H retirée en G0.7 ; définition, domaine ambiant et hypothèses préservés ; Z_ext (annexe I) conservé sans identification ; R-G0-04 ouverte.

### 23.2 Décision C9 et contrôle de propagation (lecture seule)

**Décision.** Option B : θ_D, composante scalaire commune de la trace dans la réduction diagonale de l'annexe C ; θ = (θ_D,θ_D) ; indice D documenté par référence à la diagonale \mathcal D ; définition, dimensions, hypothèses, propriétés préservées ; ϑ conservé au volume II et dans les compagnons. Lean intégralement conservé ; correspondance θ_D ↔ ϑ documentée (registre, tableau manuscrit–Lean, README en phase d'intégration). X075 DIST ; N3 historique ; COL-THETA-01 non anticipée ; macro en G0.6.

**Réconciliation des 40 occurrences de ϑ (annexe C).** [CTRL]

| Groupe | Section | Lignes | Nombre | Objet | Traitement |
|---|---|---|---|---|---|
| A | Diagonale des composantes internes (d = 2) | 71 (2) | 2 | définition θ = (ϑ,ϑ) dans \mathcal D | **→ θ_D** |
| A | Seuil de trace qui déstabilise le repos | 836 (2), 839 | 3 | θ = (ϑ,ϑ), ‖θ‖ = √2\|ϑ\| | **→ θ_D** |
| A | Stabilité des points à deux composantes actives | 1343 (2), 1376 | 3 | point symétrique θ^* = (ϑ^*,ϑ^*), ‖θ^*‖ = √2\|ϑ^*\| | **→ θ_D^*** |
| A | Réduction scalaire utilisée dans le Tome II | 1736 (2), 1752, 1760, 1781, 1783, 1789, 1791, 1800, 1806 | 10 | diagonale interne θ = (ϑ,ϑ) et système scalaire réduit (avec m(√2\|ϑ\|), forçage gw) | **→ θ_D** |
| B | Stabilité d'un équilibre en dimension un | 976–1073, 1142 | 16 | **trace scalaire en dimension d = 1**, introduite par renommage (« x = h, ϑ = θ », l. 976) ; m(ϑ) = (1+ϑ²)/(1+(1+λ)ϑ²) ; équilibre ϑ^* = k tanh x^* | hors décision |
| B | Stabilité des points à deux composantes actives | 1398 | 1 | renvoi à la dimension un (« non en \|ϑ^*\| comme dans la section en dimension un ») | hors décision |
| C | Pourquoi les points d'axe ne sont pas attractifs (d = 2) | 1241, 1247, 1259, 1271, 1273 | 5 | **première composante d'un point d'axe**, θ^* = (ϑ^*,0), ϑ^* = k tanh x^* | hors décision |

Total : 18 + 17 + 5 = 40.

- [CONSTAT] **Groupes B et C** : ni l'un ni l'autre ne désigne la composante commune de la réduction diagonale. B est une variable scalaire introduite indépendamment (cas d = 1, où il n'y a pas de diagonale) ; C est la première composante d'un équilibre hors de la diagonale, dont la valeur reprend l'équilibre de la dimension un. Écrire θ_D y serait **inexact**. Ces 22 occurrences gardent ϑ, symbole réservé au paramètre caché : **la collision COL-VTH-01 subsiste pour elles**. Options, soumises à l'auteur :

| Option | Groupe B (d = 1) | Groupe C (points d'axe) | Avantages | Inconvénients |
|---|---|---|---|---|
| BC-1 | écrire θ directement (le texte pose ϑ = θ : simple renommage, supprimable) | θ^* = (θ^*_1, 0), première composante | conforme au § 1.1 ; aucun symbole nouveau | [CTRL] θ_1 est déjà employé (annexe I l. 419, θ_1 = θ_2 pour deux systèmes ; volume II l. 1246, angle θ_1(u)) : proximité locale |
| BC-2 | dérogation locale : ϑ conservé dans les sections « dimension un » et « points d'axe » | idem | aucune modification ; Lean (ScalarSystem, PlanarSystem) reste aligné | dérogation à motiver ; proximité de rôle avec le paramètre caché (deux coordonnées de trace) maintenue |

- [CTRL] **Annexe D.** Aucune occurrence de ϑ. La même construction diagonale y est écrite pour le système receveur B avec **θ** : h_B = (x,x), v_B = (v,v), **τ_B = (θ,θ)**, r = √2\|θ\| (l. 59–72), et le système forcé \dot θ = α tanh x + gw − βθ (l. 92–98). θ apparaît 32 fois dans l'annexe D : θ nu (17), θ^* (6), θ_0 (6, dont la charge au repos θ_0(g)), θ^{(0)}_{g,T} (3). Ces emplois désignent la composante diagonale (même construction, autre système) ou des quantités dérivées ; leur harmonisation avec θ_D relève de **COL-THETA-01 (G0.5d)** (« θ, composante de trace diagonale : annexes C–F, livre II ») et n'est pas anticipée.
- [CONSTAT] **Lean.** ϑ figure dans `AnnexC/Reduction.lean` (`ιD (x, y, ϑ) = ((x,x),(y,y),(ϑ,ϑ))`, diagonale), `AnnexC/ScalarSystem.lean` (système réduit (x, v, ϑ)), `AnnexC/PlanarSystem.lean` (points d'axe θ = (ϑ,0)), `AnnexC/Symmetry.lean`, `ScalarSymmetry.lean`, `BranchSlope.lean` et dans cinq fichiers `AnnexD/` (système forcé, écrit θ dans le manuscrit). Lean emploie donc ϑ pour des objets que le manuscrit distingue. Conformément à la décision, **aucune identité d'objets n'est déduite de cet emploi** ; la correspondance θ_D ↔ ϑ ne vaut que pour les fichiers qui traitent la réduction diagonale, à établir fichier par fichier lors de l'intégration.

### 23.3 Effets

- **Catalogue** : COL-VTH-01 (C9, N3 historique ; groupes B et C ouverts), COL-SIG-01 (complément C7) annotées.
- **Registre, table, manuscrits, figures, compagnons, Lean** : inchangés ; registre et tableau manuscrit–Lean en G0.5e ; macro en G0.6 ; application en G0.7 ; README de iws-lean à la phase d'intégration.

---

## 24. Addendum — complément C9 et décision C11 (30 novembre 2026)

### 24.1 Complément C9 (BC-1)

Répartition des 40 occurrences validée. **A** (réduction diagonale, 18) : θ_D. **B** (dimension un, 17) : θ écrit directement ; le renommage ϑ = θ (l. 976) et le renvoi de la l. 1398 sont supprimés ou reformulés sans tautologie ; hypothèses, dimensions, équations et démonstrations préservées. **C** (points d'axe, 5) : θ^* = (θ_1^*, 0), θ_1^* = k tanh x^*, l'indice 1 désignant la première composante ; autres usages de θ_1 conservés ; aucune réservation générale de θ_1. Lean intégralement conservé ; correspondances documentées fichier par fichier (réduction diagonale, système scalaire, points d'axe, système forcé), sans correspondance globale θ_D ↔ ϑ ; annexe D (32 θ) reportée à COL-THETA-01 (G0.5d) ; X075 DIST ; N3 historique.

**Rédactions indicatives (non appliquées).** l. 974–977 : « En dimension d = 1, écrivons x = h ; la trace θ est alors scalaire. » (la variable ϑ disparaît ; aucune égalité θ = θ n'est écrite) ; l. 1398 : « … et non en |θ^*| comme dans la section en dimension un » ; l. 1241–1247 : « θ^* = (θ_1^*, 0), avec θ_1^* = k tanh x^* ».

### 24.2 Décision C11

**Option A.** T = (ℝ^d)^N conservé pour l'espace des traces du noyau du volume II ; absence d'espace des traces nommé au volume I documentée ; usages locaux de T conservés (B6) ; X049, X061 inchangées ; aucun objet nouveau au volume I ; décomposition C ≃ Y_adm × T non généralisée ; aucune propriété postulée ; COL-T-01 N1.

---

## 25. Contrôles et synthèse de clôture de G0.5c (30 novembre 2026)

### 25.1 Couverture

| Périmètre | Collision ou relation | Décisions | Statut |
|---|---|---|---|
| N3 intervolumes (8) | COL-RHO-01 | C1 | arbitrée (\mathfrak r) |
| | COL-PRES-01 | C4, complément | arbitrée (« présentation état–loi » ; sens général conservé) |
| | COL-HIST-01 | C5 (et B9.1) | arbitrée (« non-commutativité des Kairos ») |
| | COL-DEPTH-01 | C6 (et S6, B9.2) | arbitrée (« profondeur événementielle » / « de séparabilité ») |
| | COL-SIG-01 | C7, complément | arbitrée (\mathcal F ; Σ_ext supprimé) |
| | COL-OME-01 | C8, complément | arbitrée (\mathfrak U ; \mathcal Q) |
| | COL-U-01 | C10, complément | arbitrée (\mathfrak u ; 57/105) |
| | COL-VTH-01 | C9, complément | arbitrée (θ_D ; θ ; θ_1^*) |
| Dossiers complémentaires | COL-X-01 (volet notationnel et éditorial) | C2 | arbitré (\mathfrak X conservé) |
| | X016 (\mathfrak B / \mathcal B) | C3 | arbitré (conservation ; ID candidate) |
| | d_ρ (S3) ; indice de \mathcal R^{𝔅,ρ} (S4) | C1 (COL-RHO-07, COL-RHO-08) | arbitrés (d_{\mathfrak r} ; indice \mathfrak r ; symbole principal en G0.5d) |
| | espace des traces (B6) | C11 (COL-T-01) | arbitré (T conservé) |

[CTRL] Les 8 collisions N3 portent une décision G0.5c ; toutes les collisions citées par le journal G0.5c portent `decision_G05` ; les niveaux restent ceux du diagnostic historique (N0 4, N1 18, N2 31, N3 8, N4 4).

### 25.2 Cohérence et non-régression

- [CTRL] **Journal** : 34 entrées, dont 14 pour G0.5c (C1, C2, C3, C4, C4-COMPL, C5, C6, C8-C10, C8-C10-COMPL, C7, C7-COMPL, C9, C9-COMPL, C11) ; tous les objets cités existent au registre ; toutes les collisions citées existent au catalogue.
- [CTRL] **Catalogue** : 45 collisions portent `decision_G05` ; `decouvertes_post_G04` (11 entrées) inchangé en G0.5c ; `reference_F` intacte.
- [CTRL] **Réserves** : réserves citées présentes dans `RESERVES.md` (R-G0-10 à R-G0-22) ou dans `STATUS.md` (R-G0-01 à R-G0-09, dont R-G0-04, par construction du fichier) ; R-G0-14 à R-G0-22 ouvertes ; aucune réserve levée par G0.5c.
- [CTRL] **Relations** : table identique à `reference_E` ; aucune correspondance candidate (X016, X020, X023, X024, X026, X028, X029, X077) ni indéterminée (X043, X044) requalifiée ; X037 UNK → DIST reste un report de S6 en G0.5e.
- [CTRL] **Sources** : manuscrits, figures, compagnons, Lean et dépôts connexes inchangés ; registre identique à `reference_305` ; 37 tests OK ; `check_regression.py` exit 0.

### 25.3 Arbitrages rendus et modifications restant à appliquer

| Phase | Interventions |
|---|---|
| G0.5e (registre) | désignations et notations : \mathfrak r, \mathfrak X (désignation de référence), \mathfrak B / \mathcal B (X016 candidate), « présentation état–loi » et trois usages, « non-commutativité des Kairos », « profondeur événementielle » / « de séparabilité », \mathcal F, régime d'extinction sans symbole, \mathfrak u, \mathfrak U, \mathcal Q, θ_D, θ (d = 1), θ_1^*, T ; X037 DIST ; tableau de correspondance manuscrit–Lean (fichier par fichier) |
| G0.6 (macros) | macros sémantiques : résolution (\mathfrak r), domaine des réalisations (\mathfrak X), paramètre de sonde (\mathfrak u), domaine des paramètres (\mathfrak U), carte de réponse (\mathcal Q), famille des frontières (\mathcal F), composante diagonale (θ_D) |
| G0.7 (sources) | volume I : ≈ 395 sites ρ → \mathfrak r ; 4 déclarations de \mathfrak X ; livre III l. 300 (résolution / lecture), l. 356, 1385 (contrôle éditorial) ; annexe L l. 24, 502 ; 13 sites « présentation » ; annexe L l. 348 (précision) ; livre I l. 1380 et table des énoncés ; volume II l. 318–320 ; `main` l. 176 ; 34 frontières → \mathcal F ; 6 Σ_ext supprimés et entrée de table retirée ; 57 u → \mathfrak u (avec renvoi du livre II) ; 28 Ω → \mathfrak U ; 72 Ω → \mathcal Q ; annexe C (40 ϑ : θ_D, θ, θ_1^*) ; figures F-III.9, F-III.10 (R-G0-04) ; renvois LaTeX (R-G0-21) ; README de iws-lean (phase d'intégration) |

### 25.4 Points résiduels significatifs

1. **COL-THETA-01 (G0.5d)** : annexe D (32 θ, même construction diagonale pour le système B), annexe F (θ, et **θ_d**, valeur de la composante diagonale au début d'un délai, l. 615–634) : [CONSTAT] θ_d (indice minuscule « délai ») est typographiquement voisin du nouveau θ_D (majuscule « diagonale ») ; à examiner avec l'harmonisation éventuelle de la composante diagonale dans les annexes C–F et le livre II ; θ trace / horloge (S2).
2. **COL-RESP-03 (G0.5d)** : lecture associée au triplet \mathcal R_{\mathcal H}(\mathfrak u) du livre II ; le renommage de u ne la résout pas.
3. **Symboles de S4 (G0.5d)** : symbole principal de l'application globale de réponse et de son codomaine ; ils devront rester distincts de \mathcal Q (cartes) et de \mathcal R_X^{\mathfrak r} (réponses individuelles).
4. **Volets intervolumes N2** des collisions dont la composante interne a été arbitrée en G0.5b (COL-EPS-01, COL-D-01, COL-DELTA-01, COL-A-01, COL-S-02, COL-K-01, COL-R-01, etc.) : G0.5d.
5. **Proximités typographiques créées ou maintenues**, sans ambiguïté de rôle relevée : \mathfrak r (résolution) / r (rang, volume II) ; \mathcal F (frontières, volume I) / \mathscr F_w (volume II, 3 occurrences locales) ; \mathfrak U (sondes, volume I) / \mathcal U_4, \mathcal U_5 (volume II) ; θ_1^* (annexe C) / θ_1 (annexe I l. 419 ; volume II l. 1246). À surveiller lors de la compilation et de la relecture de G0.7.
6. **Figures** : F-III.9, F-III.10 (Σ_P) et `margin_first_crossing_N9` (B5) : sources non localisées (R-G0-04).

### 25.5 Conclusion

Les arbitrages C1 à C11 et leurs compléments sont consignés ; les contrôles de clôture sont satisfaits ; aucun manuscrit, registre, table, figure, compagnon, ni dépôt connexe n'a été modifié. **La clôture de G0.5c est soumise à la validation de l'auteur** ; aucun commit ni ouverture de G0.5d avant cette validation.

---

## 26. Clôture (30 novembre 2026)

Les arbitrages C1 à C11 et leurs compléments sont définitivement validés par l'auteur ; les contrôles du § 25 sont acceptés ; les points résiduels du § 25.4 ne bloquent pas la clôture et sont repris en G0.5d. Niveaux historiques, références figées, relations candidates et indéterminées, réserves ouvertes et distinction entre décision rendue et intervention appliquée sont maintenus. Commit et push autorisés sur `harmonisation/g0`, sans fusion dans `main`.
