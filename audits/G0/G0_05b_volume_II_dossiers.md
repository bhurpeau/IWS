# G0.5b — Dossiers d'arbitrage des conventions internes du volume II

**Date :** 28 novembre 2026
**Branche :** `harmonisation/g0` ; base : `20ccda3` (clôture de G0.5a)
**Décisions applicables :** F3 (G0.5b : stabiliser les conventions cibles du volume II, réutiliser C2 et A-G02-07) ; F4 (validation humaine de chaque arbitrage) ; S1–S7 et clôture de G0.5a (`notations/decisions_G05.yaml`).
**Statut :** dossiers préparés pour décision de l'auteur ; **B0, B1 et B2 arbitrés le 28/11/2026** (§§ 10–12) ; **B3 et B4 arbitrés le 29/11/2026** (§§ 13–14) ; **B5 arbitré** (§ 15 ; principe le 29/11, notation j_0 le 30/11/2026) ; **B6 et B7 arbitrés le 30/11/2026** (§§ 16–17). **B0 à B7 définitivement validés le 30/11/2026** (§ 18). B8 arbitré le 30/11/2026 (§ 20). B9 arbitré le 30/11/2026 (§ 23). Contrôle de couverture actualisé (§ 24) : aucune composante interne au volume II non arbitrée ; **G0.5b clôturée le 30/11/2026** (§ 25). **Hors B0–B7, aucune décision n'est prise, aucune notation n'est retenue, aucune démonstration n'est engagée ; aucun manuscrit, figure ni dépôt connexe n'est modifié.**

Conventions : **[CTRL]** contrôle réalisé et reproductible ; **[CONSTAT]** fait relevé dans les sources ; **[HYP]** hypothèse ou lecture proposée, non vérifiée. Les numéros de ligne renvoient à `Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex`, inchangé depuis `c74fa04`.

Types de décision : **SCI** scientifique ; **SEM** sémantique ; **NOT** notationnelle ; **EDI** éditoriale.

---

## 0. Vue d'ensemble

### 0.1 Périmètre

G0.5b traite les conventions **internes** au volume II, avant l'alignement du volume I (G0.5c). Une convention du volume II n'est modifiée que pour une anomalie interne validée ou pour la cohérence documentaire (plan, § 11). Le périmètre comprend :
- les 10 collisions de portée `intra_II` du catalogue (COL-RHO-05, COL-RHO-06, COL-FIB-01, COL-Q-02, COL-HYB-01, COL-SUPP-01, COL-G-01, COL-T-01, COL-M-01, COL-PHIV-01) ;
  > *Note de clôture (30/11/2026).* [CTRL] Seules 6 de ces collisions sont de portée `intra_II` ; COL-G-01, COL-T-01, COL-M-01 et COL-PHIV-01 sont de portée `inter`, avec une composante interne au volume II. Le recensement initial omettait COL-EPS-01, COL-D-01, COL-DELTA-01 et COL-H-01, qui ont aussi une composante interne (§ 18.3, § 19). Texte d'origine conservé.
- les anomalies A-G02-01 (C2), A-G02-02 (S5), A-G02-06 et A-G02-07 ;
- le statut des notations déclarées « provisoires » et des réservations V5.16, qui fixent les cibles de G0.5c.

### 0.2 Dossiers

| Dossier | Objet | Collisions et anomalies | Niveau | Type principal |
|---|---|---|---|---|
| B0 | Statut des conventions cibles (réservations V5.16, notations provisoires) | — | — | SEM, NOT |
| B1 | Terme « fibre d'opacité » (décision C2) | COL-FIB-01 ; A-G02-01 | N2 | SEM, NOT |
| B2 | Écriture et placement de Reach et Supp (application de S5) | COL-SUPP-01 ; A-G02-02 | N4 (diagnostic) | NOT, EDI |
| B3 | \Hyb : classe et catégories, usage avant définition | COL-HYB-01 ; A-G02-07 | N1 | EDI, SCI (réservé) |
| B4 | ρ abrégé de ρ_X ; ρ polaire local | COL-RHO-05 ; COL-RHO-06 | N1 | NOT |
| B5 | q : nœud candidat et paramètre de protocole | COL-Q-02 | N2 | NOT |
| B6 | T : quatre rôles | COL-T-01 | N1 | NOT, EDI |
| B7 | Étiquettes H1–H4 et (H1)–(H5) ; conservations | A-G02-06 ; COL-G-01, COL-M-01, COL-PHIV-01 | N0–N1 | EDI |

**Ordre recommandé :** B0 → B1 → B2 → B3 → B4 → B5 → B6 → B7. B0 fixe le statut des cibles dont dépendent les autres ; B1 et B2 portent les seuls objets à impact scientifique (section 13 ; support des répertoires).

### 0.3 Hors périmètre (renvois)

- Profondeur k : « profondeur comportementale » (l. 318) contre « profondeur événementielle » (S6) : choix terminologique renvoyé par l'auteur à **G0.5c** ; noté en dépendance de B0.
- \mathfrak B (volume I) contre \mathcal B (volume II), relation X016 : intervolumes, **G0.5c**.
- ρ_X (volume II) contre ρ (résolution, volume I), COL-RHO-01 : **G0.5c** ; B4 ne traite que l'usage interne.
- Réserves de recherche et corrections scientifiques (R-G0-15 à R-G0-20, A-G02-14 à 16) : circuit distinct, non instruites ici.

---

## B0 — Statut des conventions cibles du volume II

**Identifiants.** Réservations V5.16 (catalogue, `reservations_V5_16`, 18 entrées) ; macros du préambule (l. 36–45) ; notations déclarées provisoires.

**Définitions et références.**

| Notation ou énoncé | Ligne | Formulation |
|---|---|---|
| H1–H4 (socle) | 91 | « regroupées **provisoirement** sous les noms H1–H4 » |
| présentation | 137 | « Une présentation est **provisoirement** un triplet » |
| candidat IWS (C0, C1, C23^{pot}, C4) | 330 | « appartient **provisoirement** à \IWS » |
| distinction historicité / factorisation | 448 | « La distinction **provisoire** est donc » |
| inclusion \Hyb_{G_0} ⊆ \Hyb_{G_1} | 504–506 | « On obtient **provisoirement** une inclusion » |
| partition \mathcal P_k(Σ) | 873 | « on note **provisoirement** \mathcal P_k(Σ) » |
| macros | 36–45 | \Hyb = \mathfrak H, \X = \mathcal X, \Sstruct = \mathcal S, \M = \mathfrak M, \Madm, \Supp, \Reach, \End, \Word, \Rep |

**Diagnostic.** [CONSTAT] Le volume II qualifie de provisoires des notations ou des énoncés qui sont, par ailleurs, des cibles de l'alignement du volume I (\mathcal P_k, présentation, H1–H4). [CONSTAT] « Provisoire » y porte tantôt sur l'**énoncé** (candidat IWS, l. 330 ; distinction, l. 448), tantôt sur la **notation** (\mathcal P_k, l. 873), tantôt sur le **regroupement** (H1–H4, l. 91). [CTRL] Les 18 réservations V5.16 ont été examinées en G0.4 ; aucune ne porte sur une notation déclarée provisoire, sauf indirectement \mathcal P_k via COL-CAL-01.

**Décisions antérieures applicables.** E3 (\mathcal X réservé aux états complets) ; S1 (pas d'identification 𝔛 / \mathcal X) ; S1 (présentations du volume I non assimilées à celles du volume II) ; S6 (profondeur) ; plan § 9 (« en cas de même objet, appliquer le symbole II »).

**Contraintes.** La primauté du volume II est notationnelle ; une notation provisoire ne doit pas être présentée comme canonique (porte de G0.6).

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Les notations du volume II, provisoires comprises, sont des **cibles** ; le registre leur attribue un statut `provisoire` lorsque le texte le déclare | aligne G0.5c sur un état connu ; aucune modification du volume II | une cible provisoire peut changer ; l'alignement du volume I devra être revu |
| B | Seules les notations non provisoires sont des cibles ; les provisoires sont **différées** (`deferred`) | évite d'aligner sur du provisoire | G0.5c ne peut pas traiter \mathcal P_k, présentation, H1–H4 |
| C | Lever le caractère provisoire de certaines notations dans le volume II | stabilise | décision d'auteur sur le fond (énoncés), hors de G0 pour C0–C4 et la distinction l. 448 |

**Disponibilité des notations.** Sans objet.

**Exemple.** Option A : `II.OPAC.WORD_PARTITION`, notation \mathcal P_k(Σ), statut `provisoire` (l. 873) ; cible de G0.5c, avec mention du statut.

**Conséquences.** Volume II : aucune modification (A, B). Volume I : périmètre de G0.5c. Figures, Lean : aucune.

**Dépendances.** En aval : tous les dossiers B1–B7 et G0.5c. Terminologie de la profondeur (S6) : G0.5c.

**Occurrences.** 6 sites « provisoire » ; 10 macros ; 18 réservations.

**Proposition argumentée.** L'option A respecte la primauté sans figer ce que l'auteur a laissé ouvert. Elle sépare la notation, cible, de son statut, consigné. Les énoncés provisoires (l. 330, 448) restent hors du champ notationnel.

**Décision attendue.**
- (SEM) Les notations provisoires du volume II sont-elles des cibles (A) ou différées (B) ?
- (NOT) Les 18 réservations V5.16 et les macros du préambule sont-elles confirmées comme conventions cibles ?

---

## B1 — Terme « fibre d'opacité » (décision C2)

**Identifiants.** COL-FIB-01 (N2, terminologique interne) ; objets `II.PRES.OPACITY_FIBRE_READOUT`, `II.OPAC.OPACITY_FIBRE` ; anomalie A-G02-01 ; décision C2 (27/11/2026).

**Définitions et références.**

| Objet | Ligne | Écriture |
|---|---|---|
| fibre de la lecture complète | 185–194 | « la fibre d'opacité ρ_X^{-1}(s,y_int) contient les états indiscernables sous la lecture complète » ; ρ_X^{-1}(s,y_int) ⊆ X_s ; « Les fibres d'opacité non vides forment ainsi une partition de chaque fibre d'organisation » |
| fibre admissible au flot | 861–865 | « \mathcal O_y := ρ_X^{-1}(y) ∩ C la fibre d'opacité » |
| usages de \mathcal O_y ou de ses coupes | 320 (profondeur), 856 (titre de section), 909, 1137 (définition de Nerode « dans une fibre d'opacité »), 1790, 1831 (« coupe de fibre d'opacité à lecture fixée »), 1858 | — |

**Diagnostic.** [CTRL] Le même terme désigne deux objets : la fibre de ρ_X dans X_s (sans intersection avec C) et sa restriction à C. C2 a établi la distinction et la relation \mathcal O_y = ρ_X^{-1}(y) ∩ C = (ρ_X|_C)^{-1}(y), sans présumer d'égalité. [CONSTAT] Le premier objet apparaît sur 2 sites (l. 185, 194), le second sur 8 sites, dont le titre de la section 13 et une définition. [CONSTAT] L'emploi de la l. 320 (« fibre d'opacité » dans la définition de la profondeur) précède la définition de \mathcal O_y (l. 863) ; il se lit comme \mathcal O_y.

**Décisions antérieures applicables.** C2 (désignations provisoires « fibre d'opacité complète » et « fibre d'opacité admissible au flot ») ; S1 (pas de structure de fibré postulée, conforme à la l. 194).

**Contraintes.** Les résultats de la section 13 sont énoncés sur \mathcal O_y ; la désignation retenue pour ce dernier conditionne la lecture de ces résultats.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Désignations de C2 : « fibre d'opacité complète » (l. 185–194) et « fibre d'opacité admissible au flot » (\mathcal O_y) | symétrique ; explicite | modifie le titre de la section 13 et 8 sites ; alourdit les énoncés |
| B | « Fibre d'opacité » réservée à \mathcal O_y (usage majoritaire) ; l'objet des l. 185–194 qualifié « fibre d'opacité complète » | 2 sites modifiés ; titre et définitions de la section 13 inchangés | asymétrie terminologique |
| C | « Fibre d'opacité » réservée à ρ_X^{-1}(y) ; \mathcal O_y qualifiée « admissible » | suit l'ordre d'introduction | 8 sites modifiés, dont les énoncés de la section 13 |
| D | Statu quo documenté | aucune intervention | le terme reste ambigu (N2) |

**Disponibilité des notations.** [CTRL] Les symboles sont déjà distincts (ρ_X^{-1}(s,y_int), \mathcal O_y) ; aucune notation nouvelle. « Fibre d'organisation » (X_s) est un terme distinct, non concerné.

**Exemple avant et après (option B).** l. 185 : « la *fibre d'opacité* ρ_X^{-1}(s,y_int) » → « la *fibre d'opacité complète* ρ_X^{-1}(s,y_int) » ; l. 194 : « Les fibres d'opacité complètes non vides forment… ». l. 863 inchangée.

**Conséquences.** Volume II : 2 sites (B), 8 (A, C), plus éventuellement une précision à la l. 320. Volume I : aucun objet correspondant. Figures : [HYP] les figures `opacity_*` pourraient porter le terme en légende (PNG, à vérifier en G0.7). Lean : aucune.

**Dépendances.** C2 ; B0.

**Occurrences.** [CTRL] 10 lignes contiennent « fibre(s) d'opacité » : l. 185, 194 (premier objet) ; l. 320, 856, 865, 909, 1137, 1790, 1831, 1858 (\mathcal O_y ou ses coupes).

**Proposition argumentée.** L'option B réalise C2 avec le moins de changements : elle laisse intacts le titre, la définition de Nerode et les énoncés sur \mathcal O_y, et ne qualifie que l'objet des l. 185–194.

**Décision attendue.** (SEM, NOT) Option A, B, C ou D ; désignation définitive des deux objets.

---

## B2 — Écriture et placement de Reach et Supp (application de S5)

**Identifiants.** COL-SUPP-01 (N4, conservé comme diagnostic historique) ; objets `II.EFF.REACH`, `II.EFF.SUPPORT` ; anomalie A-G02-02 ; réserve R-G0-20.

**Définitions et références.** l. 300 (« \Supp = C ») ; l. 461–489 (granularités ; \Reach^{G_1}_{\mathcal B}(I), \Supp^{G_1}_{\mathcal B}(I)) ; objets réemployés : γ_{x,\mathcal H} (l. 87–89), \mathcal B_x (l. 202), \bar γ, \mathcal T_ev, γ^± (l. 467–477).

**Diagnostic.** Le contenu est arbitré (S5 et clôture de G0.5a) : définition existentielle par la trajectoire G_1 hors des temps d'événement ; Supp^{G_1}_{\M}(C) = C conditionnelle (R-G0-20). Restent trois choix d'écriture : l'indexation de la l. 300, le placement, et la forme des notations.

**Décisions antérieures applicables.** S5, clôture de G0.5a (« Préserver les notations Reach et Supp du volume II » ; « définition avant le premier usage, ou renvoi explicite »).

**Contraintes.** La l. 300 précède la section des granularités (l. 461) ; la condition de R-G0-20 doit rester visible ; aucun nouvel objet constitutif.

**Options.**

| Point | Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|---|
| Placement | P1 | Renvoi explicite à la l. 300 vers la section des granularités | 1 site ; ordre logique préservé (les granularités sont introduites plus loin) | lecture en deux temps |
| | P2 | Déplacer la définition avant la l. 300 | définition avant usage | anticipe \bar γ et \mathcal T_ev hors de leur section |
| Indexation l. 300 | I1 | \Supp^{G_1}_{\M}(C) | complet, conforme à S5 | lourd |
| | I2 | \Supp sans indice, avec convention déclarée « régime maximal, granularité G_1 » | léger | convention supplémentaire |
| Condition R-G0-20 | R1 | Mention de la condition (admissibilité des bords gauches) à la l. 300 | conforme à la clôture de G0.5a | ajoute une réserve au texte |
| | R2 | Mention dans la section des granularités, renvoi depuis la l. 300 | regroupe la convention | condition éloignée de l'énoncé |

**Disponibilité des notations.** [CTRL] \Reach et \Supp n'ont aucune occurrence au volume I ni aux compagnons ; formes indicées propres au volume II.

**Exemple avant et après (P1, I1, R1, indicatif).** l. 300 : « Par l'invariance d'admissibilité du socle, \Supp = C. » → « Sous réserve de l'admissibilité des bords gauches des cascades (§ Granularités), l'invariance d'admissibilité du socle donne \Supp^{G_1}_{\M}(C) = C. »

**Conséquences.** Volume II : l. 300 et l. 480–489 (5 occurrences). Volume I : aucune. Figures, Lean : aucune.

**Dépendances.** S5 ; R-G0-20 ; B3 (ordre des sections 4 à 6).

**Occurrences.** 5.

**Proposition argumentée.** P1, I1 et R1 : un seul site modifié pour l'ordre, l'indexation rend visible la granularité, et la condition reste attachée à l'énoncé qu'elle conditionne.

**Décision attendue.** (NOT, EDI) Placement (P1, P2), indexation (I1, I2), emplacement de la condition (R1, R2).

---

## B3 — \Hyb : classe et catégories, usage avant définition

**Identifiants.** COL-HYB-01 (N1) ; objets `II.HYB.AMBIENT_CLASS`, `II.MOR.AMBIENT_CATEGORY` ; anomalie A-G02-07.

**Définitions et références.** l. 99–102 : \Hyb := {S | S satisfait H1–H4 et l'invariance d'admissibilité} (classe) ; l. 504–506 : « On obtient provisoirement une inclusion de granularités \Hyb_{G_0} ⊆ \Hyb_{G_1} » ; l. 569 : « On note \Hyb_G la catégorie ambiante correspondante à la granularité G » ; \Hyb_G^{obs} et foncteur d'oubli (l. 569).

**Diagnostic.** [CONSTAT, G0.2bis] Pas de collision au sens strict : formes distinctes (indice obligatoire pour les catégories). Résidus : \Hyb_{G_0}, \Hyb_{G_1} employés (l. 506) avant l'introduction de \Hyb_G (l. 569) ; la nature catégorique de l'inclusion (sous-catégorie sur les mêmes objets, ou foncteur fidèle) reste implicite et « provisoire ».

**Décisions antérieures applicables.** A-G02-07 (requalifiée) ; B0 (statut des notations provisoires).

**Contraintes.** [HYP] Préciser la nature de l'inclusion serait une décision **scientifique** : elle n'est pas instruite ici. Seule l'écriture est en cause.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Annoncer \Hyb_G à la l. 504 par renvoi à la l. 569 | 1 site | usage avant définition maintenu, mais signalé |
| B | Reformuler la l. 504–506 sans symbole catégorique : « toute flèche G_0 induit une flèche G_1 », l'inclusion étant écrite après la l. 569 | définition avant usage ; ne présume pas la nature de l'inclusion | 2 sites |
| C | Déplacer la définition de \Hyb_G avant la l. 504 | ordre strict | déplacement d'un paragraphe sur les morphismes |
| D | Statu quo documenté | aucune intervention | usage avant définition |

**Disponibilité.** [CTRL] \Hyb et \Hyb_G n'ont pas d'occurrence au volume I.

**Exemple (option B).** l. 504 : « Une flèche G_0 préserve chaque état de la cascade ; elle induit donc une flèche G_1. » (inchangée) ; l. 506 supprimée ; après la l. 569 : « On obtient provisoirement \Hyb_{G_0} ⊆ \Hyb_{G_1}. »

**Conséquences.** Volume II : 1 à 2 sites. Volume I, figures, Lean : aucune.

**Dépendances.** B0 ; B2 (ordre des sections).

**Occurrences.** 3 (l. 99–102, 506, 569).

**Proposition argumentée.** L'option B lève l'usage avant définition sans trancher la nature de l'inclusion, qui reste provisoire. A est l'alternative minimale.

**Décision attendue.** (EDI) A, B, C ou D. (SCI, réservé) Faut-il ouvrir une question sur la nature catégorique de l'inclusion ? Non instruite.

---

## B4 — ρ abrégé de ρ_X ; ρ polaire local

**Identifiants.** COL-RHO-05 (N1, synonymie) ; COL-RHO-06 (N1, homonymie) ; objets `II.PRES.READOUT`, `II.HIST.EFFECTIVE_HISTORICITY`, `II.TAX.MECHANISM_WITNESSES`, `II.CONIC.BLOCK`.

**Définitions et références.**
- Indices abrégés : [CTRL] I1_ρ (10 occurrences, l. 381–396 notamment), H_{ρ} (5), _ρ (3), H_{ρ,I,\mathcal B} (1) : ρ y abrège ρ_X sans convention écrite.
- Polaire : l. 1712, « coordonnées polaires Ψ_j = ρ\,\mathbf e(θ), ρ > 0 », dans une preuve du bloc conique.
- ρ_j : norme initiale (l. 1667, R_j(μ) = λ_{r,w}(μ)ρ_j) ; l'audit V5.16 a conservé R_j pour éviter la quasi-collision avec ρ_j.

**Diagnostic.** [CONSTAT] Dans le volume II seul, aucune ambiguïté de rôle : contextes séparés. [CONSTAT] En lecture conjointe, ρ nu désigne au volume I une résolution (COL-RHO-01) : l'abréviation du volume II renforce cette collision.

**Décisions antérieures applicables.** S3 et S4 (famille ρ du volume I renvoyée à G0.5c–d).

**Contraintes.** r est réservé au rang local d'un Kairos (V5.16) : il n'est pas disponible pour la coordonnée polaire.

**Options.**

| Point | Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|---|
| Abréviation | A1 | Déclarer la convention une fois : « en indice, ρ abrège ρ_X » | 1 site ; préserve les ≈ 19 indices | maintient la proximité avec le ρ du volume I |
| | A2 | Écrire ρ_X dans tous les indices (H_{ρ_X}, I1_{ρ_X}) | lève l'abréviation | ≈ 19 sites ; indices lourds |
| | A3 | Différer à G0.5c, avec COL-RHO-01 | décision conjointe | convention interne non stabilisée en G0.5b |
| Polaire | P1 | Conserver ρ local (preuve) | aucune intervention | homonymie locale |
| | P2 | Renommer la coordonnée polaire (lettre à contrôler contre le registre ; r exclu) | supprime l'homonymie | choix d'une lettre nouvelle |

**Exemple (A1).** À la première occurrence de H_{ρ,I,\mathcal B} (l. 204) : « Dans les indices, ρ abrège ρ_X. »

**Conséquences.** Volume II : 1 site (A1), ≈ 19 (A2) ; P2 : ≈ 5 sites dans une preuve. Volume I : dépend de COL-RHO-01 (G0.5c). Figures, Lean : aucune.

**Dépendances.** COL-RHO-01 (G0.5c) ; S3, S4.

**Occurrences.** Abréviations ≈ 19 ; polaire ≈ 5.

**Proposition argumentée.** A1 et P1 : la convention écrite suffit au volume II ; l'arbitrage conjoint avec le ρ du volume I relève de G0.5c, qui pourra revenir sur A1 si la lecture conjointe l'exige.

**Décision attendue.** (NOT) A1, A2 ou A3 ; P1 ou P2.

---

## B5 — q : nœud candidat et paramètre de protocole

**Identifiants.** COL-Q-02 (N2) ; objets `II.OPAC.SELECTION_MARGIN`, `II.TRANS.PROTOCOL_PARAMETER`, `C.CERT.SECTION_PARAMETER`.

**Définitions et références.**
- Nœud : l. 1265–1290, marge signée mar_q^{(r)} « positive lorsque q est sélectionné par K^* » ; proposition « Premier franchissement de marge » ; remarque « Le cas q = i_r^* est exclu » ; témoin « N = 9 avec q = 7 ». [CTRL] 14 occurrences de q dans les l. 1262–1290.
- Paramètre : l. 1796, q_0 = (ϑ, ε) = (0, 0) ; compagnons (`transmission_profondeur_finie_V2`, `certification_huit_episodes_V2`) : q = (ϑ, ε).

**Diagnostic.** [CONSTAT] Deux objets distincts, dans deux sous-sections éloignées d'environ 500 lignes, toutes deux consacrées à la séparation dans les fibres. Le paramètre q est partagé avec les notes compagnons ; le nœud q est local à un bloc.

**Décisions antérieures applicables.** Aucune.

**Contraintes.** Les nœuds sont notés i, j, i_r^* ; k, ℓ et r sont réservés (V5.16) ; ϑ est réservé au paramètre caché (composante du paramètre q).

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Documenter : mention locale que q désigne, dans ce bloc, un nœud candidat | aucune modification de notation | homonymie conservée (N2) |
| B | Renommer le nœud candidat (lettre de la famille des nœuds, par exemple j_0, à contrôler contre le registre) | bloc local (14 occurrences) ; paramètre q, partagé avec les compagnons, inchangé | figure `margin_first_crossing_N9` peut porter q |
| C | Renommer le paramètre de protocole | — | touche le volume II et deux notes compagnons |

**Disponibilité.** [HYP] j_0 n'a pas été contrôlé contre le registre ; contrôle à faire avant toute décision (plan § 9).

**Exemple (option B).** « mar_q^{(r)} » → « mar_{j_0}^{(r)} » ; « N = 9 avec q = 7 » → « N = 9 avec j_0 = 7 ».

**Conséquences.** Volume II : 14 occurrences (B) ; 1 site (A). Volume I : aucune. Figures : [HYP] `margin_first_crossing_N9.png` (PNG, source non localisée dans le dépôt ; R-G0-04) pourrait porter le libellé q. Lean : aucune. Compagnons : inchangés (A, B).

**Dépendances.** Aucune.

**Occurrences.** 14 (nœud) ; 1 (paramètre, volume II) ; compagnons.

**Proposition argumentée.** L'option A est le changement minimal ; l'homonymie relie deux objets éloignés et de rôles différents. B est préférable si l'auteur juge la proximité thématique gênante, car elle épargne les compagnons ; elle suppose de vérifier la figure.

**Décision attendue.** (NOT) A, B ou C ; si B, lettre retenue après contrôle.

---

## B6 — T : quatre rôles

**Identifiants.** COL-T-01 (N1, DOCUMENTER) ; objets `II.MOR.DYNAMIC_MORPHISM`, `II.KERNEL.ADMISSIBLE_READINGS`.

**Définitions et références.**

| Rôle | Ligne | Écriture |
|---|---|---|
| système cible d'un morphisme | 549 | (f, η) : S → T |
| horizon ou durée | 631, 767, 1175 | h ∈ C²([0,T]; …) ; « durée T = 3 » ; « horizon temporel fini T » |
| ensemble de niveau (lemme orbital) | 773 | T = {x ∈ X : v(x) = c} |
| espace des traces du noyau | 1775–1777 | C ≃ Y_adm × T, T = (\mathbb R^d)^N ; y ↦ \mathcal P_k(T; y) |

**Diagnostic.** [CTRL] Le catalogue relève trois rôles ; un quatrième (ensemble de niveau, l. 773) est local au lemme orbital. [CONSTAT] Seul l'espace des traces est un objet structurant : il apparaît dans \mathcal P_k(T; y), à côté de \mathcal P_k(Σ) où l'argument est une coupe.

**Décisions antérieures applicables.** Aucune.

**Contraintes.** \mathcal T est employé pour \mathcal T_ev (l. 470) ; τ désigne la trace.

**Options.**

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| A | Documenter les quatre rôles ; tous conservés | aucune modification | T structurant (traces) partagé avec des rôles locaux |
| B | Conserver T pour le système cible et l'horizon ; renommer l'espace des traces (glyphe à contrôler contre le registre ; \mathcal T exclu) | lève l'homonymie de l'objet structurant | ≈ 3 sites ; choix d'un glyphe nouveau |
| C | B, et renommer aussi l'ensemble de niveau du lemme orbital | supprime toute homonymie | changement local sans gain de lecture |

**Exemple (option B, indicatif).** T remplacé, aux l. 1775–1777, par un glyphe à arbitrer et à contrôler contre le registre.

**Conséquences.** Volume II : 3 sites (B). Volume I : à rapprocher de la notation de l'espace des traces au volume I en G0.5c (non instruit). Figures : aucune. Lean : [HYP] à vérifier en G0.7 (horizon T de l'annexe A, `T*` de `minExposure`) ; sans effet sur le volume II.

**Dépendances.** G0.5c (espace des traces au volume I).

**Occurrences.** ≈ 10 au total, 3 pour l'espace des traces.

**Proposition argumentée.** L'option A, conforme à l'intervention DOCUMENTER de G0.4. Les rôles sont séparés par leur contexte. B devient utile si G0.5c retient pour le volume I une notation d'espace des traces à aligner.

**Décision attendue.** (NOT) A, B ou C.

---

## B7 — Étiquettes H1–H4 et (H1)–(H5) ; conservations

**Identifiants.** A-G02-06 ; COL-G-01, COL-M-01, COL-PHIV-01 (PRESERVER).

**Définitions et références.**
- H1–H4 : socle de bonne position (l. 91, 102).
- (H1)–(H5) : hypothèses de la note compagnon de transmission ; l. 1792 : « Ses hypothèses (H1)–(H5) ne doivent pas être confondues avec les hypothèses ambiantes H1–H4 du socle hybride introduites plus haut. »
- Conservations : G (groupe du lemme orbital) et G_k (granularités) ; m (nombre d'arêtes, cardinal, m(θ)) ; φ (angles et boucles locales).

**Diagnostic.** [CTRL] Le volume II signale lui-même la distinction des étiquettes (l. 1792). [CONSTAT] Les trois homonymies conservées sont locales à des preuves ou des témoins, sans rôle partagé (G0.4).

**Décisions antérieures applicables.** F1 (N0–N1 sans intervention par défaut ; réemplois légitimes conservés) ; plan § 9 (« Une conservation est aussi une décision »).

**Options.**

| Point | Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|---|
| Étiquettes | E1 | Conserver, avertissement de la l. 1792 suffisant | aucune intervention | proximité typographique (parenthèses) |
| | E2 | Renommer les hypothèses du compagnon | supprime la proximité | touche une note compagnon et sa certification |
| Conservations | K1 | Confirmer la conservation de COL-G-01, COL-M-01, COL-PHIV-01 | décision explicite, conforme au plan | — |
| | K2 | Différer à G0.5d | — | décision triviale reportée |

**Conséquences.** Aucune modification (E1, K1). E2 : compagnon et volume II l. 1792.

**Dépendances.** Aucune.

**Proposition argumentée.** E1 et K1 : l'avertissement existe déjà ; la conservation des réemplois locaux est explicitement prévue.

**Décision attendue.** (EDI) E1 ou E2 ; (NOT) K1 ou K2.

---

## 8. Synthèse des décisions attendues

> *Note de clôture (30/11/2026).* Synthèse historique des recommandations ; les décisions rendues figurent aux §§ 10–18.

| Dossier | Décision principale | Proposition | Type |
|---|---|---|---|
| B0 | statut des notations provisoires ; confirmation des réservations et macros | A | SEM, NOT |
| B1 | désignations des deux fibres d'opacité | B | SEM, NOT |
| B2 | placement, indexation de la l. 300, emplacement de la condition R-G0-20 | P1, I1, R1 | NOT, EDI |
| B3 | usage avant définition de \Hyb_G | B | EDI |
| B4 | convention d'abréviation de ρ_X ; ρ polaire | A1, P1 | NOT |
| B5 | nœud q | A (B en alternative) | NOT |
| B6 | rôles de T | A | NOT |
| B7 | étiquettes H ; conservations | E1, K1 | EDI, NOT |

## 9. Contrôles

| Contrôle | Résultat |
|---|---|
| Sources | [CTRL] volume II inchangé depuis `c74fa04` (`git diff 20ccda3 -- Volume_II` vide) |
| Catalogue | [CTRL] les 10 collisions `intra_II` sont couvertes par B1–B7 (COL-SUPP-01 par B2) |
| Catalogue (révision de clôture) | [CTRL] contrôle corrigé au § 18.3 : 6 collisions `intra_II` et 5 à composante interne couvertes ; 3 composantes internes non couvertes (§ 19) |
| Registre, table, catalogue, références figées | [CTRL] non modifiés par G0.5b |
| Décisions | aucune prise ; aucune notation sélectionnée ; aucune démonstration engagée |

G0.5b s'arrête ici, avant toute décision définitive et avant G0.5c.

---

## 10. Addendum — décision B0 (28 novembre 2026)

### 10.1 Décision de l'auteur

**Adoption comme référentiel notationnel cible, sous réserve des arbitrages internes de G0.5b** (option A).
- Les notations et conventions du volume II, **y compris celles déclarées provisoires**, constituent le référentiel cible de l'harmonisation du corpus.
- Le caractère provisoire des définitions, hypothèses et constructions scientifiques est préservé et documenté.
- Trois plans sont distingués systématiquement : **stabilisation notationnelle**, **détermination sémantique** des objets, **statut scientifique**. Stabiliser une notation ne valide pas l'objet, ne démontre pas ses propriétés et ne lève pas son caractère provisoire.
- La priorité du volume II est méthodologique et notationnelle, non scientifique.
- G0.5b peut modifier des conventions internes du volume II avant leur propagation.
- Aucune identification d'objets distincts ne résulte de l'adoption d'une notation commune ; réserves scientifiques et correspondances candidates inchangées.
- À l'issue de G0.5b, les conventions validées forment le référentiel de travail de G0.5c et G0.5d. Ce référentiel reste révisable par de futurs développements scientifiques, indépendamment de G0.

### 10.2 Application aux sites relevés

| Site | Objet | Notation | Sémantique | Statut scientifique |
|---|---|---|---|---|
| l. 91 | H1–H4 | cible | inchangée | provisoire (regroupement) |
| l. 137 | présentation | cible | inchangée ; non assimilée aux présentations du volume I (S1) | provisoire |
| l. 330 | candidat IWS (C0, C1, C23^{pot}, C4) | cible | inchangée | provisoire |
| l. 448 | distinction historicité / factorisation | sans objet notationnel | inchangée | provisoire (« programme de théorème ») |
| l. 504–506 | \Hyb_{G_0} ⊆ \Hyb_{G_1} | cible, sous réserve de B3 | inchangée | provisoire |
| l. 873 | \mathcal P_k(Σ) | cible, avec mention « notation provisoire » | inchangée | inchangé |

Les macros du préambule (l. 36–45) et les 18 réservations V5.16 relèvent du référentiel cible, sous réserve des dossiers B1–B7.

### 10.3 Effets

- **Registre** (inchangé) : à reporter en G0.5e, trois attributs distincts pour les objets concernés (statut notationnel, sémantique, scientifique).
- **Catalogue, table, réserves** : inchangés.
- **Dossiers B1–B7** : instruits dans ce cadre ; leurs décisions peuvent modifier des conventions internes avant G0.5c.

---

## 11. Addendum — décision B1 (28 novembre 2026)

### 11.1 Décision de l'auteur

Conserver les deux désignations issues de C2, **sans réserver le terme générique** à l'un des deux objets (aucune des options A–D telle quelle : A pour les désignations, sans la réservation de B ou C).
- **Fibre d'opacité complète** : ρ_X^{-1}(y). **Fibre d'opacité admissible au flot** : \mathcal O_y = ρ_X^{-1}(y) ∩ C, fibre de la restriction de ρ_X à C. Objets distincts au registre ; aucune égalité générale.
- « Fibre d'opacité » reste une **désignation générique**. Son emploi sans qualificatif est admis dans une portée locale où l'objet est explicitement identifié et sans ambiguïté. Dans les définitions, les énoncés et les passages mobilisant les deux objets, les désignations complètes sont privilégiées.
- Notations conservées, notamment \mathcal O_y. Aucune propriété topologique ou géométrique supplémentaire n'est postulée.
- L'admissibilité au flot ne se confond pas avec l'accessibilité effective sous une classe d'histoires.

### 11.2 Conséquences éditoriales (relevé, non appliqué)

[CONSTAT] La l. 185 écrit ρ_X^{-1}(s,y_int), qui est ρ_X^{-1}(y) pour y = (s,y_int) : même objet, deux écritures du même argument.

| Ligne | Contexte | Objet | Nature du passage | Lecture sous B1 |
|---|---|---|---|---|
| 185 | « la fibre d'opacité ρ_X^{-1}(s,y_int) contient les états indiscernables » | complète | définition | **désignation complète** (« fibre d'opacité complète ») |
| 194 | « Les fibres d'opacité non vides forment ainsi une partition de chaque fibre d'organisation » | complète | énoncé | **désignation complète** |
| 320 | « le raffinement de l'ensemble des états d'une fibre d'opacité » (définition de \mathcal P_k) | [HYP] admissible (les coupes Σ sont prises dans \mathcal O_y, l. 873), avant la définition de \mathcal O_y (l. 863) | énoncé | **désignation complète** recommandée, avec renvoi ; objet à confirmer par l'auteur |
| 856 | titre « Exploration à profondeur finie des fibres d'opacité » | admissible (défini l. 863) | titre de section | générique admis |
| 865 | « \mathcal O_y := ρ_X^{-1}(y) ∩ C la fibre d'opacité » | admissible | définition | **désignation complète** (« fibre d'opacité admissible au flot ») |
| 909 | « on travaille dans une fibre d'opacité \mathcal O_y à readout fixé » | admissible, explicitement identifiée | preuve | générique admis |
| 1137 | « Équivalence comportementale de Nerode dans une fibre d'opacité » | admissible (x, x' ∈ \mathcal O_y) | définition | **désignation complète** recommandée dans le titre, ou mention de \mathcal O_y |
| 1790 | « L'exploration des fibres d'opacité suppose… » | générique | programme | générique admis |
| 1831 | « une coupe de fibre d'opacité à lecture fixée » | [HYP] admissible (coupe Σ ⊂ \mathcal O_y), objet non identifié explicitement | remarque | à préciser (qualificatif ou \mathcal O_y) |
| 1858 | « des raffinements successifs d'une fibre d'opacité » | générique | question ouverte | générique admis |

Bilan : 5 passages appellent une désignation complète (185, 194, 320, 865, 1137) ; 1 est à préciser (1831) ; 4 gardent le terme générique (856, 909, 1790, 1858).

[CONSTAT] **Admissibilité et accessibilité.** \mathcal O_y intersecte avec C, l'ensemble des états admissibles au flot. L'accessibilité sous une classe d'histoires relève de Reach et Supp (S5) ; l'égalité Supp^{G_1}_{\M}(C) = C, conditionnelle (R-G0-20), n'est pas une accessibilité mutuelle. B1 ne rapproche pas ces deux notions.

### 11.3 Effets

- **Registre** (inchangé) : désignations et terme générique à reporter en G0.5e.
- **Catalogue** : `decision_G05` ajouté à COL-FIB-01 ; N2 conservé comme diagnostic.
- **Réserves** : A-G02-01 arbitrée.
- **Volume I, table, figures, Lean** : aucun effet. [HYP] Les légendes des figures `opacity_*` (PNG) seront vérifiées en G0.7.

---

## 12. Addendum — décision B2 (28 novembre 2026)

### 12.1 Décision de l'auteur

**Conservation des notations existantes et renvoi anticipé vers leur définition** (options P1, I1, R1 du dossier).
- Trois objets conservés : Reach^{flow}_{\mathcal B}(I), Reach^{G_1}_{\mathcal B}(I), Supp^{G_1}_{\mathcal B}(I) ; macros préservées.
- La définition détaillée du support reste après l'introduction des granularités G_0 et G_1 ; celles-ci ne sont pas déplacées pour supprimer un seul renvoi anticipé.
- L. 300 : « Supp = C » devient « Supp^{G_1}_{\M}(C) = C », avec renvoi vers la définition ultérieure et rappel de la condition d'admissibilité des états retenus, notamment des bords gauches.
- **Portée scientifique** : R-G0-20 ouverte ; fermeture de C non imposée ; aucun support à granularité G_0 sans besoin mathématique établi ; la définition de Rep^{max} sur X_s ∩ C est distinguée de l'égalité conditionnelle et n'en dépend pas.
- **Éditorial** : notations indexées dans les définitions et les énoncés ; formes abrégées admises quand I, \mathcal B et la granularité sont fixés dans la portée locale ; contrôle des nouveaux renvois LaTeX en G0.7 (R-G0-21).

### 12.2 Vérifications (lecture seule)

- [CTRL] La section « Granularités d'exécution » (l. 459) et la sous-section « G_1 : flot et bords de cascade » (l. 465) ne portent **aucune étiquette** `\label`. Le volume II en compte 19, dont une seule de section (`sec:opacity-finite-depth`, l. 857). Le renvoi de la l. 300 exigera l'ajout d'une étiquette lors de l'application ; ce point est rattaché à R-G0-21.
- [CONSTAT] Les l. 300–308 ne contiennent qu'une forme abrégée, « \Supp » ; les l. 482–489, seules définitions, sont déjà indexées. La règle des formes abrégées ne touche donc que la l. 300, désormais indexée.
- [CONSTAT] La distinction demandée pour Rep^{max} correspond au recensement du § 19.2 de G0.5a : la définition (« On pose directement », l. 300–308) ne dépend pas de l'égalité ; seule la phrase qui la précède l'invoque.

### 12.3 Proposition éditoriale indicative (non appliquée)

l. 300 : « Dans le régime maximal constitutif, I = C. Sous réserve de l'admissibilité des états retenus à granularité G_1, notamment des bords gauches des cascades, l'invariance d'admissibilité du socle donne \Supp^{G_1}_{\M}(C) = C (définition au § [Granularités d'exécution]). Indépendamment de cette égalité, on pose directement … »

### 12.4 Effets

- **Catalogue** : COL-SUPP-01 annotée ; N4 conservé comme diagnostic historique.
- **Réserves** : A-G02-02 (écriture arbitrée) ; R-G0-20 inchangée ; R-G0-21 étendue au contrôle des renvois introduits par G0.5.
- **Registre, table, manuscrits** : inchangés ; reports en G0.5e, application en G0.7.
- **Dossiers** : B3 (ordre des sections 4 à 6) n'est pas affecté, les granularités restant en place.

---

## 13. Addendum — décision B3 (29 novembre 2026)

### 13.1 Décision de l'auteur

**Conservation des notations et clarification des niveaux d'abstraction.**
- Distinctions conservées : \Hyb, classe des systèmes hybrides satisfaisant les conditions déclarées du socle ; \Hyb_G, catégorie associée à une granularité G ; \Hyb_{G_0} et \Hyb_{G_1}, catégories associées aux granularités correspondantes ; \Hyb_G^{obs}, catégorie observationnelle. Ces notations ne constituent pas une collision à supprimer. Statut provisoire préservé (B0). Macros conservées.
- **Éditorial** : examiner les l. 504–506, où les catégories indexées sont employées avant leur introduction ; privilégier une reformulation portant sur les granularités et les exécutions, avec si nécessaire un renvoi vers la construction catégorique ultérieure ; ne pas déplacer inutilement les développements mathématiques. Cela correspond à l'option B du dossier, complétée au besoin par le renvoi de l'option A ; l'option C (déplacement) est écartée.
- **Portée scientifique** : l'inclusion \Hyb_{G_0} ⊆ \Hyb_{G_1} n'est pas remplacée automatiquement par une inclusion de catégories, un foncteur, une projection ou une construction quotient ; la nature exacte de la relation reste à établir ; vérifier que la reformulation ne supprime aucune hypothèse nécessaire ; R-G0-15 maintenue ; aucune démonstration engagée.
- **Conséquences** : A-G02-07 distingue désormais le problème éditorial de la question catégorique ; consignation sans modification des manuscrits, du registre ni de la table.

### 13.2 Vérifications (lecture seule)

- [CTRL] \Hyb apparaît en quatre lieux du volume II : l. 99–101 (définition de la classe), l. 332 (C0 : S ∈ \Hyb), l. 504–506 (inclusion), l. 569 (catégories \Hyb_G et \Hyb_G^{obs}). Aucune occurrence au volume I, dans les notes `NOTES_V5_17.md`, dans les preuves compagnons ni dans iws-lean.
- [CTRL] \Hyb_{G_0}, \Hyb_{G_1} et l'inclusion n'ont **aucun usage ultérieur** : aucun énoncé ni aucune preuve du volume II ne s'appuie sur elles. La reformulation ne peut donc supprimer une hypothèse d'un résultat ultérieur ; elle doit seulement conserver la phrase de la l. 504 et le caractère « provisoire ».
- [CONSTAT] « Flèche G_0 » n'a pas de définition explicite avant la l. 504 : seules les conditions G_1 sont écrites (l. 492–502), et G_0 est décrit par ses exécutions (l. 463). L'argument de la l. 504 porte sur l'application d'états.
- [CONSTAT] Les morphismes (f,η) des l. 545–567 portent en outre un transport d'histoires η et la préservation des exécutions « avec les conventions propres à G_0 ou G_1 ». [HYP] Le passage de G_0 à G_1 de cette dernière condition est l'hypothèse implicite dont dépend l'inclusion ; non vérifié. Ce point et la nature de la relation sont consignés dans la **réserve de recherche R-G0-22**, A-G02-07 ne les documentant qu'au titre d'un résidu.
- [CONSTAT] C0 (l. 332) emploie \Hyb (classe) : la reformulation ne la touche pas ; R-G0-15 reste attachée à l'appartenance du noyau.

### 13.3 Proposition éditoriale indicative (non appliquée)

l. 504–506 : « Une flèche G_0 préserve chaque état de la cascade ; elle induit donc une flèche G_1 au sens ci-dessus. La traduction de cette remarque au niveau des catégories ambiantes est discutée après leur construction (§ [Morphismes dynamiques]). » Puis, après la l. 569 : « La remarque de la section des granularités donne provisoirement \Hyb_{G_0} ⊆ \Hyb_{G_1} ; sa nature exacte (en particulier le passage de G_0 à G_1 de la préservation des exécutions) n'est pas établie ici. » Le renvoi exigera une étiquette sur la section « Morphismes dynamiques, observationnels et histoires » (l. 545), qui n'en porte pas ; point rattaché à R-G0-21.

### 13.4 Effets

- **Catalogue** : COL-HYB-01 annotée ; N1 maintenu.
- **Réserves** : A-G02-07 (volet éditorial arbitré, volet catégorique renvoyé) ; nouvelle réserve de recherche R-G0-22 ; R-G0-15 inchangée.
- **Registre, table, manuscrits** : inchangés ; reports en G0.5e, application en G0.7.

---

## 14. Addendum — décision B4 (29 novembre 2026)

### 14.1 Décision de l'auteur

**Conservation des notations existantes et déclaration explicite de leur portée** (options A1 et P1 du dossier).
- **Lecture** : ρ_X et ρ_int conservés. Déclarer, près de la première utilisation dans les propriétés indexées, que ρ employé comme indice de lecture abrège ρ_X ; la convention n'identifie pas ρ_X à sa composante interne ρ_int ; vérifier avant application que les occurrences relèvent de la convention ; conserver H_ρ, I1_ρ et les autres formes indexées conformes.
- **Polaire** : ρ et ρ_j conservés dans le bloc conique, comme réemploi local légitime, de type et de portée distincts ; pas de renommage en r ; pas de nouvelle notation sans ambiguïté effective.
- **Catalogue** : COL-RHO-05 (convention documentée) et COL-RHO-06 (usages polaires conservés) ; diagnostics historiques N1 maintenus, distingués de leur résolution documentaire.
- **Périmètre** : COL-RHO-01 non arbitrée ; aucun préjugé sur le symbole de la résolution d'observation du volume I ni de ses objets dérivés ; arbitrage intervolumes en G0.5c.

### 14.2 Vérifications (lecture seule)

- [CTRL] **Occurrences indexées** : 19 dans le volume II (H_\rho : 3 ; H_{\rho,…} : 6 ; I1_\rho : 10), toutes entre les l. 204 et 624, soit exactement les 19 occurrences rattachées à COL-RHO-05 par son sélecteur. Chacune relève de la convention : les définitions de H_{ρ,I,\mathcal B} (l. 204–215), de H_ρ^{s,ord} (l. 260–268) et des témoins I1_ρ^F, I1_ρ^D, I1_ρ^{K^*} (l. 389–405) sont toutes écrites avec ρ_X(x_1) = ρ_X(x_2) ; H_ρ^{max}, H_ρ^{s,ord,max} et les mentions des l. 334, 358–359 et 624 en dérivent.
- [CTRL] **Première utilisation** : l. 204 (H_{ρ,I,\mathcal B}), après la définition de ρ_X (l. 143) ; c'est le site naturel de la déclaration.
- [CONSTAT] **Non-identification à ρ_int** : la ligne structurelle de la taxonomie (I2^F, I2^D, I2^{K^*}, l. 418–432) est écrite avec ρ_int et π_s, **sans** indice ρ ; la convention ne l'atteint pas. Les objets propres à ρ_int portent l'indice complet (R_x^{ρ_int}, l. 292–366).
- [CTRL] **Polaire** : ρ aux l. 1712, 1715–1716, 1736–1737 ; branches ρ_± (l. 1739) ; ρ_j (norme initiale, l. 1667). Tous dans la preuve du bloc conique (13 occurrences de COL-RHO-06).
- [CONSTAT] **Occurrence non couverte** : l. 440, dans un contre-exemple de la taxonomie, « \dot x = (1,0), ρ(x) = max(0, x_1 − x_2)^3 », suivi de « \dot r = 3 r^{2/3} ». ρ y est une lecture **générique locale** d'un exemple dans ℝ², non l'abréviation de ρ_X en indice ; r y désigne la valeur lue, alors que r est réservé au rang local d'un Kairos (V5.16). Cette occurrence (niveau 0, hors indice) n'est rattachée à **aucune** collision du catalogue et n'entre ni dans la convention A1 ni dans le bloc polaire. [HYP] Elle relève d'un réemploi local de même nature que COL-RHO-06 ; non arbitré, soumis à l'auteur.

### 14.3 Proposition éditoriale indicative (non appliquée)

l. 204, avant ou après la définition : « Dans les indices des propriétés de lecture (H_ρ, I1_ρ, …), ρ abrège ρ_X ; il ne désigne pas la composante interne ρ_int, dont les objets portent l'indice complet. »

### 14.4 Effets

- **Catalogue** : COL-RHO-05 et COL-RHO-06 annotées ; N1 maintenus comme diagnostics historiques.
- **Réserves** : aucune nouvelle ; COL-RHO-01 renvoyée à G0.5c.
- **Registre, table, manuscrits** : inchangés ; reports en G0.5e, application en G0.7.

---

## 15. Addendum — décision de principe B5 (29 novembre 2026)

### 15.1 Décision de l'auteur

**Préserver le paramètre de protocole et renommer localement le nœud** (option B du dossier).
- q et q_0 conservés pour le paramètre de protocole ; notations des compagnons préservées (q = (ϑ, ε)).
- Le nœud désigné par q dans le bloc du premier franchissement reçoit un indice local distinct.
- **Symbole** : examiner prioritairement j ; le retenir s'il est disponible et sans ambiguïté ; sinon présenter des alternatives argumentées avant validation définitive.
- **Périmètre** : occurrences sémantiquement rattachées au nœud seulement ; aucun remplacement global de q ; énoncés, hypothèses et démonstrations inchangés ; compagnons et dépôts connexes intacts.
- **Catalogue** : N2 de COL-Q-02 conservé ; résolution notationnelle documentée après validation de l'indice ; COL-Q-01 non préjugée.

### 15.2 Vérifications (lecture seule)

- [CTRL] **Occurrences du nœud** : **17** (et non 14, estimation du dossier), toutes dans la sous-section « Premier franchissement d'une marge de décision » : l. 1262 (4), 1265 (4), 1268 (1), 1273 (2 : \operatorname{mar}_q^{(r)} dans l'énoncé encadré), 1279 (3, preuve), 1283 (1, remarque « q = i_r^* »), 1286 (2, « q = 7 » et « que q devienne »). Toutes désignent le même nœud.
- [CTRL] **Paramètre** : 3 occurrences au volume II (q_0, l. 1796, 1827, 1831), hors du bloc ; aucune autre occurrence de q. Le renommage local ne les touche pas.
- [CTRL] **Légende de la figure** `margin_first_crossing_N9` (l. 1291) : elle écrit « τ_7 », sans q. [HYP] L'image PNG peut porter le libellé q ; non vérifiable (source non localisée, R-G0-04).
- [CTRL] **Disponibilité de j : indisponible.**
  - Dans le bloc même, j est la variable liée des autres nœuds : « toutes les traces τ_j, j ≠ q » (l. 1262), « tous les candidats j ≠ q » (l. 1279). Remplacer q par j donnerait « j ≠ j ».
  - Le lemme invoqué (« le lemme précédent », l. 1262) est le lemme « Transport de la différence cachée avant séparation », qui quantifie « pour tout nœud j » (l. 1218).
  - Renommer à la place la variable liée sortirait du périmètre (lemme de la l. 1218, notations voisines) : écarté.
- [CTRL] **Autres lettres et indices de la portée** :
  - i : nœud générique et indice des pressions (P_i, l. 626, 1321) ; i_r^*, i_k^* : déclencheur (i_r dans la certification).
  - m_r : nombre d'arêtes échangées ; d_r : degré du déclencheur ; r, k, ℓ : réservés (V5.16) ; K : nombre de Kairos (« K = 7 »).
  - p : dimension du paramètre (Ω ⊂ (S^1)^p, l. 1523, 1607) ; a_j, s_j : coefficients (l. 1554–1572) ; b_{j,w} : translation (l. 1667) ; u : protocole (u ∈ \mathcal U_4) ; ϑ : paramètre caché.
  - τ_0 : trace du nœud 0 (l. 1243, 1254, sous-section précédente) ; τ_\star : trace de référence (l. 1545–1727).
  - Les nœuds numérotés (0, 1, 3, 4, 5, 6, 7) sont écrits par leurs valeurs, sans lettre.
- [CTRL] Aucune occurrence au volume II de j_0, \tilde j, \hat\jmath, \bar j, j^\circ ni de j_{\mathrm{…}}.

### 15.3 Alternatives argumentées (à valider)

| Option | Écriture type | Avantages | Inconvénients |
|---|---|---|---|
| **J0** | \operatorname{mar}_{j_0}^{(r)} ; « τ_j, j ≠ j_0 » ; « j_0 = i_r^* » ; « j_0 = 7 » | reste dans la famille des nœuds (j) ; « j ≠ j_0 » est une écriture usuelle qui distingue le nœud fixé de la variable liée ; aucune occurrence existante | l'indice 0 évoque, dans la sous-section précédente, la trace τ_0 du nœud 0 et, plus loin, le point de base q_0 ; « τ_{j_0} » reste typographiquement distinct de « τ_0 » |
| **JD** | j décoré : \hat\jmath (ou \tilde j, j^\circ) ; « j ≠ \hat\jmath » | famille j ; aucun indice numérique ; aucune occurrence existante | décoration lourde en indice (\operatorname{mar}_{\hat\jmath}^{(r)}) ; \tilde est déjà employé sur A (\widetilde A, l. 767) et ^\star/^* sont pris par le déclencheur et la trace de référence |
| **JP** | indice descriptif : j_{\mathrm p} (nœud perturbé) ; « j ≠ j_{\mathrm p} » | auto-documenté (le texte parle de « trace perturbée », l. 1283) | indice composé lourd dans \operatorname{mar}^{(r)}_{j_{\mathrm p}} ; la lettre p est employée pour la dimension du paramètre (l. 1523, 1607), sans risque de rôle mais avec proximité visuelle |
| **Autre lettre** | — | — | [CTRL] les lettres usuelles de la portée sont prises (voir § 15.2) ; une lettre hors famille romprait la convention des nœuds (i, j, i_r^*) |

**Recommandation.** J0 : elle conserve la convention des nœuds, produit l'écriture la plus courante (« j ≠ j_0 ») et ne crée aucune ambiguïté de rôle dans le bloc ; la proximité avec τ_0 et q_0 est visuelle, non sémantique. JD est l'alternative si l'auteur veut éviter tout indice numérique.

### 15.4 Effets

- **Catalogue** : COL-Q-02 annotée (principe) ; N2 conservé ; résolution notationnelle à documenter après validation.
- **Réserves** : aucune nouvelle ; R-G0-04 (figure) déjà ouverte.
- **Registre, table, manuscrits, compagnons** : inchangés ; reports en G0.5e après validation, application en G0.7.

### 15.5 Arbitrage notationnel définitif (30 novembre 2026)

**Notation retenue : j_0** (option J0).
- q et q_0 conservés pour le paramètre de protocole ; j_0 désigne le nœud particulier du bloc ; j reste la variable de parcours des autres nœuds.
- À la première déclaration (l. 1262), préciser que j_0 désigne un nœud fixé et que son indice ne présume pas sa numérotation dans le réseau. [CONSTAT] Cette précision est utile : le témoin associé prend j_0 = 7, et la sous-section précédente emploie τ_0, trace du nœud 0 (l. 1243, 1254).
- Renommage limité aux 17 occurrences des l. 1262–1286 ; quantificateurs, hypothèses, indices et preuves préservés ; écritures conservées notamment j ≠ j_0, τ_{j_0}, \operatorname{mar}_{j_0}^{(r)}.
- COL-Q-02 : résolution notationnelle documentée ; N2 conservé comme diagnostic historique.
- Figure PNG `margin_first_crossing_N9` : vérification reportée à G0.7 (R-G0-04). Manuscrits et compagnons inchangés.

**Proposition éditoriale indicative (non appliquée)**, l. 1262 : « Considérons deux états d'une même fibre qui ne diffèrent initialement que par la trace d'un nœud fixé j_0 (l'indice ne renvoie pas à la numérotation des nœuds). Tant qu'ils suivent le même chemin structurel, le lemme précédent implique que toutes les traces τ_j, j ≠ j_0, restent identiques… »

---

## 16. Addendum — décision B6 (30 novembre 2026)

### 16.1 Décision de l'auteur

**Option A, complétée par un réexamen intervolumes.**
- Quatre usages de T conservés : système cible d'un morphisme ; horizon ou durée ; ensemble de niveau de la proposition orbitale ; espace des traces du noyau. Les trois premiers sont des réemplois légitimes, dont le type et le contexte suffisent à fixer le sens.
- T = (ℝ^d)^N conservé comme notation cible actuelle (B0) ; réexamen en G0.5c après instruction de la correspondance avec le volume I ; aucune identité présumée entre les espaces de traces des deux volumes.
- **Catalogue et registre** : COL-T-01 maintenue en N1, intervention documentaire ; catalogue courant complété par le quatrième rôle (l. 773), sans modifier la référence figée ; vérifier l'existence d'une entrée locale au registre.
- **Périmètre** : aucun renommage ; aucune propriété géométrique nouvelle ; aucune généralisation de la décomposition du noyau à la classe IWS ; identifiants Lean préservés.

### 16.2 Vérifications (lecture seule)

- [CTRL] **Répartition des occurrences de T nu au volume II** :
  - système cible : l. 549 (et l'indice _T des objets de la cible : \bar γ_T, ρ_{X,T}, r_{s,T}, C_T, \M_T, ε_T, l. 494–559) ;
  - horizon ou durée : l. 631–649 (boucle h ∈ C²([0,T]; …)), 767 (« durée T = 3 »), 1175 (« horizon temporel fini T ») ;
  - ensemble de niveau : l. 773 (définition), 781, 785 (deux fois), et l. 790 (« le niveau critique T », dans la discussion qui suit la proposition, même rôle) ;
  - espace des traces : l. 1775–1777.
- [CONSTAT] Le rôle d'ensemble de niveau déborde la proposition d'une ligne (l. 790) ; la portée locale reste la proposition et son commentaire immédiat (l. 769–790).
- [CTRL] **Registre** : aucune entrée existante ne couvre la proposition « Obstruction orbitale à une sélection équivariante » (l. 769–788). L'entrée voisine `II.SYM.GRAPH_AUTOMORPHISMS` commence à la l. 792 ; COL-G-01 cite « G (groupe du lemme orbital) » sans objet du registre associé. [HYP] Un **complément documentaire** (mention de portée locale rattachée à COL-T-01 et COL-G-01), plutôt qu'un nouvel objet structurant, suffit ; report en G0.5e, registre inchangé ici.
- [CONSTAT] La proposition introduit aussi un X local (« Soit X un ensemble fini », l. 770), distinct de l'espace \X des états ; même nature de réemploi local, non catalogué, non arbitré.
- [CTRL] **Catalogue** : COL-T-01 complétée dans `notations/collisions.yaml` (symbole ajouté, champ `complement_post_G04`) ; `G0_04_collisions/reference_F/` inchangée.

### 16.3 Effets

- **Catalogue** : COL-T-01 annotée et complétée ; N1, DOCUMENTER.
- **Registre, table, manuscrits, Lean** : inchangés ; complément documentaire en G0.5e ; réexamen de l'espace des traces en G0.5c.

---

## 17. Addendum — décision B7 (30 novembre 2026)

### 17.1 Décision de l'auteur

**Options E1 et K1.**
- H1–H4 (socle hybride) et (H1)–(H5) (note compagnon de transmission) conservées ; avertissement de la l. 1792 préservé ; désignation qualifiée de la famille dans les renvois extérieurs à leur portée locale ; pas d'assimilation ; statuts scientifiques préservés (B0) ; aucune renumérotation, compagnons intacts.
- COL-G-01, COL-M-01, COL-PHIV-01 : conservation explicitement confirmée ; niveaux historiques N0–N1 maintenus ; aucun renommage.
- A-G02-06 : résolution documentaire consignée.

### 17.2 Vérifications (lecture seule)

- [CTRL] Au volume II, H1–H4 n'apparaissent qu'aux l. 91 (« regroupées provisoirement sous les noms H1--H4 ») et 102 (définition de \Hyb) ; (H1)–(H5) qu'à la l. 1792, dans la phrase d'avertissement. Aucune étiquette individuelle H_k n'est citée ailleurs : aucun renvoi actuel du manuscrit n'exige de qualification.
- [CTRL] Les compagnons emploient (H1)–(H5) dans leur portée propre (transmission l. 37–48 ; certification l. 18, 34–35, 49). Le volume I n'emploie aucune des deux familles.
- [CONSTAT] `Volume_II/NOTES_V5_17.md` (l. 15–16) cite « (H1)–(H5) » et « (H2) » sans qualification explicite, le contexte immédiat (l. 14) renvoyant à la note compagnon. [HYP] C'est le seul renvoi extérieur à une portée locale relevé ; sa qualification relèverait de la règle B7 si l'auteur range ce fichier parmi les textes concernés ; non modifié.

### 17.3 Effets

- **Catalogue** : COL-G-01, COL-M-01, COL-PHIV-01 annotées ; niveaux inchangés.
- **Réserves** : A-G02-06 résolue documentairement.
- **Registre, table, manuscrits, compagnons, dépôts connexes** : inchangés.

---

## 18. Clôture de G0.5b (30 novembre 2026)

### 18.1 Validation et compléments documentaires

Les huit arbitrages B0 à B7 sont **définitivement validés**. Compléments consignés (`CLOTURE-G05b`) :
- **B0.** La qualification « notation provisoire » de \mathcal P_k(Σ) (l. 873, « on note provisoirement ») relève du **statut notationnel**, non du statut scientifique. L'attribution de l'entrée B0 du journal est corrigée ; l'attribution initiale est conservée dans le champ `correction_cloture_G05b`. Le tableau du § 10.2 (« inchangé » pour le statut scientifique) était déjà conforme.
- **B1.** La lecture de la l. 320 comme **fibre d'opacité admissible au flot** (\mathcal O_y) est confirmée ; l'hypothèse du § 11.2 est levée pour ce site. Le contrôle d'identification de l'objet de la l. 1831 est maintenu (application en G0.7).
- **B4.** Usages locaux de ρ et r à la l. 440 (contre-exemple de la taxonomie) : conservation, N0, sans renommage (`DEC-01`).
- **B5.** j_0 et les 17 occurrences des l. 1262–1286 définitivement confirmés.
- **B6.** X, G et T conservés dans la portée locale de la proposition orbitale et de son commentaire immédiat (l. 769–790) ; portée documentée en G0.5e, sans création d'objets structurants ; X local de niveau N0 (`DEC-02` à `DEC-04`).
- **B7.** `NOTES_V5_17.md` inclus dans le périmètre documentaire de la convention de qualification des familles d'hypothèses ; application en G0.7.

### 18.2 Découvertes postérieures à G0.4

Documentées dans le catalogue courant, liste `decouvertes_post_G04` de `notations/collisions.yaml`, sans modification de `G0_04_collisions/reference_F/` ni des niveaux des collisions :

| Id | Lignes | Symbole | Niveau | Rattachement |
|---|---|---|---|---|
| DEC-01 | 440–446 | ρ, r (contre-exemple) | N0 | aucun ; conservé |
| DEC-02 | 773–790 | T (ensemble de niveau) | N1 | COL-T-01 (quatrième rôle) |
| DEC-03 | 770–790 | X (ensemble fini) | N0 | aucun ; conservé |
| DEC-04 | 769–790 | G (groupe) | N1 | COL-G-01 |
| DEC-05 | 1458–1481 | ε ∈ {−, +} (indice de côté) | à arbitrer | COL-EPS-01 (dossier B8) |

### 18.3 Contrôles de clôture

- [CTRL] **Cohérence** : journal (18 entrées) ; objets cités présents au registre ; collisions citées présentes au catalogue ; 29 collisions portent `decision_G05` ; réserves citées présentes dans `RESERVES.md` ; addenda §§ 10–18 et `STATUS.md` alignés.
- [CTRL] **Réserves** : R-G0-15, R-G0-20, R-G0-22 et l'ensemble des réserves scientifiques restent ouvertes.
- [CTRL] **COL-H-01** (étiquettes H1–H4 / (H1)–(H5), anomalie A-G02-06) n'avait pas été annotée par B7, qui la tranche pourtant ; la décision B7 y est rattachée, N2 conservé, la proposition historique de renommage étant maintenue comme diagnostic.
- [CTRL] **Complétude interne au volume II : non satisfaite.** Les collisions dont l'arbitrage ou la justification désigne une composante interne au volume II sont 14 (dont COL-G-01, COL-M-01, COL-PHIV-01, famille F12) ; 11 sont arbitrées. Trois composantes internes n'ont reçu **aucun** arbitrage explicite : COL-EPS-01 (`notationnel_interne_II`), COL-D-01 et COL-DELTA-01 (justification « décision interne au volume II » / « ambiguïté interne au volume II »). Elles sont instruites au § 19.
- [CTRL] **Non-régression** : 37 tests OK ; `check_regression.py` exit 0 ; registre identique à `reference_305` ; table identique à `reference_E` ; `reference_F` intacte ; sources, figures, compagnons et dépôts connexes inchangés.

**Conséquence.** L'autorisation de commit étant subordonnée à la réussite des contrôles, **aucun commit n'est effectué** et G0.5c n'est pas ouverte tant que l'auteur n'a pas statué sur B8 (arbitrage, ou renvoi explicite à G0.5c).

---

## 19. Dossier complémentaire B8 — composantes internes résiduelles (ε, D, Δ)

**Identifiants.** COL-EPS-01 (N2), COL-D-01 (N2), COL-DELTA-01 (N2) ; découverte DEC-05.

### 19.1 ε et \epsilon (COL-EPS-01)

| Rôle au volume II | Lignes | Écriture | Portée |
|---|---|---|---|
| unité du monoïde des histoires | 108, 559 | (\M, ·, ε) ; η(ε_S) = ε_T | socle ; même usage au volume I (cohérent) |
| indice de côté (**non catalogué en G0.4**) | 1458–1481 | ε ∈ {−, +} ; J_r^ε, n_r^ε, ν_r^ε, B_r^ε | proposition de borne locale |
| paramètre de déformation | 1796–1798 | q_0 = (ϑ, ε) = (0, 0) ; γ_1 = ε\bar γ, λ = ε\bar λ | sous-section V5.17 ; compagnons q = (ϑ, ε) (préservés par B5) |
| écart local (\epsilon) | 1716–1742 (6) | ξ, \epsilon = ρ m(θ), ρ ℓ(θ) + O(ρ²) | preuve du bloc conique |

[CONSTAT] Trois rôles de \varepsilon, de types distincts (élément d'un monoïde, signe, réel), dans des sections éloignées ; \epsilon est un glyphe voisin dans une preuve. [CONSTAT] B5 a déjà préservé q = (ϑ, ε) dans les compagnons : renommer le paramètre de déformation est exclu de fait.

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| EA | Conserver les quatre usages ; documenter (unité, signe local, paramètre de déformation, \epsilon local) | aucune modification ; cohérent avec B5 | homonymie conservée (N2 historique) |
| EB | EA, et écrire l'indice de côté par l'exposant ± (J_r^±, n_r^±, ν_r^±, B_r^±) | supprime le rôle « signe » sans lettre nouvelle | 19 occurrences (l. 1458–1481) |
| EC | Renommer l'unité du monoïde | — | contraire à la cohérence avec le volume I ; exclu |

**Recommandation.** EA ; EB si l'auteur juge la lecture « côté ε » gênante dans une section qui emploie aussi ϑ et la déformation.

### 19.2 D (COL-D-01, composante interne)

[CTRL] Au volume II, D est l'ensemble de saut du socle (l. 78) et son instance du noyau (l. 626, D = {x : ∃ i, P_i ≥ Θ}, même objet, arbitrage E5 de G0.3) ; D_{(φ,μ)} est une différentielle, une seule occurrence (l. 1709, J := D_{(φ,μ)}Ψ_j(φ_*, μ_*)).

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| DA | Conserver D_{(φ,μ)} comme réemploi local (indice discriminant) | 1 occurrence ; aucune modification | proximité avec l'ensemble de saut |
| DB | Écrire la différentielle par un opérateur droit (\mathrm D_{(φ,μ)}) | lève la proximité | 1 site ; convention typographique nouvelle |

**Recommandation.** DA. Le volet intervolumes (délai D, domaines D de J–K, matrice D_r du compagnon) relève de G0.5c.

### 19.3 Δ (COL-DELTA-01, composante interne)

[CTRL] Δτ_h (l. 643–649) : incrément antisymétrique écrit par la boucle h, déclaré l. 649 ; Δτ_j (l. 1220–1234) : différence entre deux exécutions au nœud j ; Δ_{j,w}^{(r)} (l. 1669–1770) : discriminant ; S_Δ (l. 601) : renvoi à la variété homogène du volume I. [CONSTAT] Δτ_h et Δτ_j suivent le même schéma avec un indice de type différent (boucle / nœud) ; les deux désignent des différences de traces.

| Option | Contenu | Avantages | Inconvénients |
|---|---|---|---|
| ΔA | Conserver ; documenter que l'indice de Δτ_• désigne une boucle (h) ou un nœud (j) | aucune modification ; la l. 649 déclare déjà Δτ_h | schéma partagé |
| ΔB | Qualifier Δτ_j comme différence entre exécutions (par exemple Δ^{(1,2)}τ_j) | lève le partage de schéma | lemme et preuve (≈ 4 sites) ; notation plus lourde |

**Recommandation.** ΔA. Le volet intervolumes (variété homogène, période, délai) relève de G0.5c.

### 19.4 Décision attendue

Pour chacun des trois points : (NOT) arbitrage interne (EA/EB, DA/DB, ΔA/ΔB), ou renvoi explicite de la composante interne à G0.5c, où elle serait traitée avec le volet intervolumes de la même collision. Aucune démonstration ; aucun manuscrit modifié.

---

## 20. Addendum — décision B8 (30 novembre 2026)

**Options EA, DA et ΔA**, limitées aux composantes internes au volume II ; volets intervolumes à instruire en G0.5c ; niveaux historiques conservés.
- **COL-EPS-01 (EA)** : quatre usages conservés (unité du monoïde, paramètre de déformation, indice de côté dans {−, +}, \epsilon écart local du bloc conique) ; types, portées et contextes documentés ; la distinction ne repose pas sur la seule différence typographique entre \epsilon et \varepsilon ; indice de côté conservé, y compris pour la quantification commune aux deux côtés ; 19 occurrences découvertes après G0.4 documentées (DEC-05) ; compagnons préservés (B5).
- **COL-D-01 (DA)** : D (ensemble de saut) et D_{(φ,μ)} (différentielle locale) conservés ; aucun renommage.
- **COL-DELTA-01 (ΔA)** : Δτ_h (incrément de trace écrit par une boucle) et Δτ_j (différence de trace entre deux exécutions en un nœud) conservés ; schéma cohérent reconnu sans identification des objets ; aucune relation algébrique postulée.

---

## 21. Contrôle de couverture final (30 novembre 2026)

**Méthode.** [CTRL] Toutes les collisions du catalogue courant comportant un usage au volume II (objet `II.*`, sélecteur ou clé ambiguë `volII`), quelle que soit leur portée : **47** collisions. Pour chacune, la composante interne (au moins deux rôles distincts au volume II) a été vérifiée dans le manuscrit, en lecture seule, et distinguée du volet intervolumes. Une collision dont seule la composante interne est arbitrée n'est **pas** tenue pour résolue : son volet intervolumes reste ouvert.

| Collision | Portée | Niveau | Composante interne au vol. II | Décision interne | Volet intervolumes |
|---|---|---|---|---|---|
| COL-RHO-01 | inter | N3 | aucune (ρ_X et sa composante ρ_int : un même objet et sa composante) | — | S3, S4 (famille ρ du vol. I) ; symbole de la résolution : **G0.5c** |
| COL-RHO-04 | inter | N1 | aucune (ρ_sp au vol. I seulement) | — | conservée N1 (G0.4, F1) |
| COL-RHO-05 | intra_II | N1 | ρ abrégé de ρ_X en indice | B4 (A1) | renforce COL-RHO-01 : **G0.5c** |
| COL-RHO-06 | intra_II | N1 | ρ, ρ_j polaires | B4 (P1) | aucun |
| COL-X-01 | inter | N4 | aucune | — | S1 ; notation de 𝔛 : **G0.5c** |
| COL-X-02 | inter | N2 | X_s, X_A (fibres) / X local de la proposition orbitale (DEC-03) | Clôture G0.5b (B6 : X local N0) | X_A au livre II : **G0.5c** |
| COL-PRES-01 | inter | N3 | aucune | — | S1 (terme) ; désignation : **G0.5c** |
| COL-FIB-01 | intra_II | N2 | fibre complète / admissible | B1 | aucun |
| COL-O-01 | inter | N0 | \mathcal O_y / O(·) de Landau (l. 1636–1742) | **conservation par défaut F1 (N0, PRESERVER), non réexaminée en G0.5b** | aucun |
| COL-SIG-01 | inter | N3 | aucune | — | **G0.5c** |
| COL-OME-01 | inter | N3 | aucune | — | S2 (portée) ; notation : **G0.5c** |
| COL-PHI-01 | inter | N2 | aucune | — | **G0.5c** |
| COL-VTH-01 | inter | N3 | aucune (ϑ du paramètre caché et de q=(ϑ,ε) : même objet) | — | **G0.5c** |
| COL-SSTRUCT-01 | inter | N2 | aucune | — | **G0.5c** |
| COL-RESP-01 | inter | N2 | R_x^{ρ_int} réponse (l. 292–366) / R_j(μ) rayon (l. 1664–1754, choix V5.16) / R_y réflexion (l. 1211), R_j et R_y non catalogués | **non arbitrée** | S4 ; notation : **G0.5c** |
| COL-RESP-02 | inter | N1 | aucune | — | S4 (DOCUMENTER) ; documentation en G0.5e |
| COL-EQ-01 | inter | N2 | aucune | — | **G0.5c** (terme « Nerode ») |
| COL-EQ-02 | inter | N2 | aucune | — | N2 maintenu (clôture G0.5a) ; **G0.5c** |
| COL-HIST-01 | inter | N3 | titre non qualifié « historicité structurelle » (l. 571) pour H^{s,ord} | **non arbitrée** | terme : **G0.5c** |
| COL-DEPTH-01 | inter | N3 | ℓ indice de coordonnées (z_ℓ, l. 1531–1533) / ℓ(θ), ℓ_± (l. 1716–1748) | **non arbitrée** (S6 ne porte que sur les profondeurs) | S6 ; termes : **G0.5c** |
| COL-K-01 | inter | N2 | k profondeur / k indice du dernier Kairos (i_k^*, t_k^*, τ^{(k)}, l. 1306–1351), conforme à la convention déclarée l. 1298 (r = k au dernier Kairos) | **non arbitrée** | **G0.5c** |
| COL-R-01 | inter | N2 | r rang / r_s = pr_1 (l. 145–175, 530–532, 1892–1896, non catalogué) / r du contre-exemple (DEC-01) | r de la l. 440 : clôture G0.5b ; **r_s non arbitré** | **G0.5c** |
| COL-C-01 | inter | N2 | aucune | — | **G0.5c** |
| COL-D-01 | inter | N2 | D ensemble de saut / D_{(φ,μ)} | B8 (DA) | délai, domaines, matrice D_r : **G0.5c** |
| COL-DCAL-01 | inter | N2 | aucune | — | **G0.5c** |
| COL-Q-02 | intra_II | N2 | nœud / paramètre | B5 (j_0) | COL-Q-01 : **G0.5c** |
| COL-A-01 | inter | N2 | A adjacence / A « paire miroir » (l. 1206, 1211) | **non arbitrée** | **G0.5c** |
| COL-CHI-01 | inter | N2 | aucune | — | S2 ; **G0.5c** |
| COL-S-02 | inter | N2 | s ∈ \Sstruct / s_i, s_j (norme carrée locale, l. 1549–1622, réservée V5.16) | **non arbitrée** | **G0.5c** |
| COL-THETA-01 | inter | N2 | θ angles : action-angle (l. 598), θ_r(u) (l. 1243–1254), polaire (l. 1710–1748) | **non arbitrée** | S2 (trace / horloge) ; notation : G0.5d |
| COL-U-01 | inter | N3 | aucune (u entrée ; u ∈ \mathcal U_4 protocole d'entrée) | — | **G0.5c** |
| COL-V-01 | inter | N1 | aucune | — | conservée N1 (G0.4, F1) |
| COL-EPS-01 | inter | N2 | unité / déformation / côté ε ∈ {−,+} / \epsilon | B8 (EA) | terme croisé, approximation : **G0.5c** |
| COL-DELTA-01 | inter | N2 | Δτ_h / Δτ_j | B8 (ΔA) | variété homogène, période, délai : **G0.5c** |
| COL-CAL-01 | inter | N2 | aucune | — | **G0.5c** |
| COL-E-ALPH-01 | inter | N2 | aucune | — | **G0.5c** |
| COL-SYN-05 | inter | N1 | K opérateur de saut / K = 7 nombre de Kairos (l. 1286) / K = B − B′ différence locale de preuve (l. 674–685), non catalogués | **non arbitrée** | **G0.5c** |
| COL-SYN-06 | inter | N2 | aucune | — | S1, E3 ; notation : **G0.5c** |
| COL-SYN-07 | inter | N1 | i_r^* / i_r (équivalence documentée par le vol. II) / i_k^* (l. 1306–1351) | **conservation par défaut F1 (N1, DOCUMENTER), non réexaminée** ; i_k^* : voir COL-K-01 | **G0.5c** |
| COL-H-01 | inter_C | N2 | H1–H4 / (H1)–(H5) | B7 (E1) | compagnon : B7 |
| COL-HYB-01 | intra_II | N1 | classe / catégories | B3 | aucun |
| COL-SUPP-01 | intra_II | N4 | Supp, Reach | S5, B2 | aucun |
| COL-G-01 | inter | N1 | G groupe / G_k granularités | B7 (K1) ; clôture (DEC-04) | G du vol. I : conservé (B7) |
| COL-T-01 | inter | N1 | quatre rôles | B6 | durée et horizon du vol. I, espace des traces : **G0.5c** |
| COL-M-01 | inter | N1 | m arêtes / cardinal / m(θ) | B7 (K1) | m(r) du vol. I : conservé (B7) |
| COL-PHIV-01 | inter | N0 | φ locaux | B7 (K1) | φ du vol. I : conservé (B7) |
| COL-LOC-02 | intra_I | N1 | I domaine initial / I_d identité (l. 614, 624) / noms de témoins I1, I2 | **conservation par défaut F1 (N1, PRESERVER), non réexaminée** | intra_I |

**Bilan.**
- [CTRL] **Sans composante interne** : 20 collisions (volet intervolumes seul, G0.5c ou décisions antérieures).
- [CTRL] **Composante interne arbitrée explicitement** : 15 collisions (B1–B8, S5, clôture de G0.5b).
- [CTRL] **Composante interne conservée par la règle F1 (N0–N1), sans réexamen explicite en G0.5b** : 3 collisions (COL-O-01, COL-SYN-07, COL-LOC-02).
- [CTRL] **Composante interne non arbitrée** : 9 collisions (COL-HIST-01, COL-DEPTH-01, COL-K-01, COL-R-01, COL-RESP-01, COL-A-01, COL-S-02, COL-THETA-01, COL-SYN-05).
- [CTRL] **Découvertes postérieures à G0.4** : 10 entrées (DEC-01 à DEC-10) ; DEC-01 à DEC-05 arbitrées ; DEC-06 à DEC-10 relevées par ce contrôle et non arbitrées (dont la sélection S de la proposition orbitale, sans collision de rattachement).
- [CONSTAT] Le contrôle du § 18.3 se limitait aux collisions dont l'arbitrage ou la justification mentionnait une décision interne au volume II ; il omettait ces 12 composantes (9 + 3).

**Conséquence.** Conformément à l'instruction de clôture, ces composantes sont présentées avant clôture (§ 22) ; aucun commit, G0.5c non ouverte.

> *Note (30/11/2026).* Table et bilan historiques, établis avant B9 ; version actualisée au § 24.

---

## 22. Dossier B9 — composantes internes résiduelles relevées par le contrôle de couverture

Toutes sont locales ; aucune ne met en jeu un objet structurant du volume II ni une hypothèse. Les volets intervolumes des mêmes collisions restent en G0.5c. Recommandation commune : **conservation documentée** (aucun renommage), sauf mention.

| Point | Collision | Usages internes | Lignes | Options | Recommandation |
|---|---|---|---|---|---|
| B9.1 | COL-HIST-01 | titre « Transport attendu de l'historicité structurelle » pour H^{s,ord} ; ailleurs « structurelle ordinale » / « chronologique » | 571 | (a) conserver ; (b) qualifier le titre (« … structurelle ordinale ») en G0.7 | **(b)** : seule occurrence non qualifiée, sur la propriété constitutive (C23) ; le terme lui-même reste à arbitrer en G0.5c |
| B9.2 | COL-DEPTH-01 | ℓ indice de coordonnées (z_ℓ = (x_ℓ, y_ℓ)) / ℓ(θ), ℓ_± (fonction et valeurs du bloc conique) | 1531–1533 ; 1716–1748 | (a) conserver ; (b) renommer ℓ(θ) | **(a)** : deux preuves distinctes, types différents ; ℓ_± déjà cité par le catalogue |
| B9.3 | COL-K-01 | k profondeur / k indice du dernier Kairos (i_k^*, t_k^*, τ^{(k)}) | 1298, 1306–1351 | (a) conserver | **(a)** : [CTRL] la l. 1298 déclare k profondeur, r rang et r = k au dernier Kairos ; usage conforme |
| B9.4 | COL-R-01 | r rang / r_s = pr_1 (projection structurelle, DEC-06) | 145–175, 530–532, 1892–1896 | (a) conserver ; (b) renommer r_s | **(a)** : indice s discriminant, application et non entier ; r_s est défini dès la présentation |
| B9.5 | COL-RESP-01 | R_x^{ρ_int} réponse interne / R_j(μ) rayon (choix délibéré de l'audit V5.16 contre ρ_j) / R_y réflexion (DEC-08) | 292–366 ; 1664–1754 ; 1211 | (a) conserver | **(a)** : portées disjointes, indices de types différents (état, nœud, coordonnée) |
| B9.6 | COL-A-01 | A adjacence / A étiquette de la « paire miroir » du témoin N = 6 | 1206, 1211 | (a) conserver ; (b) renommer l'étiquette du témoin (lettre ou nom, par exemple « paire miroir ») | **(b) faible** : A désigne partout ailleurs l'adjacence, y compris dans les témoins ; l'étiquette est un nom de cas ; (a) acceptable |
| B9.7 | COL-S-02 | s ∈ \Sstruct valeur structurelle / s_i, s_j norme carrée locale (réservée V5.16) | 143–434 ; 1549–1622 | (a) conserver | **(a)** : réservation V5.16 explicite ; sections éloignées ; s_i toujours indicé par un nœud |
| B9.8 | COL-THETA-01 | θ angle d'action-angle (exemple) / θ_r(u) angle de τ_0 au r-ième Kairos / θ coordonnée polaire | 598 ; 1243–1254 ; 1710–1748 | (a) conserver | **(a)** : trois angles, même type, portées locales ; le volet θ trace / horloge relève de S2 et G0.5d |
| B9.9 | COL-SYN-05 | K opérateur de saut / K = B − B′ (différence locale de preuve) / K = 7 nombre de Kairos (DEC-07) | 674–685 ; 1286 | (a) conserver ; (b) écrire « jusqu'au septième Kairos » (l. 1286) et une autre lettre pour B − B′ | **(b) pour la l. 1286** (K y côtoie K^* et k_min) ; (a) pour la preuve locale |
| B9.10 | — (DEC-09) | S système / S sélection G-invariante de la proposition orbitale | 779–787 | (a) conserver dans la portée l. 769–790 (comme X, G, T) | **(a)**, niveau N0 |
| B9.11 | COL-O-01, COL-SYN-07, COL-LOC-02 | \mathcal O_y / O(·) ; i_r^* / i_r / i_k^* ; I / I_d / I1, I2 | — | confirmer la conservation F1 (comme K1 en B7) | **confirmer** |

**Décision attendue.** Pour chaque point : conservation, qualification ou renommage ; ou renvoi explicite à G0.5c avec le volet intervolumes. Aucune démonstration ; aucun manuscrit modifié.

---

## 23. Addendum — décision B9 (30 novembre 2026)

### 23.1 Décision de l'auteur

Recommandations de conservation validées, avec les précisions suivantes :
- **B9.1** : qualification du titre de la l. 571 selon la désignation exacte de H^{s,ord} ; concept général d'historicité structurelle inchangé.
- **B9.6** : conservation de l'étiquette « paire miroir A » (contre la recommandation), sous condition que A soit une étiquette de témoin et non une variable algébrique.
- **B9.9** : suppression de l'écriture locale K = 7 au profit d'une formulation textuelle, au sens exactement préservé.
- Autres composantes du dossier conservées et documentées ; S de la proposition orbitale en N0 ; i_k^* conservé (convention l. 1298), instanciation d'indice distinguée d'une collision.
- **B9.11** : conservation de COL-O-01, COL-SYN-07, COL-LOC-02 confirmée ; niveaux historiques préservés.

### 23.2 Vérifications (lecture seule)

- [CTRL] **B9.1** : la définition (l. 259) s'intitule « Historicité structurelle ordinale » ; la proposition (l. 571–573) porte sur un témoin de H^{s,ord}. Titre proposé : « Transport attendu de l'historicité structurelle ordinale » (application en G0.7).
- [CTRL] **B9.6** : condition **satisfaite**. A n'apparaît qu'en étiquette de ligne du tableau des paires de référence (l. 1206, « A — miroir, N = 6 ») et dans « La paire miroir A » (l. 1211) ; les expressions algébriques qui suivent portent sur les traces a, b et la réflexion R_y (cos(R_y a, R_y b) = cos(a, b)), jamais sur A.
- [CONSTAT] **Étiquettes voisines** : le même tableau étiquette les paires B (« coin », l. 1207) et C (« {2,4,6} », l. 1208). [CTRL] Elles n'apparaissent nulle part ailleurs comme désignation de paire et jamais dans une expression. B désigne ailleurs une matrice locale (B = \widetilde A, l. 671) et C l'ensemble de flot. La condition de B9.6 étant satisfaite pour elles, elles sont conservées **par application de B9.6** (DEC-11). Ce point est signalé à l'auteur : il ne constitue pas une difficulté nouvelle, la règle et sa condition étant celles de B9.6.
- [CTRL] **B9.9** : trois occurrences de K = 7 : l. 1286 (« poussés jusqu'à K = 7 », « restent non séparés jusqu'à K = 7 ») et légende l. 1291 (« validation numérique complète jusqu'à K = 7 »). [CONSTAT] Dans les trois cas, K = 7 est la **borne de l'exploration numérique**, comptée en Kairos (horizon de propagation des protocoles), et non le nombre de Kairos effectivement traversés par chaque protocole ; le texte distingue d'ailleurs les rangs effectivement rencontrés (« rangs directement testables avant séparation », « un Kairos avec m_r = 0 »). [CONSTAT] La même section exprime une borne analogue par la profondeur (« profondeur de contrôle allant jusqu'à k = 12 », l. 1201). Formulation indicative (non appliquée) : « poussés jusqu'au septième Kairos » ; « restent non séparés jusqu'au septième Kairos » ; « validation numérique complète jusqu'au septième Kairos ».
- [CTRL] **i_k^*** : la l. 1298 déclare k profondeur, r rang local, r = k au dernier Kairos ; i_k^*, t_k^*, τ^{(k)} (l. 1306–1351) désignent le dernier Kairos d'un mot de longueur k. Instanciation de l'indice de rang, non collision.

---

## 24. Contrôle de couverture actualisé (30 novembre 2026)

Mêmes 47 collisions qu'au § 21 ; colonne « Nature » ajoutée pour distinguer composante interne arbitrée, réemploi légitime, construction conforme à une convention existante, qualification et étiquette de témoin ; colonne « Volet intervolumes » distinguant les volets ouverts. Une collision dont seule la composante interne est arbitrée reste ouverte au titre de son volet intervolumes.

| Collision | Portée | Niveau | Composante interne au vol. II | Nature | Décision interne | Volet intervolumes |
|---|---|---|---|---|---|---|
| COL-RHO-01 | inter | N3 | — | aucune | — | ouvert (G0.5c) ; S3, S4 rendues |
| COL-RHO-04 | inter | N1 | — | aucune | — | conservé N1 (G0.4, F1) ; B9.11 sans objet |
| COL-RHO-05 | intra_II | N1 | ρ en indice abrège ρ_X | convention déclarée (à écrire l. 204) | B4 (A1) | ouvert (G0.5c) |
| COL-RHO-06 | intra_II | N1 | ρ, ρ_j polaires | réemploi légitime | B4 (P1) | sans objet |
| COL-X-01 | inter | N4 | — | aucune | — | ouvert (G0.5c) ; S1 rendue |
| COL-X-02 | inter | N2 | X_s, X_A / X local (l. 770) | réemploi légitime (N0) | Clôture G0.5b (B6) | ouvert (G0.5c) |
| COL-PRES-01 | inter | N3 | — | aucune | — | ouvert (G0.5c) ; S1 rendue |
| COL-FIB-01 | intra_II | N2 | fibre complète / admissible | qualification | B1 | sans objet |
| COL-O-01 | inter | N0 | \mathcal O_y / O(·) de Landau | réemploi légitime (N0) | B9.11 (conservation confirmée) | sans objet |
| COL-SIG-01 | inter | N3 | — | aucune | — | ouvert (G0.5c) |
| COL-OME-01 | inter | N3 | — | aucune | — | ouvert (G0.5c) ; S2 rendue |
| COL-PHI-01 | inter | N2 | — | aucune | — | ouvert (G0.5c) |
| COL-VTH-01 | inter | N3 | — | aucune | — | ouvert (G0.5c) |
| COL-SSTRUCT-01 | inter | N2 | — | aucune | — | ouvert (G0.5c) |
| COL-RESP-01 | inter | N2 | R_x^{ρ_int} / R_j(μ) / R_y (DEC-08) | réemploi légitime | B9 (conservation) | ouvert (G0.5c) ; S4 rendue |
| COL-RESP-02 | inter | N1 | — | aucune | — | documentation G0.5e (S4) |
| COL-EQ-01 | inter | N2 | — | aucune | — | ouvert (G0.5c) |
| COL-EQ-02 | inter | N2 | — | aucune | — | ouvert (G0.5c) |
| COL-HIST-01 | inter | N3 | titre non qualifié l. 571 (H^{s,ord}) | qualification | B9.1 (« … structurelle ordinale ») | ouvert (G0.5c) (terme) |
| COL-DEPTH-01 | inter | N3 | ℓ indice z_ℓ / ℓ(θ), ℓ_± | réemploi légitime | B9 (conservation) | ouvert (G0.5c) ; S6 rendue |
| COL-K-01 | inter | N2 | k profondeur / k indice du dernier Kairos (i_k^*, DEC-10) | conforme à une convention existante (l. 1298) | B9 (conservation ; instanciation d'indice, non collision) | ouvert (G0.5c) |
| COL-R-01 | inter | N2 | r rang / r_s (DEC-06) / r de la l. 440 (DEC-01) | réemploi légitime | B9 ; clôture (DEC-01) | ouvert (G0.5c) |
| COL-C-01 | inter | N2 | — (étiquette de témoin C, l. 1208 : DEC-11) | étiquette de témoin | application de B9.6 (DEC-11) | ouvert (G0.5c) |
| COL-D-01 | inter | N2 | D / D_{(φ,μ)} | réemploi légitime | B8 (DA) | ouvert (G0.5c) |
| COL-DCAL-01 | inter | N2 | — | aucune | — | ouvert (G0.5c) |
| COL-Q-02 | intra_II | N2 | nœud / paramètre | renommage local (j_0) | B5 | COL-Q-01 : ouvert (G0.5c) |
| COL-A-01 | inter | N2 | A adjacence / A étiquette de la paire miroir | étiquette de témoin | B9.6 (conservation) | ouvert (G0.5c) |
| COL-CHI-01 | inter | N2 | — | aucune | — | ouvert (G0.5c) ; S2 rendue |
| COL-S-02 | inter | N2 | s ∈ \Sstruct / s_i, s_j | réemploi légitime (réservation V5.16) | B9 (conservation) | ouvert (G0.5c) |
| COL-THETA-01 | inter | N2 | θ action-angle / θ_r(u) / θ polaire | réemploi légitime | B9 (conservation) | ouvert (G0.5c, G0.5d) ; S2 rendue |
| COL-U-01 | inter | N3 | — | aucune | — | ouvert (G0.5c) |
| COL-V-01 | inter | N1 | — | aucune | — | conservé N1 (G0.4, F1) |
| COL-EPS-01 | inter | N2 | unité / déformation / côté / \epsilon | réemploi légitime | B8 (EA) | ouvert (G0.5c) |
| COL-DELTA-01 | inter | N2 | Δτ_h / Δτ_j | réemploi légitime (schéma cohérent) | B8 (ΔA) | ouvert (G0.5c) |
| COL-CAL-01 | inter | N2 | — | aucune | — | ouvert (G0.5c) |
| COL-E-ALPH-01 | inter | N2 | — | aucune | — | ouvert (G0.5c) |
| COL-SYN-05 | inter | N1 | K opérateur / K = B − B′ (l. 674–685) / K = 7 (DEC-07) | réemploi légitime ; K = 7 remplacé par une formulation textuelle | B9.9 | ouvert (G0.5c) |
| COL-SYN-06 | inter | N2 | — | aucune | — | ouvert (G0.5c) ; S1 rendue |
| COL-SYN-07 | inter | N1 | i_r^* / i_r / i_k^* | conforme à une convention existante (l. 1298 ; équivalence i_r^* = i_r documentée) | B9.11 (conservation confirmée) | ouvert (G0.5c) |
| COL-H-01 | inter_C | N2 | H1–H4 / (H1)–(H5) | qualification | B7 (E1) | compagnon : B7 |
| COL-HYB-01 | intra_II | N1 | classe / catégories | niveaux d'abstraction distincts | B3 | sans objet |
| COL-SUPP-01 | intra_II | N4 | Supp, Reach | définition et indexation | S5, B2 | sans objet |
| COL-G-01 | inter | N1 | G groupe / G_k | réemploi légitime | B7 (K1) ; DEC-04 | conservé (B7) |
| COL-T-01 | inter | N1 | quatre rôles | réemploi légitime ; espace des traces cible | B6 | espace des traces : ouvert (G0.5c) |
| COL-M-01 | inter | N1 | m arêtes / cardinal / m(θ) | réemploi légitime | B7 (K1) | conservé (B7) |
| COL-PHIV-01 | inter | N0 | φ locaux | réemploi légitime | B7 (K1) | conservé (B7) |
| COL-LOC-02 | intra_I | N1 | I / I_d / I1, I2 | réemploi légitime | B9.11 (conservation confirmée) | intra_I |

**Bilan.**
- [CTRL] **Sans composante interne** : 19 collisions (COL-C-01 rejoint les collisions à composante interne par l'étiquette C, DEC-11).
- [CTRL] **Composante interne arbitrée** : 28 collisions ; **aucune composante interne non arbitrée**.
- [CTRL] **Nature des composantes internes** : réemplois légitimes 17 ; qualifications 3 (COL-FIB-01, COL-HIST-01, COL-H-01) ; conformes à une convention existante 2 (COL-K-01, COL-SYN-07) ; étiquettes de témoin 2 (COL-A-01, COL-C-01) ; convention à déclarer 1 (COL-RHO-05) ; renommage local 1 (COL-Q-02) ; niveaux d'abstraction distincts 1 (COL-HYB-01) ; définition et indexation 1 (COL-SUPP-01).
- [CTRL] **Volets intervolumes ouverts** : 34 collisions, à instruire en G0.5c (ou G0.5d pour θ).
- [CTRL] **Découvertes postérieures à G0.4** : DEC-01 à DEC-11, toutes arbitrées (conservation, qualification textuelle pour DEC-07) ; `reference_F` inchangée ; niveaux des collisions inchangés.

---

## 25. Clôture de G0.5b (30 novembre 2026)

Les arbitrages B0 à B9 sont validés. Contrôles de clôture : couverture complète (§ 24) ; cohérence du journal (20 entrées), du catalogue (42 collisions portant `decision_G05`, 11 découvertes), des réserves, des addenda et de `STATUS.md` ; réserves scientifiques ouvertes (dont R-G0-15, R-G0-20, R-G0-22) ; non-régression satisfaite. **G0.5b est clôturée.** Manuscrits, registre, table, figures, compagnons et dépôts connexes inchangés ; applications rédactionnelles reportées à G0.7, reports au registre en G0.5e.

