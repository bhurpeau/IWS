# CS0 — Conception de la consolidation scientifique et éditoriale du volume I

- **Programme** : CS (consolidation scientifique et éditoriale du volume I), distinct de G0, des
  campagnes Lean et de CD0.
- **Jalon** : CS0, inventaire et conception. **Statut : validé et clos** (message « IWS — Validation
  de CS0 et ouverture de CS1 », 8 décembre 2026). Arbitrages définitifs : § 9.
- **Date** : 7 décembre 2026.
- **Références figées**

  | Élément | Valeur |
  |---|---|
  | IWS-Lean | `main`, `19ce946` (CD0 clos) ; 2337 théorèmes, critère global |
  | Manuscrit IWS | `main`, `a129eb6` ; `Volume_I/` identique au tag `iws-notations-v1.0` (`6ec4905`) |
  | Référence notationnelle | `iws-notations-v1.0` (`6ec4905`) |
  | Version anglaise | `Volume_I/_EN_/` (non suivie par Git) ; empreinte globale des 18 sources `.tex` : `c3f46d7f…af50e` (SHA-256 de la liste des SHA-256) |

- **Version de référence** : la version française. La version anglaise n'est ni modifiée ni
  harmonisée avant CS7.

## 1. Exclusions respectées pendant CS0

Aucun manuscrit modifié (français ou anglais) ; aucun module Lean, tag ni dépendance modifié ;
aucune obligation ouverte traitée ; aucune campagne de formalisation ni simulation lancée ; volume II
et réserves de recherche non abordés. Les seuls fichiers créés sont ceux de `audits/CS/CS0/`, non
commités. Aucun arbitrage scientifique n'est appliqué : les points à trancher sont listés au § 7.

## 2. Organisation documentaire proposée

```
IWS/audits/CS/
  CS0/                          inventaire et conception (présent jalon)
    CS0_conception.md           ce document : cadre, méthode, constats, arbitrages, traçabilité EN
    CS0_inventaire.csv          inventaire exhaustif (127 entrées, identifiants CS0-001…127)
    CS0_dependances.md          cartographie des dépendances, propagations, lots
    CS0_enrichissements.md      arbitrage proposé des enrichissements
    CS0_numerique.md            résultats numériques et effet des corrections
    CS0_plan_travail.md         programme CS1–CS8, dépendances, arbitrages
    CS0_ecarts_EN_motifs.csv    écarts notationnels FR/EN agrégés par motif G0 (98 motifs)
    CS0_ecarts_EN_sites.csv     écarts FR/EN site par site (755 sites G0 du volume I)
    scripts/ecarts_en.py        générateur des deux tableaux précédents (lecture seule)
  CS1/ … CS8/                   un dossier par jalon (rapport, journal des modifications)
  JOURNAL_FR.csv                journal de traçabilité des modifications françaises (§ 6), ouvert en CS1
  EN_reference.md               inventaire et empreintes de la référence anglaise versionnée (A-CS-09)
```

Le dossier est placé dans le dépôt IWS (et non dans IWS-Lean) parce que CS porte sur le manuscrit ;
il suit le modèle de `audits/G0/`. Branche `consolidation/cs`, créée depuis `a129eb6` (validation de CS0) ; `main` et les tags
historiques ne sont pas modifiés.

## 3. Corpus examiné et méthode

**Corpus** : livres I–III, `main.tex`, annexes A–L, `TABLE_ENONCES.tex`, bibliographie
(13 entrées) ; README et dossiers de IWS-Lean (`B4_*`, `E4_*`, `G11a_*`, `G11b_*`, `S1_*`,
`audit_usages_S1`, `HK5_*`, `L4_*`, `CD0_rapport`) ; registres G0 (`RESERVES.md`, `STATUS.md`,
`notations/`, lots G0.7–G0.9) ; annexe F ; version anglaise `_EN_`.

**Sens du travail** (inversé par rapport à la formalisation) : pour chaque résultat, correction ou
précision établie dans Lean, retour au manuscrit actuel pour (i) vérifier l'état d'intégration
(contrôle textuel à `a129eb6`), (ii) repérer les sites directs, puis (iii) rechercher les sites
indirects dans les trois livres, l'introduction, la table, les figures et l'annexe F.

**Classes de l'inventaire** : CN, PD, PR, E, OI, O, NUM, R, SIG (signalement documentaire), comme
demandé. Deux classes techniques sont ajoutées et signalées : **HIST** (correction historique déjà
intégrée, présente pour interdire sa réintroduction) et **HP** (hors périmètre : approximation ou
élément exclu de la certification, qui n'est ni une réserve de recherche ni un résultat numérique).
Les corrections de démonstration CD-J2 et CD-J6 sont classées CN, sous-classe « démonstration ».
Les identifiants historiques (N1–N5, CN-B-ZR, PD-E-χ, CN-H2, R-G0-17, A-G02-16…) sont conservés
dans la colonne `id_historique`, avec leur dossier de provenance.

**Ce qui n'est pas fait** : transcrire le corpus Lean ; reprendre les tableaux de correspondance
ligne à ligne (ils restent la référence fine) ; décider des arbitrages.

## 4. Bilan de l'inventaire

| Classe | Entrées (lignes) | À intégrer | Déjà intégrées / sans objet / à vérifier |
|---|---|---|---|
| HIST | 5 (regroupant 11 anomalies G0) | 0 | 5 intégrées |
| CN | 15 (N1–N5, CS0-064, CN-B-ZR, CN-B-ζ, CN-H2, CN-I6a, CN-I-act, CN-J4, CD-J2, CD-J6, CN-L-arbre) | 15 | 0 |
| PD | 13 | 10 | 1 retirée (PD-E-g) ; 2 partielles ou à vérifier (A, D8a) |
| PR | 33 | 26 | 1 conservée (D4) ; 6 partielles ou à vérifier |
| E | 26 | selon arbitrage (`CS0_enrichissements.md`) | E-E-int déjà dans le texte ; B6 et C-ζ sans objet manuscrit |
| O | 8 | déclarations de limite | — |
| OI | 4 | déclarations de limite | — |
| NUM | 5 | reformulations ciblées | — |
| R | 9 | aucune intégration | — |
| HP | 4 | conservation des limites | — |
| SIG | 5 | non résolus ; vérification des renvois | — |
| **Total** | **127** | | |

**Aucune correction CN n'a été intégrée** au manuscrit depuis la formalisation : `Volume_I/` à
`a129eb6` est identique au tag `iws-notations-v1.0` (contrôles textuels : « r_JC » présent en B et
livre I, aucune occurrence de « ancrée » dans l'énoncé de Nerode, « quotient de Nerode » en L
l. 406). Les seules corrections scientifiques déjà intégrées sont les corrections historiques de D
(A-G02-14, -15, -16) et les arbitrages notationnels G0.7.

## 5. Constats transversaux nouveaux (non couverts par les dossiers Lean)

| # | Constat | Entrée |
|---|---|---|
| T1 | `main.tex` l. 173 affirme que, sur le monoïde complet, « l'équivalence en réponse est stable par préfixage et définit une congruence comportementale ». C'est le motif réfuté par S1 pour les lectures de chemin. L'audit `audit_usages_S1.md` ne couvrait que le livre III et H–L. | CS0-064 |
| T2 | Le livre I (l. 1035–1182) reproduit intégralement l'argument de combinaison de B : CN-B-ZR, CN-B-ζ, PD-B-C, PD-B-ν et PR-B-franch s'y propagent. | CS0-006 à 011 |
| T3 | `prop:t2-branche-resistante` est `[PROP-NUM]` dans le livre II et la table, alors que son contenu qualitatif est démontré (D5b, D6) et que `prop:D-bifurcation-transcritique` est `[PROP]`. | CS0-026 |
| T4 | Le livre III (l. 2275) écrit que l'équivalence des présentations « est établie » à l'annexe K ; la table classe `lem:K-identite-executions` et `thm:K-equivalence-plasticite` en `[PROP]`, alors que K3 reste une obligation ouverte dans Lean (R-G0-17). | CS0-095 |
| T5 | Le livre II (l. 1159–1185, table l. 1203) parle de la stabilité du « cycle réduit » pour ce qui est la stabilité de Floquet du repos périodique (PR-E-stab), et présuppose un cycle unique par `g` (PD-E-𝓜). | CS0-035, 039 |
| T6 | Le livre II (l. 1096–1099) présente l'existence du cycle comme résultat de résolution numérique ; elle est désormais démontrée (E-E-cyc) ; l'attractivité reste numérique. | CS0-043 |
| T7 | La table des énoncés porte des statuts `[PROP]` pour quatre énoncés réfutés ou corrigés (Nerode, H-équation de seuil, I-localisation, J-pli-couture). | CS0-124 |
| T8 | Le manuscrit ne mentionne nulle part la formalisation Lean ; toute « mention avec renvoi à Lean » suppose une décision éditoriale préalable (forme du renvoi, références bibliographiques). | CS0-125 |
| T9 | Les légendes de `fig:t3-separabilite-budgets` (« seuils ») et `main.tex` l. 177 (dendrogrammes) sont des sites indirects de CN-L-arbre ; `fig:t3-raccord-frontiere` est un site indirect de CN-J4 / PD-J-switch. | CS0-086, 090, 100 |

## 6. Dispositif de traçabilité pour l'harmonisation anglaise (préparation de CS7)

### 6.1 État de la version anglaise (`Volume_I/_EN_`)

- **Annexes A–L** : identiques octet pour octet aux copies `iws-lean/tex/` (instantané du
  23 septembre 2026, commit IWS-Lean `4bebae9`), donc **antérieures à G0** et à `g0-baseline`.
- **Livres, `main.tex`, table, bibliographie, figures** : présents ; mêmes labels que la version
  française (parité stricte des `\label` sur les 18 fichiers : aucun label propre à l'une des deux
  versions).
- **Macros** : aucune macro de `iws-notations.sty` n'est employée (`\IWSRes`, `\IWSProbe`, … :
  0 occurrence), contre 502 lignes en contenant dans la version française.
- **Corrections scientifiques historiques absentes** : `ζ_min` (D l. 1919–1947, livre II l. 816–861),
  « They almost cancel » (D l. 793), `−2.1774` et `0.3216` (livre II l. 482–484, D l. 809, F l. 319).
- **Notations G0 absentes** : `R_b` et `r_J(R+C)` au livre I (l. 1048–1118), `\rho` pour la lecture,
  `u` pour la sonde, `\Sigma` pour la frontière, `a_1, a_2` du développement, `\vartheta`, etc.

### 6.2 Trois périmètres cumulatifs de CS7

1. **Couche G0 notationnelle et scientifique** (rattrapage) : les 755 sites G0 du volume I
   (lots L1–L6, A15, H816) : 678 substitutions et 77 interventions rédactionnelles, dont les
   corrections scientifiques A-G02-14, -15, -16. Inventaire : `CS0_ecarts_EN_sites.csv` (site par
   site, avec contexte français) et `CS0_ecarts_EN_motifs.csv` (98 motifs). Les colonnes
   d'occurrences anglaises sont **indicatives** : `u`, `D`, `\rho`, `\Omega` désignent plusieurs
   objets ; un compte anglais supérieur au nombre de sites G0 est attendu et ne signifie pas un
   remplacement à faire. **Aucun remplacement textuel aveugle.**
2. **Couche de dérive antérieure à G0** : différences éventuelles entre l'instantané anglais et
   `g0-baseline` (`c74fa04`) ; non mesurée en CS0 (absence de version anglaise de `g0-baseline`) ;
   comparaison structurelle et scientifique à faire en CS7.0.
3. **Couche CS1–CS6** : modifications scientifiques et éditoriales journalisées (§ 6.3).

### 6.3 Journal des modifications françaises (ouvert en CS1)

Chaque modification de la version française reçoit une ligne de `JOURNAL_FR.csv` :

| Champ | Contenu |
|---|---|
| `id_mod` | `CSn-Lk-Enn` (jalon, lot, entrée) |
| `id_cs0` | entrée de l'inventaire (`CS0-0xx`) |
| `fichier_FR`, `label`, `lignes_avant`, `lignes_apres` | localisation (le label fait foi) |
| `nature` | correction, hypothèse, définition, nouveau résultat, terminologie, notation, renvoi, figure, tableau, bibliographie, table des énoncés, limite / obligation |
| `texte_avant`, `texte_apres` | extraits exacts |
| `objet_math` | objet mathématique concerné (identifiant du registre `notations/registry.yaml` si existant) |
| `site_EN` | fichier et label anglais correspondants (même label) |
| `traduction_requise` | scientifique / notationnelle / linguistique |
| `commit_FR` | commit de la modification |
| `etat_EN` | à faire, fait (commit), vérifié (CS8) |

### 6.4 Contrôles à prévoir en CS7 (au-delà d'une comparaison textuelle)

Symboles et signification (registre `notations/registry.yaml`, `canonical.yaml`) ; indices,
exposants et conventions typographiques (`conventions.yaml`) ; espaces, ensembles, domaines
(`D_{\mathrm r}`, `𝔅`, `𝔐`, `𝔛`) ; opérateurs et applications (`Φ_𝓗`, `𝓡^{𝔅,𝔯}`) ; prédicats et
relations d'équivalence (`∼_{𝔅,𝔯}`, équivalence ancrée) ; macros et leurs usages (adoption de
`iws-notations.sty`, `forbidden_patterns.yaml`) ; équations, figures et tableaux ; glossaires et
tables de notation ; labels et renvois. Les 65 collisions documentées (`collisions.yaml`) servent de
liste de contrôle des notations polysémiques (`θ`, `s`, `D`, `Λ`, …).

### 6.5 Correspondance bilingue de CS8

Tableau par énoncé (label) : objet mathématique, hypothèses, conclusion, statut, notations, limites
déclarées, renvois ; une ligne par label de la table des énoncés, puis par définition et par
limite / obligation ouverte. Critère : identité des objets, non seulement concordance textuelle.

## 7. Arbitrages demandés avant CS1

| Code | Question | Recommandation |
|---|---|---|
| A-CS-01 | K3 / R-G0-17 : statut de `lem:K-identite-executions` et `thm:K-equivalence-plasticite` dans la table, formulation du livre III l. 2275 | `[PROP-COND]` ou mention explicite de (P4) comme hypothèse, sans résoudre l'obligation |
| A-CS-02 | CN-B-ζ : `0 ≤ ζ` ou `|ζ|` | `0 ≤ ζ` (forme certifiée) |
| A-CS-03 | Notation de l'équivalence ancrée (`∼^{anc}` provisoire) | à fixer avec le registre ; entrée nouvelle dans `registry.yaml` |
| A-CS-04 | Niveau de détail de la correction de `main.tex` l. 173 | une phrase « pour une lecture terminale ; ancrée pour une lecture de chemin » |
| A-CS-05 | Statut de `prop:t2-branche-resistante` | `[PROP]` sous hypothèses explicites, valeurs `[PROP-NUM]` séparées |
| A-CS-06 | Intégration de E-E-cyc dans le corps du livre II | oui (une proposition courte) |
| A-CS-07 | PD-L-ex : triplet de l'exemple de L | définition par l'auteur ; à défaut, la reconstitution `Toy.R3` explicitement présentée comme exemple |
| A-CS-08 | Forme du renvoi à la formalisation Lean (note de certification, colonne « Lean » de la table, références) | note de certification dans « Statut du document » + références bibliographiques ; pas de noms de déclarations dans le corps des livres |
| A-CS-09 | Source anglaise de référence : `_EN_` est-elle la version à harmoniser, et doit-elle être versionnée avant CS7 ? | versionner `_EN_` tel quel dans un commit séparé, sans modification, pour fixer l'état de départ de CS7 |
| A-CS-10 | Liste des enrichissements retenus | voir `CS0_enrichissements.md` |
| A-CS-11 | Statut des questions ouvertes de E dans le manuscrit (`[OUVERT]` explicites) | les déclarer dans E et une phrase de synthèse dans le livre II |

## 8. Difficultés et limites de CS0

- Les sites indirects ont été recherchés par mots-clés et lecture ciblée ; une lecture intégrale
  ligne à ligne des trois livres sous l'angle de chaque correction reste à faire en CS4.
- Les hypothèses « exactes » sont reprises des dossiers validés (et vérifiées dans le code pour D5b,
  D6) ; elles seront recopiées depuis les déclarations Lean au moment de chaque modification.
- La dérive entre l'instantané anglais et `g0-baseline` n'est pas mesurée (§ 6.2, point 2).
- Aucune vérification de compilation LaTeX n'a été faite (aucun fichier source modifié).

## 9. Arbitrages définitifs (validation de CS0, 8 décembre 2026)

Le présent dossier est **validé** : livrables, organisation sous `audits/CS/`, 127 entrées et
17 champs, classes HIST et HP, dépendances, journal `JOURNAL_FR.csv`, dispositif de préparation de
l'harmonisation anglaise (755 sites G0, 98 motifs). **Limite conservée** : la recherche des sites
indirects est ciblée ; elle ne constitue pas une lecture exhaustive des trois livres (CS4).

| Code | Décision |
|---|---|
| A-CS-01 | K3 : `[OUVERT]`, obligation dynamique non déchargée ; K4 : `[PROP-COND]` sous les hypothèses exactes certifiées ; K7 et corollaire K de L : `[PROP-COND]`. Corriger le livre III et la table ; distinguer identité dynamique des exécutions et équivalence observationnelle conditionnelle ; R-G0-17 préservée dans sa composante dynamique ouverte ; documenter `[OUVERT]` et `[PROP-COND]` dans la nomenclature générale |
| A-CS-02 | `0 ≤ ζ` ; aucune variante `|ζ|` ; propagation au livre I (démonstrations, conclusions) et à la table |
| A-CS-03 | Notation dérivée de `∼_{𝔅,𝔯}` avec exposant `anc`, conforme au registre G0 ; trois relations distinguées (ordinaire ; ancrée en un préfixe fixé ; ancrée à toutes les coupures admissibles) ; notation de la dernière identique en français et en anglais ; inscription au registre ; macros seulement si elles simplifient ; contrôles notationnels mis à jour sans réécrire les archives G0 |
| A-CS-04 | Correction de `main.tex` : cas terminal et cas ancré, conditions de S1 ; aucun quotient observationnel assimilé à un quotient de Nerode |
| A-CS-05 | `[PROP]` pour le contenu analytique de D5b, D6 (existence et unicité locales, pente, échange local de stabilité) ; valeurs en `[PROP-NUM]` ou `[NUM]` ; aucune affirmation globale |
| A-CS-06 | E-E-cyc : proposition courte au livre II, démonstration en E ; CS3 ; distinctions existence / unicité / attractivité / sélection / stabilité de Floquet préservées |
| A-CS-07 | Témoin `Toy.R3` présenté comme exemple autonome, non comme formalisation de l'ancien triplet |
| A-CS-08 | Note générale de certification dans le statut du document ; références bibliographiques ; renvois ciblés depuis les annexes ; IWS-Lean au commit `19ce946` et aux tags de certification ; pas de noms de déclarations systématiques dans les livres ; pas de colonne Lean dans la table |
| A-CS-09 | `Volume_I/_EN_/` (désigné « `Volume_I/EN/` » dans le message de validation, les tirets bas ayant été absorbés par la mise en forme) : référence anglaise historique, versionnée dans un commit distinct avant toute modification du français ; empreintes vérifiées avant et après ; caches exclus ; aucune harmonisation avant CS7 ; trois couches cumulatives (dérive antérieure à G0 ; G0 ; CS1–CS6) |
| A-CS-10 | Destinations de `CS0_enrichissements.md` validées, avec les précisions : E-E-bilan identité intermédiaire explicite de E-E-det-exact ; E-E-int certification d'un résultat existant ; portée limitée du témoin de B explicitée ; compression sans linéarité : conditions structurelles certifiées substituées sans suppression injustifiée d'hypothèses ; portée conditionnelle des résultats de G11b sur les bassins et l'ensemble de référence ; toutes les limites préservées ; aucune intégration avant CS3 |
| A-CS-11 | Section explicite de limites dans E et synthèse dans le livre II ; aucune question ouverte transformée en résultat ; aucune obligation résolue pendant CS |

**Ordre effectif des jalons** : CS1 → CS2 → CS3 → CS5 → CS4 → CS6 → CS7 → CS8 ; CS7 subdivisé en
CS7.0 (réconciliation historique FR/EN), CS7a (rattrapage notationnel G0), CS7b (intégration
scientifique de CS), CS7c (harmonisation terminologique et linguistique).
