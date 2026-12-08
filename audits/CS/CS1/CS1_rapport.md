# CS1 — Corrections mathématiques nécessaires et statuts

Statut : **validé** (message « Validation de CS1 et ouverture de CS2 », 8 décembre 2026), puis **clos** après application des arbitrages A-CS-12 à A-CS-15 et des vérifications complémentaires (§ 11). Branche `consolidation/cs`, sur `e6d9c77`. Le champ `commit_FR` du journal est renseigné par un commit documentaire ultérieur, qui référence le commit portant les modifications françaises.

Périmètre (CS0, `CS0_plan_travail.md` ; arbitrages A-CS-01 à A-CS-05 et A-CS-08) :
- les 15 entrées CN ;
- les statuts PR CS0-026 et CS0-124 ;
- le statut de CS0-095 ;
- les précisions strictement nécessaires à la validité d'une correction, marquées « anticipée en CS1 ».

Exclusions respectées :
- aucune modification de Lean, des tags historiques, de `main`, de `Volume_I/_EN_/` ni des archives G0 ;
- aucune démonstration Lean nouvelle, aucune simulation, aucune obligation ouverte résolue ;
- aucun enrichissement de CS3 ;
- aucun travail sur le volume II.

## 1. État de référence

| Élément | Valeur |
|---|---|
| Commits | dépôt IWS `e6d9c77` (branche `consolidation/cs`, issue de `a129eb6`) ; IWS-Lean `19ce946` |
| Compilation (pdfTeX 1.40.29, TeX Live 2026, séquence G0.0) | 309 pages ; 0 référence ou citation indéfinie ; 2 overfull (en-têtes) ; sha256 `b219f65c…5257` |
| Notations | `check_notations` conforme ; `render_registry --check` OK (306 objets) ; macros conformes |
| Tests G0 (`notations/scripts/tests`) | 3 échecs **d'environnement** (voir § 7) |

Le journal `audits/CS/JOURNAL_FR.csv` est ouvert. Il compte 14 champs et 55 lignes après la clôture (48 avant), générées par `audits/CS/CS1/scripts/journal_cs1.py` à partir du diff contre `e6d9c77`. Le champ `commit_FR` vaut « à attribuer (CS1 non commité) » et le champ `etat_EN` vaut « à faire » (report en CS7b).

## 2. Corrections par lot

Pour chaque correction, l'énoncé et les hypothèses sont repris des dossiers et des déclarations Lean citées dans `CS0_inventaire.csv`. La démonstration manuscrite est réécrite pour établir l'énoncé corrigé. Aucune démonstration n'est remplacée par un renvoi à Lean.

### Lot 1 — S1 (N1–N5) et propagation (CS1-L1-E01 à E14)

**Définition (N3, CS0-061 ; A-CS-03).** Un paragraphe « Équivalences ancrées » est ajouté en annexe G (`eq:annexe-G-equivalence-ancree`). La lecture ancrée au préfixe \(\mathcal H_0\) est l'observation de l'exécution concaténée \(\mathrm{Exec}_{\mathcal H_0}(X)\frown\mathrm{Exec}_{\mathcal H}(\Phi_{\mathcal H_0}X)\). Trois relations sont distinguées, toutes notées par dérivation de \(\sim_{\mathfrak B,\IWSRes}\) sans macro nouvelle :
- l'équivalence ordinaire ;
- l'équivalence ancrée en \(\mathcal H_0\), notée \(\sim^{\mathrm{anc}(\mathcal H_0)}\) ;
- l'équivalence ancrée à toutes les coupures, notée \(\sim^{\mathrm{anc}}\).

**Transport (N2, CS0-060).** `eq:annexe-G-transport` est énoncé pour les lectures terminales, et un affichage ancré est ajouté pour les lectures de chemin. La démonstration traite les deux cas à partir de la convention \(\Phi_{\mathcal H_1\cdot\mathcal H_2}=\Phi_{\mathcal H_2}\circ\Phi_{\mathcal H_1}\).

**Congruence de Nerode (N1, CS0-059).** `prop:G-congruence-nerode` comporte désormais deux énoncés :
- (i) pour une lecture terminale, l'équivalence ordinaire est une congruence ;
- (ii) pour une lecture de chemin compatible au suffixe, l'équivalence ancrée à toutes les coupures est une congruence.

Une remarque rappelle que l'équivalence ordinaire n'est pas une congruence pour une lecture de chemin (contre-exemple CE2 à quatre états). La démonstration de (ii) est ajoutée : stabilité par extension du préfixe d'ancrage, par la loi de composition.

**Cohérence (N4, CS0-062).**
- L'encadré « Vocabulaire » distingue :
  - le quotient d'observation complet ;
  - le quotient comportemental complet ;
  - le quotient comportemental complet ancré, avec sa projection.
- La phrase « classe stable par continuation », le tableau de portée, le tableau des notations (3 lignes) et la conclusion de G sont mis à jour.
- La ligne `lem:G-transport-prefixe` de la table est mise à jour.

**Vocabulaire (N5, CS0-063).** En annexe L, le quotient obtenu à budget complet est désormais « le quotient d'observation complet, qui coïncide avec le quotient de Nerode lorsque son équivalence est une congruence, en particulier pour une lecture terminale ».

**Introduction (CS0-064 ; A-CS-04).** `main.tex` l. 173 distingue le cas terminal (congruence) et le cas ancré. Le quotient d'une lecture de chemin y reste un quotient d'observation complet, et aucun quotient observationnel n'est assimilé à un quotient de Nerode.

**Registre.** L'objet `I.G.ANCHORED_EQUIVALENCE` est ajouté :
- phase CS1, DERIVED ;
- note de révision citant A-CS-03 et les déclarations Lean ;
- inséré par `registry_io` (aller-retour exact) ;
- `canonical.yaml` et `NOTATIONS.md` régénérés, fichiers `.sty` inchangés.

### Lot 2 — B (bornitude) et propagation au livre I (CS1-L2-E01 à E13)

**ζ ≥ 0 (CN-B-ζ, CS0-007 ; A-CS-02).** La borne \(B=\zeta\sqrt d+u_{\max}\) du forçage suppose \(\zeta\geq0\). L'hypothèse est ajoutée dans les sites suivants :
- l'annexe B : hypothèses, proposition, encadré des limites ;
- le livre I : estimation du flot, proposition, bilan l. 1198 ;
- les deux lignes de la table.

**(Z_R^♯) (CN-B-ZR, CS0-006).** (Z_R^♯) est désormais nommée comme la conjonction encadrée \(r_Je^{-2a\delta(\widehat R)}\leq\tfrac12\ \wedge\ R\geq2r_JR_\infty\), à la fois en B et au livre I.

**Démonstration (PR-B-franch, CS0-011, anticipée en CS1).** L'ancien argument de « premier franchissement » était circulaire. Il est remplacé par une récurrence sur les sauts, dans des fenêtres semi-ouvertes \(W_n\) de longueur \(\delta(\widehat R)\).
- Invariant : \(\mathcal L\leq(1+q)^{c}F_{t-n\delta}(R)\), avec \(F_s(R)=e^{-2as}R+R_\infty(1-e^{-2as})\).
- Dans chaque fenêtre, \(\mathcal L\) reste au plus \(\widehat R\).
- Au début de la fenêtre suivante, \(\mathcal L\) est au plus \(R/2+r_JR_\infty\), donc au plus \(R\).

La récurrence établit exactement l'énoncé corrigé, sous ζ ≥ 0, (S), ν(R̂) > 0 et (Z_R^♯). Le livre I en donne une esquisse non circulaire avec renvoi à l'annexe B.

### Lot 3 — H et I (CS1-L3-E01 à E06)

**CN-H2 (CS0-083).** `cor:H-equation-seuil` est remplacé par une caractérisation. Si \(S_{\mathcal A}\) est continue en \(b\) relativement à \(I\), alors \(b\) est un point de bascule si et seulement si :
- \(S_{\mathcal A}(b)=s^\star\) ;
- \(b\) est adhérent à \(\{S_{\mathcal A}<s^\star\}\).

Dans le cas d'une translation sur un intervalle, cette condition s'écrit \(b+\delta=s^\star\), \(b\) n'étant pas l'extrémité gauche de \(I\).

La démonstration établit les deux sens ; la réciproque n'utilise pas la continuité. Un paragraphe signale les cas de la tangence (solution sans bascule) et du saut (bascule sans solution). La clause d'orientation devient « à l'échange des valeurs 0 et 1 près ».

**CN-I6a (CS0-084).** `cor:I-localisation-bascules` (a) ajoute l'hypothèse que \(H\) est continue au point, relativement à \(I\). La définition du point de bascule est rappelée dans l'énoncé, et une démonstration de (a) est écrite. Elle mentionne le saut de \(H\) comme cas où l'inclusion est fausse sans cette hypothèse.

**CN-I-act (CS0-085).** L'activité locale est définie par une condition : tout voisinage de \(z\) contient une paire de points qui ne diffèrent que selon \(z_i\) et donnent des réponses distinctes. La forme « non-factorisation sur tout voisinage » est conservée comme équivalent exact, avec sa justification.

Le terme « Équivalemment » subsiste donc, mais il introduit désormais une équivalence vraie. Le choix de formulation était marqué « arbitrage oui » dans l'inventaire ; il est soumis à validation (§ 8).

### Lot 4 — J (CS1-L4-E01 à E04)

**CN-J4, CD-J2, CD-J6 (CS0-086 à 088).** Dans `prop:J-pli-couture`, l'hypothèse 4 porte désormais sur \(g_C\) continue sur l'intérieur relatif \(C^\circ\) (PD-J1, anticipée en CS1). La conclusion (1) devient
\[
\IWSFront\cap C^\circ=\{g_C=0\}\cap\overline{\{g_C>0\}}^{\,C^\circ}.
\]
L'égalité avec le niveau zéro a lieu si et seulement si tout zéro est adhérent à \(\{g_C>0\}\). Elle est garantie dans le cas suivant :
- \(D_{\mathrm r}\) contient un voisinage ambiant du zéro ;
- la différentielle y est non nulle.

La régularité seule ne suffit pas, comme le montre le contre-exemple \(D_{\mathrm r}=\{y\leq0\}\). L'argument « en l'absence de plateau » est remplacé (PD-J2, anticipée en CS1). La démonstration de (4) est corrigée par un argument sur les cellules \(C_j\) (adhérences contenues dans la couture). La ligne de la table est mise à jour.

### Lot 5 — L (CS1-L5-E01)

**CN-L-arbre (CS0-100).** La puce sur le dendrogramme parle désormais de « seuil de séparation ». Un paragraphe précise que l'infimum n'est pas nécessairement atteint et qu'il l'est pour des coûts entiers ou bien fondés. Le texte n'affirme plus qu'une bifurcation fait apparaître une histoire séparatrice de complexité correspondante.

### Lot 6 — Statuts de K et de D, introduction et table (CS1-L6-E01 à E12)

**K (CS0-095 ; A-CS-01).**
- K3 (`lem:K-identite-executions`) est `[OUVERT]`. Sa démonstration est retitrée « Esquisse de démonstration » et suivie d'un paragraphe « Statut ».
- K4 (`thm:K-equivalence-plasticite`) et K7 sont `[PROP-COND]`, sous la conclusion de K3 et (P5).
- Le corollaire L est « [PROP] ; cas K : [PROP-COND] » (PR-L-K, CS0-102, anticipée partiellement : condition du cas K seulement).
- Le livre III l. 2275 parle d'« instance conditionnelle » : l'identité des exécutions reste ouverte et l'équivalence observationnelle est conditionnelle.
- La conclusion de L est mise à jour.

**D (CS0-026 ; A-CS-05).** `prop:t2-branche-resistante` passe en `[PROP]`.
- Hypothèses : \(\lambda\geq0\), \(1/(1+\lambda)<\zeta<1\), \(\alpha,\beta,w>0\).
- Contenu : existence et unicité locales, pente, échange local de stabilité.
- Les valeurs numériques sont en `[PROP-NUM]`.
- La conclusion du livre II l. 1777 distingue la transcritique démontrée et la rupture de Hopf établie numériquement.

**Nomenclature (CS0-124).** Un paragraphe ajouté dans le statut du document (livre I) documente `[OUVERT]` et `[PROP-COND]` dans la table. La table ne comporte pas de colonne Lean (A-CS-08).

### Lot 7 — Clôture : arbitrages A-CS-12 à A-CS-14 et vérifications (CS1-L7-E01 à E15)

Voir § 11.

## 3. Correspondance CN ↔ modifications

| CS0 | Code | Modifications (journal) |
|---|---|---|
| 006 | CN-B-ZR | L2-E03, E04, E08, E09, E10, E11, E13 |
| 007 | CN-B-ζ | L2-E01, E04, E05, E06, E08, E09, E10, E11, E13 |
| 059 | N1 | L1-E06, E12 |
| 060 | N2 | L1-E04, E05, E12 |
| 061 | N3 | L1-E02/E03, E08, E13 (registre) |
| 062 | N4 | L1-E01, E02/E03, E06, E07, E09, E14 |
| 063 | N5 | L1-E10 |
| 064 | main.tex Nerode | L1-E11 |
| 083 | CN-H2 | L3-E01, E02, E03 |
| 084 | CN-I6a | L3-E04, E06 |
| 085 | CN-I-act | L3-E05 |
| 086 | CN-J4 | L4-E01, E02/E03, E04 |
| 087 | CD-J2 | L4-E01, E02/E03 |
| 088 | CD-J6 | L4-E02/E03 |
| 100 | CN-L-arbre | L5-E01 |
| 095 | K3 (statut) | L6-E01 à E05, E10, E11, E12 |
| 026 | branche résistante (statut) | L6-E07, E08, E09 |
| 124 | table (statuts) | L6-E06, E09 à E12, L7-E10 |
| CN-A-ζ (découverte CS1) | non-explosion de A | L7-E01 à E06 |

Les 15 CN historiques sont traitées et la liste est close. CN-A-ζ est recensée comme découverte de CS1 dans `CS1_inventaire_complementaire.csv` (CS1-D01) ; l'inventaire CS0 n'est pas modifié rétroactivement.

## 4. Précisions anticipées en CS1

| CS0 | Précision | Justification de la nécessité | Part restant en CS2 |
|---|---|---|---|
| 008 | PD-B-C : \(R_\infty\) au lieu de \(C\) dans (Z_R^♯) | la formule corrigée de (Z_R^♯) l'exige (exemple cité par le plan CS0) | — |
| 009 | PD-B-ν : hypothèse \(\nu(\widehat R)>0\) | sans elle, \(\delta(\widehat R)\) n'est pas défini et la récurrence est vide | forme par fenêtres admettant \(\nu=0\) |
| 011 | PR-B-franch : récurrence non circulaire | la démonstration doit établir l'énoncé corrigé | — |
| 089 | PD-J1 (intérieur relatif), PD-J2 (pas d'argument de plateau) | la conclusion (1) corrigée n'a de sens que sur \(C^\circ\) | PD-H1, PD-I2 |
| 102 | PR-L-K (partiel) : condition du cas K | le statut du corollaire L doit refléter A-CS-01 | reste de PR-L-K |

## 5. Contrôles notationnels, labels et renvois

`python3 -I audits/CS/CS1/scripts/ctrl_cs1.py` donne le résultat **conforme**.

| Contrôle | Résultat |
|---|---|
| C1 : formes fautives (16 motifs, dont « r_JC », « quotient de Nerode lorsque le budget est complet », « premier franchissement », « instance exacte ») | absentes |
| C2 : formes corrigées (8 motifs) | présentes |
| C3 : statuts de la table (12 énoncés) | conformes |
| C4 : labels | 526 labels FR ; 0 renvoi non résolu ; un seul label nouveau, `eq:annexe-G-equivalence-ancree`, qui est aussi le seul label FR absent de `_EN_` (attendu pour CS7b) |
| Registre | 307 objets ; `render_registry --check` OK ; `check_notations` conforme ; `check_macros_latex` conforme |

## 6. Compilation LaTeX

| | Référence | CS1 |
|---|---|---|
| Pages | 309 | 312 |
| Références et citations indéfinies | 0 | 0 |
| Overfull | 2 (en-têtes) | 0 |
| Avertissements LaTeX, erreurs | 0 | 0 |
| sha256 du PDF | `b219f65c…5257` | soumission : `04dc2d31…4275` ; clôture : `6ca8e6e724eb54313c1c61927c35183301937afe4782fcfe0b9894921fb2a159` |

Deux débordements nouveaux sont apparus et ont été corrigés : B l. 1029 par un `array`, G l. 1086 par un `gathered`.

**Ces contrôles sont textuels.** Ils ne constituent pas une preuve de cohérence scientifique. La cohérence a été établie par la relecture des démonstrations corrigées (§ 2) et sera contrôlée transversalement en CS4.

## 7. Tests G0

La suite G0 donne 10 échecs, tous classés. Les tests G0 ne sont pas modifiés. Les archives G0 réécrites par `test_build_sans_erreur` sont restaurées automatiquement.

- **3 échecs d'environnement**, présents aussi à la référence : `test_iws_lean_non_modifie` et les deux tests différentiels documentaires. Le `main` d'IWS-Lean est postérieur au commit gelé de G0.
- **4 échecs dus au registre** : l'objet CS1 `I.G.ANCHORED_EQUIVALENCE` ne figure pas dans les archives G0, qui n'ont pas été réécrites (A-CS-03).
- **1 échec de décompte** : `test_check_depot` attend 306 objets et en trouve 307.
- **2 échecs liés au manuscrit**, avec leurs causes exactes (vérifiées contre la référence) :
  - `test_persistance_reproductible` : 4 sites rédactionnels G0 sur 98 sont absents, tous réécrits par une modification CS1 autorisée :
    - G0 L1-E03 (encadré Vocabulaire de G) : le texte G0 portait l'énoncé faux corrigé par N4 (CS1-L1-E02) ;
    - G0 L4-E07 (registre de statut de K) : mention de l'obligation ouverte (A-CS-14, CS1-L7-E09) ;
    - G0 L4-E08 (ligne de K4 dans la table) : qualification « observationnelle, conditionnelle » (A-CS-01, CS1-L6-E10) ;
    - G0 L4-E11 (corollaire L) : séparation en volets (A-CS-13, CS1-L6-E03, L7-E11).
    La terminologie G0 « présentations état--loi » est conservée dans les quatre cas.
  - `test_sites_finaux_a_jour` : seul le site LX-02 (livre I l. 626) diffère de la référence ; il est décalé de 2 lignes par l'insertion CS1-L6-E06 (l. 36–37). Les 18 autres références sont identiques.

La classification est validée (validation de CS1, § 4). Elle distingue la **reproductibilité historique de G0**, que ces tests mesurent sur l'état figé de G0.9, de la **conformité de l'état courant**, mesurée par `ctrl_cs1.py`, `check_notations`, `render_registry --check` et `check_macros_latex`. Un dispositif distinct de contrôles courants CS sera construit en CS2, sans neutraliser les contrôles existants.

Correction d'une note antérieure : à la référence, la suite G0 n'est pas entièrement propre (3 échecs d'environnement).

## 8. Anomalies et points soumis à validation (état à la soumission ; décisions au § 11)

1. **Signe de ζ hors inventaire.** Le même défaut que CN-B-ζ existe en annexe A l. 732 (non-explosion, \(B=\zeta\sqrt d+u_{\max}\)) et au livre I l. 493, l. 712 et l. 1227. Ces sites ne sont pas modifiés ; arbitrage demandé : étendre A-CS-02 à ces sites ? Le module Lean de l'annexe A (`FlowHyp`) ne contient pas d'hypothèse \(\zeta\geq0\), et A-CS-02 exclut la variante \(|\zeta|\).
2. **Interprétations à confirmer.**
   - Le statut composite du corollaire L, « [PROP] ; cas K : [PROP-COND] ».
   - `cor:K-horloge-ontologie` reste `[PROP]` alors qu'une partie en dépend de K, et A-CS-01 ne le mentionne pas.
   - La preuve de K3 est retitrée « Esquisse » et suivie d'un paragraphe « Statut ».
   - La formulation retenue pour CN-I-act (§ 2, lot 3).
3. **Codes « L » des tables du livre III.** Ces codes dépendent de la définition corrigée de l'activité locale ; à vérifier en CS5 et CS4.
4. **`main.tex` l. 173 et 178.** L'expression « complexité minimale » subsiste ; elle relève de PR-L-c et PR-L-can (CS2).
5. **Propagation vérifiée sans modification.**
   - CN-H2 : aucun site du livre III n'utilise l'équation de seuil.
   - J : le livre III l. 2171 et les légendes de figures sont compatibles.
   - S1 : la phrase de L « active dans un voisinage plus large » et le livre III l. 424 sont conservés.
6. **Hors périmètre.** Les enrichissements E1–E6 de S1 et ceux de CS0_enrichissements relèvent de CS3.

## 9. Fichiers (à la clôture)

**Modifiés.**
- Annexes B, G, H, I, J, K et L.
- Livres I, II et III.
- `TABLE_ENONCES.tex`, `main.tex`.
- `notations/registry.yaml`, `canonical.yaml`, `NOTATIONS.md`.

**Créés.**
- `audits/CS/JOURNAL_FR.csv`.
- `audits/CS/CS1/CS1_rapport.md`.
- `audits/CS/CS1/scripts/journal_cs1.py`.
- `audits/CS/CS1/scripts/ctrl_cs1.py`.
- `audits/CS/CS1/CS1_inventaire_complementaire.csv`.

Modifiés en plus à la clôture : annexe A.

**Inchangés.** Lean, tags, `main`, `Volume_I/_EN_/`, archives G0, inventaire CS0, fichiers `.sty`.

## 10. Prochain objectif

1. Commit du jalon CS1 : `3580b46304d087432c1cff78b963b5737ab9a657`. Le champ `commit_FR` des 55 lignes du journal référence ce commit ; il est renseigné par un commit documentaire distinct (le journal est désormais généré à partir de ce commit, et non de l'arbre de travail).
2. Ouverture de CS2 (autorisée) : tableau préalable des entrées, puis PD, PR, O, OI et HP.

## 11. Clôture : arbitrages A-CS-12 à A-CS-15 et vérifications complémentaires

### A-CS-12 — CN-A-ζ

- **Certification examinée.** La non-explosion du noyau hybride de A est certifiée dans `IWS/Core/NonExplosion/` :
  - `DiniBounds.inner_V_F_A_V_le` majore ⟪V_i, F_V⟫ par ‖V_i‖(‖H_i‖ + |ζ|√d + u_max) ;
  - `MaxEnergyAndPressure.eventually_slope_Y_lt` utilise Y + (|ζ|√d + u_max) ;
  - la constante `boundL` de `HybridContinuation` contient |ζ|√d.

  Aucune hypothèse de signe sur ζ n'y figure.
- **Décision appliquée.** La majoration certifiée utilise |ζ|. La formule du manuscrit est donc alignée sur `B = |ζ|√d + u_max`. Le théorème de A n'est pas restreint, et aucune démonstration nouvelle n'est nécessaire : la démonstration manuscrite reste valable mot pour mot avec cette constante, et la phrase de majoration du couplage le dit (« quel que soit le signe de ζ »).
- **Sites, examinés un par un.**

| Site | Rattachement | Traitement | Journal |
|---|---|---|---|
| annexe A l. 732 (+ l. 779–780) | A (non-explosion) | `B = |ζ|√d + u_max` ; majoration du couplage explicitée | L7-E01, E02 |
| livre I l. 495 (couplage relationnel) | A (description du modèle) | « borne la norme de ce terme par |ζ|√d » | L7-E03 |
| livre I l. 714 (absence d'explosion pendant le flot) | A | `B = |ζ|√d + u_max` | L7-E04 |
| livre I l. 1232 (accumulation de sauts) | A (estimation de flot reprise pour l'exécution hybride) | `B = |ζ|√d + u_max` | L7-E05 |
| livre I l. 944 (bornitude) | B | ζ ≥ 0 conservé (A-CS-02) ; la constante est écrite `|ζ|√d + u_max = ζ√d + u_max` pour la raccorder à la définition de l. 714 | L7-E06 |

L'annexe B est inchangée : ζ ≥ 0 et les constantes certifiées de B (`B := ζ√d + u_max`) sont conservés.

### A-CS-13 — Corollaire L

Le statut composite est validé. `cor:L-invariance-rebapteme` comporte désormais deux volets :
- (i) **Résultat général**, [PROP] : toute équivalence de présentation qui conserve les cartes de réponse conserve ℓ et d ;
- (ii) **Application conditionnelle**, [PROP-COND] : application aux présentations de K, sous la conclusion de K3 et (P5).

La démonstration est séparée de même. Le volet (ii) est déclaré « pas plus établi que la conclusion du Lemme K3 » (CS1-L6-E03, L7-E11).

### A-CS-14 — `cor:K-horloge-ontologie` et K3

Dépendances examinées : HK4_rapport, HK5_correspondance l. 115–117.
- **Points 1–2 (insuffisance d'un résumé, activité d'une coordonnée)** : contenu structurel démontré sans condition, certifié par `not_isSufficientSummary_of_witness` et `not_factor_fifth`. Statut : volet (i), [PROP].
- **Sous-détermination loi/état** : dépend de K3 et (P5), certifiée par `experiment_indistinguishable (hK3) (hP5)`. Statut : volet (ii), [PROP-COND].
- **Point 3 (loi d'usage, échelle de temps)** : hors périmètre de la certification (HK5 : N). Il est retiré de l'encadré et requalifié en interprétation non établie.

Les volets sont séparables, d'où le statut composite « [PROP] ; volet (ii) : [PROP-COND] » (table, CS1-L7-E10). Une démonstration courte des deux volets est ajoutée. La validation numérique est rattachée au volet (i), et le registre de statut de K est mis à jour.

K3 : le titre devient « Argument de correspondance --- obligation de preuve ouverte ». L'argument historique est conservé. Le paragraphe « Statut » explicite ce qui reste à démontrer :
- (a) l'instanciation des deux présentations dans une même sémantique hybride ;
- (b) l'identité des exécutions à partir d'hypothèses qui ne la contiennent pas déjà, alors que (P4) paraît la présupposer.

La portée de l'indiscernabilité, restreinte à la classe 𝔅 (PR-K-exp, CS0-093), reste en CS2.

### A-CS-15 — Activité locale

La définition par paire séparatrice dans tout voisinage est validée. L'équivalence avec la non-factorisation locale est établie dans le texte : une factorisation sur U existe exactement lorsque U ne contient aucune paire séparatrice. Le mot « Équivalemment » est donc conservé. La vérification des codes L du livre III est reportée à CS5 puis CS4 (CS1-D03).

### Vérifications complémentaires

1. **Branche résistante (D5b, D6).**
   - Existence locale, unicité, pente −w/α et signe x < 0 pour g > g_c (D5b : `xRes`, `hasDerivAt_xRes`, `xRes_neg_of_gt`) : hypothèses λ ≥ 0, 1 < ζ(1+λ), ζ < 1, α, β, w > 0, **sans hypothèse de friction**. Ce sont exactement celles de la proposition.
   - Échange local de stabilité (D6 : `unstable_branch_of_lt`, `locallyExponentiallyStable_branch_of_gt`, `transcritical_bifurcation`) : il exige **en plus** γ₀ > 0 et γ₁ ≥ 0, qui sont les conditions de friction du modèle (livre I, définition de Γ).
   - La proposition n'affirme pas l'échange de stabilité. En revanche, la conclusion du livre II l. 1777 attribuait la transcritique aux seules hypothèses de la proposition ; elle distingue maintenant les deux volets et nomme la friction (CS1-L7-E15). L'explicitation des hypothèses dans l'annexe D (PR CS0-025) reste en CS2.
2. **Condition différentielle de CN-J4.** Sa portée est exacte : il faut un zéro q dans C°, D_r contenant un voisinage ambiant de q, g_C différentiable en q et une différentielle non nulle. La démonstration rend explicite l'étape « C° contient un voisinage ambiant de q » (CS1-L7-E13). La remarque sur l'hypersurface locale (valeur régulière, classe C¹) est conservée telle quelle ; PR-J3 la traitera en CS2.
3. **CD-J6.** L'énoncé (4) est reformulé en inclusion exacte : pour deux cellules de signatures différentes, adh C ∩ adh C′ ⊆ K_κ, les adhérences étant prises dans D_r (CS1-L7-E12). La démonstration utilise les ouverts C_j de la définition de K_κ.
4. **Atteinte de l'infimum dans L.** La condition de non-vacuité est maintenant explicite : l'ensemble des histoires séparatrices est non vide et l'ensemble de leurs complexités est bien fondé, en particulier si elles sont des entiers naturels ou en nombre fini. Sans séparatrice, la profondeur est +∞ et n'est réalisée par aucune histoire (CS1-L7-E14).
5. **Notation de l'ancrage.** Les deux notations sont distinctes à chaque occurrence, y compris dans le tableau des notations et dans la proposition de Nerode :
   - \(\sim^{\mathrm{anc}(\mathcal H_0)}\) : ancrage au préfixe fixé H₀ ;
   - \(\sim^{\mathrm{anc}}\) : ancrage à toutes les coupures.

   La congruence (ii) porte sur la seconde. Aucune modification n'a été nécessaire.

### Contrôles de clôture

- `ctrl_cs1.py` : **conforme**.
  - C1 : 20 motifs fautifs absents, dont `B=\zeta\sqrt d` et l'ancien titre « Esquisse de démonstration ».
  - C2 : 13 formes corrigées présentes.
  - C3 : 13 statuts conformes, dont `cor:K-horloge-ontologie`.
  - C4 : 526 labels, 0 renvoi non résolu.
  - C5 : 10 échecs G0, tous classés ; archives intactes.
- `check_notations` conforme ; `render_registry --check` OK (307 objets) ; `check_macros_latex` conforme.
- Compilation : 312 pages ; 0 référence ou citation indéfinie ; 0 overfull ; 0 avertissement ; 0 erreur.
- `Volume_I/_EN_/` identique à `e6d9c77` ; archives G0 intactes ; inventaire CS0 intact. Aucun tag n'est créé ou déplacé.
- IWS-Lean : HEAD `19ce946`, non modifié par CS. Une modification locale de `lakefile.toml` préexistait à la session ; elle n'est ni de CS ni touchée par CS.
