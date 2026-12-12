# CS8 — Relecture critique indépendante du volume I (FR/EN) et préparation de la clôture

Statut : **validé le 12 décembre 2026**. Les suites données aux arbitrages sont dans `CS8-final/CS8F_rapport.md`.
Texte de la relecture du 10 décembre 2026, tel que soumis ; seuls les rectificatifs datés ont été ajoutés.
Références contrôlées, non modifiées : français `iws-volI-fr-cs6` (sources `461e28e`), anglais `iws-volI-en-cs7c` (sources `84dd55a`).
Les rapports CS7 ont été traités comme des pièces à vérifier, et non comme des preuves.

## 0. Conclusions

1. **Intégrité et reproductibilité : établies.** Une recompilation propre depuis `git archive` a été faite, deux fois par langue (au commit de sources et
   au commit tagué). Elle redonne exactement les PDF attendus : FR `5dbeff54…`, EN `3b396f00…`, 337 pages chacun, 0 overfull,
   0 référence indéfinie. Les 541 labels sont identiques et leurs numéros imprimés aussi ; les 17 citations et les 13 DOI sont identiques.
   Les manifestes sont conformes aux objets Git et les 7 tags sont présents (`CS8_reproductibilite.md`).
2. **Concordance scientifique : vérifiée sur la totalité des sources du volume**, par une lecture appariée de toutes les unités où
   le texte diffère (`CS8_couverture_lecture.csv`) et de 28 points de contrôle thématiques (`CS8_concordance_scientifique.csv`).
   **Aucune divergence scientifique.** Les portées (conditionnel / établi / numérique / ouvert) sont rendues à l'identique,
   et les 67 statuts de la table des énoncés concordent.
3. **Une divergence sémantique de terminologie est à arbitrer (AR-01).** « Amorçage » est traduit par *preconditioning*, ce qui entre en collision
   avec « préconditionnement historique » et avec *preconditioner* M(τ) ; la recommandation est *priming*.
4. **Anomalies communes et propres au français.** Elles sont toutes mineures : terme « profondeur de séparation » isolé (G l. 975), coquille « puit »,
   libellés FR sans accents dans trois figures, « partie » en minuscule, numéros collés dans la table des matières, en-têtes sur des pages blanches, métadonnées PDF vides.
   Elles sont soumises à arbitrage, aucune n'a été appliquée (`CS8_anomalies_arbitrage.md`).
5. **Écarts bilingues.** Sur les 53 écarts de CS7c, 52 sont confirmés et un est inexact (#52 : il n'y a pas de `\doilink` → `\href`). Neuf écarts non
   répertoriés ont été relevés, dont un seul de fond (AR-01) (`CS8_ecarts_bilingues.csv`).
6. **Figures.** Les cinq figures EN sont conformes, ce qui a été vérifié de façon indépendante. Pour le Tome III, un rejeu du tracé sur les données archivées, sans
   simulation, donne un EN identique octet pour octet au dépôt et un FR identique pixel pour pixel aux originaux (`CS8_editorial_graphique.md`).
   **Rectificatif CS8-final :** l'identité au pixel est exacte pour deux figures sur trois. Pour `figure_raccord_frontiere`, 213 pixels d'anticrénelage
   diffèrent de 1 niveau sur 255 ; le contrôle initial (repris de CS7c) ne pouvait pas le voir (`CS8-final/CS8F_rapport.md` §5).
7. **Clôture.** Une fusion en avance rapide dans `main` est possible. Je propose le tag `iws-volI-v1.0`, accompagné d'un manifeste bilingue, de notes de version et d'un bilan des 17 obligations ou
   questions ouvertes, inchangées (`CS8_procedure_publication.md`, `CS8_MANIFESTE_BILINGUE.txt`).

**Recommandation.** Le volume est publiable en l'état sur le plan scientifique. Je recommande la voie 1 : publier v1.0 sur les
références actuelles et reporter les corrections en v1.1. Si la version anglaise doit être irréprochable dès v1.0, je recommande la voie 2,
limitée à AR-01 (≈ 34 lignes EN).

## 1. Livrables

| fichier | contenu |
|---|---|
| `CS8_rapport.md` | ce rapport ; tableau de tous les constats (§6) |
| `CS8_reproductibilite.md` | CS8.1 : compilations, labels, DOI, manifestes, tags, dépôts externes |
| `CS8_couverture_lecture.csv` | couverture de la lecture, unité par unité, et ses limites |
| `CS8_concordance_scientifique.csv` | 28 points de contrôle scientifiques (noyau, équivalences, interfaces, compression, plasticité, géométrie, statuts, nombres) |
| `CS8_ecarts_bilingues.csv` | revue des 53 écarts de CS7c et 9 écarts supplémentaires |
| `CS8_editorial_graphique.md` | CS8.3 : PDF, tables des matières, couvertures, planches, figures, propositions |
| `CS8_anomalies_arbitrage.md` | AR-01 à AR-19 avec options et recommandation |
| `CS8_MANIFESTE_BILINGUE.txt` | proposition de manifeste de publication (sha256 de toutes les sources FR et EN, PDF, journaux, tags) |
| `CS8_procedure_publication.md` | CS8.4 : plan de fusion, tag, artefacts, push, notes de version, obligations ouvertes, bilan de campagne |
| `scripts/` | scripts CS8 (`cs8_integrite.py`, `cs8_compile.sh`, `cs8_labels.py`, `cs8_paires.py`, `compact.py`, `screen.py`) |

Dans les copies versionnées de `cs8_compile.sh` et `cs8_paires.py`, seule la ligne `REPO=` diffère des versions exécutées : la racine est désormais
obtenue par `git rev-parse` au lieu d'un chemin absolu. Les sorties brutes (paires, criblages, rendus) sont restées hors du dépôt.

**Lignes et constats des CSV.** `CS8_couverture_lecture.csv` : 23 lignes (22 unités et 1 ligne de limites). `CS8_concordance_scientifique.csv` : 28 lignes, une par point
de contrôle ; un point regroupe souvent plusieurs énoncés. `CS8_ecarts_bilingues.csv` : 55 lignes physiques, soit 45 lignes pour les 53 écarts de CS7c (#29–31, #32–34 et #35–39
sont regroupés), 1 ligne de pagination et 9 écarts supplémentaires. Les deux premiers fichiers ont été resérialisés en CS8-final (des « ; » n'étaient pas protégés).

## 2. Méthode

- **Alignement.** `cs8_paires.py` aligne par difflib les squelettes des sources FR (`461e28e`) et EN (`84dd55a`), fichier par fichier.
  `compact.py` ne garde que les blocs où le texte diffère, c'est-à-dire tout le texte rédigé. Ces blocs ont été **lus intégralement**, par unités scientifiques,
  avec retour au contexte si nécessaire.
- **Criblage automatique** (`screen.py`) des blocs alignés : formules `\(...\)`, renvois et labels, nombres (après conversion du séparateur décimal),
  comptes de négations et de modalités. Les 80 drapeaux durs ont été examinés un par un. Tous s'expliquent par le séparateur décimal ou par un
  décalage d'alignement, sauf la largeur des colonnes de la table (#43). Il n'y a aucun écart de renvoi.
- **Démonstrations.** Elles n'ont pas été rouvertes : CS8 vérifie que l'anglais dit la même chose que le français, sans revérifier les preuves.
- **Classification.** Les catégories du mandat ont été appliquées. J'y ai ajouté « anomalie propre au français », « incohérence linguistique anglaise mineure » et « hors volume
  (documentaire) ».

## 3. Synthèse par catégorie (47 constats, §6)

| catégorie | nombre | constats |
|---|---|---|
| concordance vérifiée | 16 | C-004, C-006, C-014, C-016, C-021, C-022, C-024, C-025, C-027, C-028, C-030, C-031, C-033, C-035, C-037, C-044 |
| différence linguistique légitime | 5 | C-003 (suggestion), C-017, C-018, C-023, C-036 ; plus les écarts CS7c confirmés |
| différence éditoriale légitime | 6 | C-001, C-001-bis, C-002, C-005, C-020 (#43), C-045 (#40) |
| divergence sémantique (terminologique) | 2 | C-015, C-015-bis → AR-01 |
| divergence scientifique | **0** | — |
| anomalie commune | 5 | C-026, C-039, C-041, C-042, C-043 |
| anomalie propre au français | 3 | C-019, C-038, C-040 |
| incohérence linguistique anglaise mineure | 3 | C-029, C-032, C-034 |
| hors volume (documentaire ou dépôt) | 7 | C-007 à C-013 |
| point non vérifiable | 0 dans le volume | les limites sont listées au §5 |

## 4. Points d'attention du mandat

Chaque point est détaillé dans `CS8_concordance_scientifique.csv`.
- **Noyau.** Existence et unicité, absence de Zénon, bornitude conditionnelle [PROP-COND] et distinction flot / sauts concordent (S-01 à S-04).
- **Équivalences.** L'équivalence relative à (𝔅,𝔯), l'ancrage en H0 ou en toutes les coupes (trois relations distinctes), la congruence de Nerode sur 𝔐 seulement et les quotients (projection non injective en général) concordent (S-05 à S-08).
- **Interfaces.** Le cycle reste distinct du repos périodique ; le cycle existe pour g>g_K, sans unicité ni attractivité ; la stabilité linéaire n'est établie que pour la réduction ; g_F historique (0,0763) et g_F P4 (0,0753) sont distingués ; les 6 questions [OUVERT] concordent (S-09 à S-13).
- **Compression.** Compression exacte et extinction approchée [PROP-COND] (QO-74) sont distinguées. Concordent aussi : les hypothèses structurelles, l'activité locale, ponctuelle ou globale, l'accessibilité bilatérale, les frontières relatives, l'adhérence (A-CS-53) et l'horloge intermédiaire θ (S-14 à S-18).
- **Plasticité.** L'identité des exécutions est [OUVERT]. Le volet structurel (PROP) reste distinct de l'application conditionnelle (PROP-COND). Non-observabilité, sous-détermination et indécidabilité sont relatives à (𝔅,𝔯) et (P5) (S-19 à S-21).
- **Géométrie.** La profondeur de séparabilité est un infimum, non nécessairement atteint. Les points suivants concordent : pseudo-ultramétrique sur 𝔛 et ultramétrique sur le quotient ; dépendance à la classe, à la résolution, au coût et à la jauge ; absence de géométrie intrinsèque (S-22 à S-25). Une anomalie terminologique commune est relevée (C-026).

## 5. Contrôles faits et non faits

**Faits :**
- recompilations FR et EN ×2 ;
- labels, citations et DOI ;
- manifestes ;
- tags ;
- état des dépôts externes ;
- lecture appariée intégrale du texte différent de **tous** les fichiers sources (main, Parties I à III, table, Annexes A à L) ;
- diff octet à octet des planches, du .sty, du .bst et du .bib ;
- criblage automatique ;
- tables des matières intégrales (386 entrées) ;
- examen visuel des couvertures, des pages de Tome et de partie, des planches et de pages blanches ;
- contrôle indépendant des 5 figures, avec rejeu du Tome III.

**Non faits ou limites :**
- **CS8 est une relecture interne**, et non une expertise scientifique externe ;
- la reproductibilité est établie pour la seule chaîne TeX documentée ;
- **une seule relecture.** Il n'y a pas eu de seconde relecture indépendante ;
- les **lignes identiques** FR/EN (formules seules, environnements, commandes) n'ont pas été relues comme du texte. Leur identité est mécanique ;
- le **corps des PDF** n'a pas été relu page à page à l'écran. Les PDF ont été contrôlés par extraction de texte, sur la structure et par échantillon visuel ;
- l'identité octet ou pixel des figures du **Tome II** n'est pas revérifiée : aucun script ni aucune donnée n'est archivé, conformément à CS5. La comparaison raster porte seulement sur la zone de dessin ;
- les **démonstrations** n'ont pas été revérifiées : c'est hors mandat ;
- l'**état distant** (`origin`) n'a pas été interrogé ;
- les **certifications Lean** n'ont pas été rejouées : c'est hors mandat ;
- aucune compilation n'a été faite avec une autre version de TeX Live.

Je n'affirme donc pas l'identité exhaustive des deux versions au-delà de ce que couvrent ces contrôles. L'affirmation exacte est la suivante : **aucune divergence
scientifique n'a été trouvée dans une lecture appariée intégrale du texte rédigé, confirmée par un criblage automatique des formules, des renvois et des nombres.**

## 6. Tableau des constats

| id | catégorie | lieu FR / EN | labels | constat | justification / proposition |
|---|---|---|---|---|---|
| C-001 | différence éditoriale légitime (non répertoriée) | main.tex FR — / EN l.328 | — | EN `\backmatter` avant `\end{document}`, absent du FR | hérité de la référence EN historique (e6d9c77) ; dernier élément, sans effet visible attendu sur la numérotation ; à vérifier dans PDF |
| C-001-bis | différence éditoriale légitime (non répertoriée) | EN main.tex l.328 | — | \backmatter placé immédiatement avant \end{document} : aucun effet sur le PDF (vérifié : table des matières, annexes, bibliographie identiques en structure) ; absent des 53 écarts | proposition : supprimer de l'EN (ou l'ajouter au FR) ; non bloquant |
| C-002 | différence éditoriale légitime | main.tex FR 119,126 / EN 119,126-127 | — | FR \title{IWS} + sous-titre ; EN « IWS --- Inner World System » + « Volume I » + sous-titre | proposition d'harmonisation couverture |
| C-003 | différence linguistique légitime (suggestion) | main.tex FR 323 / EN 322 | annexe-ultrametrique-separabilite | « Ultramétrique et séparabilité » → *Ultrametric and separability* | adjectif substantivé en anglais ; *Ultrametrics and separability* plus idiomatique ; non bloquant |
| C-004 | concordance vérifiée | main.tex 140–282 | — | Avant-propos, Positionnement bibliographique, Conclusion générale, légendes des 3 planches | lecture intégrale appariée ; portées (Nerode réservé au cas complet congruent ; infimum non nécessairement atteint ; pseudo-ultramétrique / ultramétrique quotient ; dendrogramme non intrinsèque) concordantes |
| C-005 | différence éditoriale légitime | main.tex FR 128 / EN 129 | — | date « septembre 2026 » / *September 2026* | concordant ; à actualiser éventuellement à la publication (proposition) |
| C-006 | concordance vérifiée | IWS_PART_I.tex intégral (1–1489 / 1–1489) | statut-document, prop:t1-existence-flot, prop:t1-bornitude-conditionnelle, prop:t1-absence-zenon, prop:t1-trace-modifie-futur, prop:t1-historicite-structurelle | noyau : existence/unicité Carathéodory, Grönwall sur horizon fini, bornitude conditionnelle sous ζ≥0,(S),(Z_R^♯) avec forme à fenêtre, non-satisfaction de (S) au régime de référence (facteur 1,027 / 1.027, ≈3 %), absence de Zénon (r_P<1), unicité globale, flot/sauts (E non croissante aux sauts, L peut croître), non-commutativité ≠ non-téléologie | aucun écart de quantificateur, condition ou statut |
| C-007 | hors volume (documentaire) | IWS_PART_I l.41 FR/EN | statut-document | référence IWS-Lean « commit documentaire 19ce946 » (FR et EN identiques) ; README racine cite e9fb1a6 | anomalie commune possible (cohérence documentaire volume / README), hors traduction ; vérifier l'existence de 19ce946 en lecture seule |
| C-008 | hors volume (dépôt) | .git/refs/.DS_Store | — | fichier Finder dans refs, git fsck : badRefName | sans effet sur les objets ; proposer suppression manuelle du fichier (hors objets Git) — non exécuté |
| C-009 | hors volume (documentaire CS7c) | CS7c_ecarts_bilingues.md écart #52 | — | « `\doilink` → `\href` » : les deux .bbl emploient `\doilink` (14 occurrences chacun) ; seule différence = 4 champs traduits dans 2 entrées | inexactitude du rapport, sans effet sur le PDF |
| C-010 | hors volume (documentaire CS7c) | IWS_volI_EN_CS7c.pdf.sha256.txt | — | chemin absolu d'un scratchpad d'une autre session | empreinte juste ; chemin non reproductible ; proposer nom relatif dans le manifeste de publication |
| C-011 | hors volume (documentaire) | JOURNAL_FR.csv colonne etat_EN | — | 243 lignes « à faire », jamais mises à jour après CS7 ; JOURNAL_EN etat_integration « arbre de travail ; non commité » pour 1003 lignes | états périmés ; le lien FR→EN passe par des coordonnées de lignes (reference_FR) et non par id_mod ; proposer mise à jour documentaire à la clôture (sans toucher la référence FR : fichier hors manifeste? NON — JOURNAL_FR est dans MANIFESTE_FR → ne pas modifier ; documenter dans le manifeste bilingue) |
| C-012 | hors volume (documentaire) | CS7c « 0 avertissement LaTeX » | — | 1 avertissement de paquet tcolorbox dans FR et EN | exact au sens « LaTeX Warning » ; à mentionner |
| C-013 | hors volume (documentaire) | README.md racine | — | état IWS-Lean « 26 novembre, e9fb1a6 » ; volume cite 19ce946 (existe, 7 déc., CD0) | README à actualiser à la clôture (proposition) |
| C-014 | concordance vérifiée | IWS_PART_II.tex intégral | prop:t2-repos-invariant, prop:t2-branche-resistante, prop:t2-rupture-hopf, def:t2-appropriation, prop:t2-existence-cycle, def:t2-amorcage-interface, fig:t2-trois-seuils, fig:t2-duree-appropriation | seuils g_c/g_ign(protocole)/g_H, signature spectrale de Hopf seule démontrée, cycle de l'interface ssi g>g_K sans unicité/attractivité/sélection, stabilité linéaire réduite par monodromie (0≤det<1 insuffisant ; /tr/<1+det), g_F numérique protocole de référence r_V=0,5 vs historique 0,0763, protocoles historiques non recalculés, ordre analytique ouvert, stabilité non linéaire ouverte ; tableaux T* et R1/R0 identiques (virgule/point) ; statut des 12 points | aucune divergence |
| C-015 | divergence sémantique (terminologique) — à arbitrer | Partie II ch. t2-amorcage-par-une-variable-lente-de-linterface, def:t2-amorcage-interface, t2-amorcage, Annexe F (amorçage) / EN *preconditioning* | def:t2-amorcage-interface | « amorçage (d'interface) » → *(interface) preconditioning* (35 occ. + 2 pluriel) ; le même mot anglais rend « préconditionnement historique » (t1-cas-sans-preconditionnement-historique) et le voisinage de *preconditioner* M(τ) (G-?) | deux notions françaises distinctes fusionnées en un terme anglais ; sens restitué par la définition et le contexte, aucune conclusion altérée ; usage hérité (18 occ. dans e6d9c77) ; absent du glossaire G-01–G-53 ; proposer *priming* (usage standard) ou au minimum une entrée de glossaire — décision utilisateur |
| C-015-bis | divergence sémantique (terminologique) — précision | EN : 34 lignes « preconditioning » rendant « amorçage/amorce » (E 1, F 10, H 1, II 16, III 5, TABLE 1) + 1 ligne PART_I « history-dependent preconditioning » (= préconditionnement historique, correct) ; 11 lignes « preconditioner » (= M(τ)) | voir C-015 | collision terminologique amorçage/préconditionnement | arbitrage proposé : *priming* (ou *interface priming*) |
| C-016 | concordance vérifiée | IWS_PART_III.tex intégral (1–2414 / 1–2415) | prop:t3-compression-sous-critique, eq:t3-equivalence-observationnelle, eq:t3-accessibilite, fig:t3-frontiere-reponse, fig:t3-raccord-frontiere, fig:t3-separabilite-budgets, t3-inference-frontieres, t3-geometrie-invariant-relatif | histoires/composition (ordre d'écriture vs composition), équivalence en réponse relative à (𝔅,𝔯) et témoin explicite de séparabilité, compression exacte (renvoi H, extinction exacte, pas d'extension à l'extinction approchée), θ phase intermédiaire ≠ composante de trace (identité non établie), conditionnalité / chevauchement / récence, accessibilité vs profil, frontières relatives (topologie relative de 𝒫), pli/couture relatifs au protocole, sous-détermination et non-absoluité, plasticité conditionnelle (identité des exécutions = obligation ouverte, Lemme K), profondeur de séparabilité relative, pas de distance physique | aucune divergence ; DH-06 (l.439–443) vérifié : *Consider … X_0∈𝔛, and subject it to* correct |
| C-017 | différence linguistique légitime | III l.1069–1101, 1606–1644 | — | « amorce » → *preconditioning (episode)*, « témoin » → *control* (aussi \text{control} en mode math) | cohérent avec C-015 ; *control* correct |
| C-018 | différence linguistique légitime | TABLE_ENONCES l.45 (FR « par les cascades ») / EN « under complete cascades » | prop:C-invariance-cascade-delta | EN précise « complètes », conforme à l'énoncé de l'Annexe C (l.257–259, 274) | aucune action |
| C-019 | anomalie propre au français | ANNEXE_D l.42 FR « fixé sur son puit positif » ; EN « positive well » | annexe-resistance-systeme | orthographe « puits » ; FR gelé (iws-volI-fr-cs6) | proposer correction « puits » lors d'une révision FR ultérieure ; non bloquant |
| C-020 | différence éditoriale légitime (#43) | TABLE_ENONCES l.11 | — | largeurs de colonnes longtable 0.075/0.46 (FR) vs 0.085/0.45 (EN) ; somme identique (0.915) ; adaptation à « Statement » | à vérifier qu'elle figure dans les 53 écarts |
| C-021 | concordance vérifiée | TABLE_ENONCES, ANNEXE_A, B, C, D intégrales | prop:A-*, prop:B-*, prop:C-*, prop:D-*, def:D-appropriation | existence/unicité Carathéodory, non-explosion, absence de Zénon, conventions déterministes, sémantique hors domaine admissible non traitée ; bornitude conditionnelle (S)∧(Z_R^♯), (S) suffisante non nécessaire, témoin λ=0, rien pour λ=2 ni B>0, question ouverte régime principal ; invariance Δ (flot / cascade complète, pas saut élémentaire), classification, paysage ; g_c transcritique, c2 forme close, g_H PROP-NUM (Lyapunov non calculé), g_ign dépendant du protocole, appropriation (attracteur = hypothèse), solutions forcées, ζ_inf infimum≠minimum | aucune divergence ; criblage automatique (nombres, formules, renvois) : 0 écart numérique hors séparateur décimal |
| C-022 | concordance vérifiée | ANNEXE_E intégrale | prop:E-transport-seuil-R1, prop:E-transport-dynamique-R1, prop:E-gK-premiers-passages, prop:E-existence-cycle-R2, prop:E-trace-moyenne-R2, prop:E-determinant-monodromie, prop:E-decroissance-monodromie | R1 transport quasi-statique / dynamique local (rien au seuil, Hopf : seule la condition spectrale transportée) ; g_K trois caractérisations ; cycle ssi g>g_K (g≥0), ni unicité ni attractivité ni sélection canonique/continue ; « cycle de l'interface » (χ,p) ≠ « repos périodique » (x=v=0) ; det M<1 ≠ stabilité ; Schur–Jury ; multiplicateurs critiques ponctuels ; stabilité linéaire réduite seulement, non-linéaire non traitée ; g_F protocole de référence (r_V=0,5 ; w=0,98006) vs 0,0763 historique (r_V=1) ; g_F^qs approximation ; chaîne des 4 seuils numérique, protocoles différents ; 5 propriétés distinctes | aucune divergence |
| C-023 | différence linguistique légitime | ANNEXE_E l.1648 FR « évoluent linéairement le long de cet horaire » / EN « evolve linearly between events according to this schedule » | — | explicitation conforme au modèle impulsif (sauts R_V aux événements, l.1650, 1662) | aucune action |
| C-024 | concordance vérifiée | ANNEXE_F intégrale | annexe-num-floquet, annexe-num-cycle-r2 | protocoles, w=0,98006 vs tanh(2,2959) (g_K 0,03607/0,03608), g_H 0,1285 vs racine 0,12856, g_F 0,0753 (0,07526 ; grille [1,02 g_K ; 0,16], multiplicateur +1) et note de provenance 0,0763 (r_V=1), g_F^qs 0,0760 (+1 %), bandes, contrôles, mémoire scalaire/vectorielle, hiérarchie numérique (protocoles différents), questions ouvertes ; « préconditionneur historique » → history-dependent preconditioner conforme à PART_I l.409 | aucune divergence ; tableau de synthèse (l.1333–1367) réagencé ligne à ligne mais contenu identique |
| C-025 | concordance vérifiée | ANNEXE_G intégrale | lem:G-transport-prefixe, prop:G-congruence-nerode, prop:G-ancree-maximalite, prop:G-c-independance-quotient, prop:G-monotonie-observabilite | principe de relativité observationnelle ; délais = lettres (D-06) ; lecture terminale / de chemin compatible au suffixe ; équivalence ordinaire / ancrée en H0 / ancrée en toutes les coupes, trois relations distinctes ; congruence de Nerode sur 𝔐 seulement ; maximalité, coïncidence ssi congruence, projection surjective, inclusion stricte en général ; c-indépendance directe, dépendance indirecte via 𝔅_b^c ; ℓ infimum non nécessairement atteint, relatif au quadruplet ; monotonie (scission possible non garantie) ; système inverse, 4 objets distincts ; instanciation hybride complète non entreprise | aucune divergence |
| C-026 | anomalie commune | ANNEXE_G l.975 FR « la profondeur de séparation \eqref{eq:annexe-G-longueur-separation} » / EN « the separation depth » | eq:annexe-G-longueur-separation | ailleurs (G l.1086, 1228 ; L ; III) : « profondeur de séparabilité » / *separability depth* ; même objet ℓ ; label hérité « longueur-separation » | déjà arbitré côté EN (A-CS-54, écart #50 : « notions distinctes non uniformisées ») ; CS8 constate que l'équation citée est ℓ elle-même ; soumis à nouvel arbitrage : harmoniser en « profondeur de séparabilité » / *separability depth* dans les deux versions ; non bloquant |
| C-027 | concordance vérifiée | ANNEXE_H intégrale | thm:H-contenu-survivant, cor:H-prediction-prefixe, cor:H-localisation-bascules, prop:H-extinction-approchee | compression exacte (extinction exacte p=χ=θ=0) vs extinction approchée (énoncé conditionnel, QO-74, « ne doit pas être utilisée comme théorème acquis ») ; compression sans linéarité sous conditions structurelles ; (E3) inertie des variables omises (ssc) ; point de bascule = propriété locale, relatif à I ; frontière relative ∂_Λ, inclusion non égalité ; aucune topologie sur l'espace des contenus ; s*_80≃0,01627 ; obligation d'instanciation ouverte | aucune divergence ; « amorce/amorcées » → preconditioning (l.744, 814) relève de C-015 |
| C-028 | concordance vérifiée | ANNEXE_I intégrale | prop:I-etat-lent-aligne, lem:I-invariance-alignee | proposition de fermeture non principe universel ; (A3) décisive, ne découle pas de l'alignement (contre-exemple jouet) ; unicité de la carte seulement sur résumés atteints ; activité ponctuelle / locale / globale distinctes, codage 0/L/P+L ; ablation = cas suffisant, non définition ; accessibilité bilatérale ; référence d'attracteur = convention de protocole, existence non établie ; obligations d'instanciation ouvertes | aucune divergence |
| C-029 | incohérence linguistique anglaise mineure | ANNEXE_I l.568 EN « the inertia of $ssc$ » ; ailleurs « inertness » (l.17, 475, 579, 639) | — | FR « inertie » partout ; EN alterne inertia/inertness pour le même concept | proposition : uniformiser en « inertness » ; non bloquant |
| C-030 | concordance vérifiée | ANNEXE_J intégrale | prop:J-pli-couture | domaines causal ⊇ markovien ⊇ réalisable ; frontières relatives à D_r ; K_κ fermé, non frontière d'appropriation ; condition d'adhérence nécessaire et suffisante, régularité seule insuffisante sur domaine relatif (contre-exemple y≤0) ; types C/K partition, mixte transverse ; couture ≠ transition ; propension empirique ≠ théorème ; obligation d'instanciation ouverte | aucune divergence ; traduction de « pli/couture » par fold/seam cohérente (verbe « recoudre » → « seam (together) », légitime) |
| C-031 | concordance vérifiée | ANNEXE_K intégrale | thm:K-equivalence-plasticite, lem:K-identite-executions, cor:K-horloge-ontologie, prop:K-cinquieme-coordonnee, cor:K-invariance-frontiere, D-08 | identité des exécutions = obligation ouverte [OUVERT]/[OPEN] ; théorème = équivalence observationnelle conditionnelle [PROP-COND], non identité dynamique ; identification canonique non fixée (obligation) ; volet structurel (i) vs conditionnel (ii) ; indiscernabilité non étendue à toute expérience ; aucune minimalité dimensionnelle (5 non démontré) ; homéomorphisme = condition suffisante ; P6 exclut Zénon ; validation numérique hors preuve | aucune divergence |
| C-032 | incohérence linguistique anglaise mineure | ANNEXE_K l.330 FR « Une paire témoin » → EN « A control pair » ; l.273 même notion → « A witness pair » ; l.463 « un témoin du volet structurel » → « a control for » | prop:K-cinquieme-coordonnee, cor:K-horloge-ontologie | « témoin » au sens logique (contre-exemple) : *witness* adéquat ; *control* (sens expérimental) moins précis et incohérent avec l.273 | proposition : *witness pair* (l.330) et « a witness of / an illustration of » (l.463) ; non bloquant |
| C-033 | concordance vérifiée | ANNEXE_L intégrale | prop:L-inegalite-ultrametrique, cor:L-boules-budgets, cor:L-invariance-rebapteme | profondeur de séparabilité = infimum, non nécessairement atteint, convention inf∅=+∞ ; pseudo-ultramétrique sur 𝔛, ultramétrique seulement sur le quotient ; jauge admissible : stricte décroissance + φ(+∞)=0, pas de continuité ; mêmes comparaisons/filtration/boules, topologie non nécessairement (contre-exemple 1+e^{-r}) ; aucune géométrie intrinsèque indépendante de (𝔅,𝔯,c,φ) ; injection isométrique, surjectivité non établie ; application conditionnelle au lemme K ouvert ; seuil de séparation ≠ histoire séparatrice minimale ; arbre non causal ; « positif » → nonnegative (correct) | aucune divergence |
| C-034 | incohérence terminologique anglaise mineure | ANNEXE_L l.363 FR « \section{Arbre de séparabilité} » → EN « Separation tree » | — | partout ailleurs « séparabilité » → *separability* (G-glossaire) ; *Separability tree* plus fidèle | proposition ; non bloquant (lié à C-026) |
| C-035 | concordance vérifiée | fig/planche_{I,II,III}*.tex, iws-notations.sty, iws-unsrt-doi.bst | — | identiques octet à octet FR/EN (planches purement graphiques, sans texte) | — |
| C-036 | différence linguistique légitime | IWS_TOME_I_II_REFERENCES.bib | entrées mathlib / IWS-Lean | 4 champs traduits dans 2 entrées (note mathlib ; titre, howpublished, note IWS-Lean) ; commit 19ce946 et version v4.36.0 identiques | — |
| C-037 | concordance vérifiée | 5 figures EN (fig/scientifiques/en/) vs originales | fig:t2-trois-seuils, fig:t2-duree-appropriation, fig:t3-frontiere-reponse, fig:t3-raccord-frontiere, fig:t3-separabilite-budgets | sha256 EN = README ; originaux EN = FR octet pour octet ; Tome III : rejeu indépendant de cs7c_figures_III.py (matplotlib 3.10.9, données archivées IWS_1, aucune simulation, sorties dans le scratchpad) → FR identique pixel pour pixel (RGBA) aux 3 originaux, EN identique octet pour octet aux fichiers du dépôt ; un seul code, langue = dictionnaire de libellés ; Tome II : raster 110 dpi, zones de dessin sans différence au seuil 120/255 (écarts < seuil = anticrénelage), libellés vérifiés à l'œil ; traductions des libellés correctes (fronce → cusp, plafond → ceiling, ligne morte → dead line) | — — **rectificatif CS8-final** : identité au pixel exacte pour 2 figures sur 3 ; `figure_raccord_frontiere` : 213 pixels, 1 niveau sur 255 |
| C-038 | anomalie propre au français (historique) | figures FR F-III.3, F-III.9, F-III.10 | fig:t3-* | libellés sans accents : « frontiere », « inferieure », « superieure », « bornee », « reelles », « region de reorganisation », « approprie », « mnesique » (AN-CS7c-04, README) ; aussi cité dans la légende FR (« histoires reelles », écart #46) | proposition (non appliquée) : retracer les 3 PNG FR par cs7c_figures_III.py avec un dictionnaire FR accentué (aucune simulation) et corriger la légende #46 ; modifie la référence FR gelée → arbitrage requis |
| C-039 | anomalie commune (éditoriale) | tables des matières FR p.vi / EN p.vi | sections 37.10–37.14 | numéro collé au titre (« 37.13Rencontre », « 37.13Meeting ») : largeur réservée au numéro insuffisante pour 2+2 chiffres | proposition : élargir \l@section (ex. \renewcommand*\l@section{\@dottedtocline{1}{1.5em}{2.8em}}) ou tocloft ; non bloquant |
| C-040 | anomalie propre au français (éditoriale) | pages de partie FR (p.53, 71, 86, 100, 124, 140) | — | « partie I » en minuscule (\partname de babel-french) ; EN « Part I » | proposition : \addto\captionsfrench{\renewcommand\partname{Partie}} (ou équivalent babelprovide) ; non bloquant |
| C-041 | anomalie commune (éditoriale) | pages blanches de verso avant les pages de Tome (p.48, 50, 96, 98 dans les deux PDF) | — | en-tête courant du chapitre précédent imprimé sur une page vide | proposition : \cleardoublepage avec \thispagestyle{empty} (emptypage) ; non bloquant |
| C-042 | anomalie commune (éditoriale) | métadonnées des deux PDF | — | pdfinfo : Title et Author vides | proposition : \hypersetup{pdftitle=…, pdfauthor=BadH, pdflang=fr/en} ; modifierait les empreintes ; non bloquant |
| C-043 | anomalie commune (éditoriale) | planches I–III (p.17, 51, 99) | — | l'en-tête courant de la page de planche est celui de la section précédente (« POSITIONNEMENT BIBLIOGRAPHIQUE ») | proposition : \thispagestyle{plain} ou empty dans \planche ; non bloquant |
| C-044 | concordance vérifiée | structure des PDF | — | 337 p. chacun, A4 ; tables des matières : 386 entrées, mêmes numéros dans le même ordre ; écarts de pagination de ±1 p. à partir de 36.2 (admis, pagination non imposée) ; 5 figures, 0 flottant « Tableau » de chaque côté ; couvertures, pages de Tome, de partie, planches comparées visuellement | — |
| C-045 | différence éditoriale légitime (#40) | couverture | écart #40 | FR « IWS » / EN « IWS — Inner World System / Volume I » | proposition d'harmonisation : FR « IWS — Inner World System » + « Volume I » ; date à actualiser (C-005) ; décision d'auteur |
