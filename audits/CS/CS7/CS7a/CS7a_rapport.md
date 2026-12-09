# CS7a — Report de la notation G0 et des corrections historiques dans la version anglaise du volume I

**Statut :** validé (9 décembre 2026), avec les arbitrages A-CS-48 (glossaire G-19 à G-28) et les traitements proposés pour AN-CS7a-01 à AN-CS7a-05. Les adaptations de figures et de légendes, l'harmonisation générale de *separability depth*, les harmonisations orthographiques et les corrections typographiques et de mise en page sont reportées à CS7c. Commité sur `consolidation/cs` ; état de reproduction fixé par le tag local `iws-volI-en-cs7a` (non publié). Les inventaires historiques (CS0, CS7.0) sont conservés sans modification.

**Branche :** `consolidation/cs`, à partir de `84cd2a1` (commit documentaire de CS7.0).

**Cible :** le français à `iws-notations-v1.0` (fin de G0), et non l'état final de CS6. Rien n'anticipe CS1–CS6.

**Fichiers modifiés :**

- les sources anglaises de `Volume_I/_EN_/` (17 fichiers) ;
- `iws-notations.sty`, ajouté ;
- `JOURNAL_EN.csv`, ouvert.

Aucune autre source n'est touchée.

## 1. Synthèse

1. **Couverture.** Les 755 sites G0 sont tous traités :
   - 678 substitutions notationnelles ;
   - 62 interventions rédactionnelles ;
   - 15 corrections scientifiques historiques.

   Chaque site est rattaché à l'une des 589 modifications (« hunks ») du français entre `g0-baseline` et `iws-notations-v1.0`. Une seule modification du français n'a pas de site : le chargement de `iws-notations` dans `main.tex`. Elle est traitée comme ressource.
2. **Mode de report.**
   - 489 modifications purement notationnelles, dont tous les sites sont des substitutions, sont reportées automatiquement, avec contrôle jeton par jeton.
   - 100 modifications sont reportées à la main : traductions depuis le français v1.0, et les 15 corrections scientifiques traitées à part.
3. **Conformité au français v1.0.**
   - Les squelettes mathématiques (formules, nombres, labels, renvois, citations, statuts) ne présentent que les 27 écarts légitimes déjà recensés en CS7.0. Aucun écart n'est nouveau, aucun n'a disparu.
   - Les décomptes des 32 formes concernées (formes remplacées et formes d'arrivée) sont égaux, fichier par fichier, en mode mathématique. Les 55 occurrences non visées sont donc conservées.
   - Les macros sont conformes.
   - Les 525 labels ont des numéros imprimés identiques.
4. **Compilation.**
   - 306 pages, 0 erreur, 0 renvoi ni citation indéfinis, 0 avertissement LaTeX.
   - Deux compilations donnent un PDF identique : sha256 `b1ab6a7edd4eb26b081612a60fe9b449b89c6437d57ddeb833e3fd2424e5e65e`.
5. **Intégrité.** Restent inchangés :
   - la version française, `notations` et `audits/G0` ;
   - les tags ;
   - IWS-Lean (seul le diff de `lakefile.toml` subsiste) ;
   - IWS_1 et IWS_2.

## 2. Méthode

### Analyse (`scripts/cs7a_analyse.py`, lecture seule)

1. Les lignes du français `g0-baseline` et de `iws-notations-v1.0` sont alignées. On obtient 589 hunks.
2. Chaque hunk est rattaché aux sites de `CS0_ecarts_EN_sites.csv` dont l'étendue le recouvre.
3. Huit sites ont un `ligne_base_G0` qui ne désigne pas la ligne de `g0-baseline` : leur numérotation vient d'un état intermédiaire de G0 (anomalie AN-CS7a-01).
   - Cinq sont rattachés par contenu : A15-E06, H816-E01, H816-E03, L1-E14, L4-E09.
   - Trois sont rattachés explicitement après lecture : L1-R300, H816-E02, L5-E21.
   - A15-E07, dont l'étendue recouvre déjà un hunk, est aussi rattaché explicitement à la ligne voisine D 2015 (« coefficient quadratique »), qui fait partie de son texte « avant ».
4. Les lignes anglaises sont localisées par l'alignement des squelettes de CS7.0.

### Report automatique

Un hunk est reporté automatiquement s'il remplit trois conditions :

- il est purement notationnel : texte hors mathématiques inchangé, même nombre de lignes ;
- tous ses sites sont des substitutions ;
- le report est sûr pour chaque ligne :
  - les jetons français modifiés appartiennent à un bloc égal de l'alignement des jetons FR/EN ;
  - la ligne anglaise obtenue a le **même squelette mathématique normalisé et la même suite de jetons mathématiques** que la ligne française v1.0.

Le second critère a été ajouté pendant CS7a. Il a révélé un défaut d'espacement du premier report, qui pouvait coller `\widehat` au symbole suivant. Le défaut est corrigé, et l'application a été rejouée depuis `e6d9c77`.

### Report manuel (`scripts/cs7a_manuels.py`)

100 entrées. Chacune donne le hunk français, la plage anglaise de `e6d9c77` et les lignes anglaises. Les règles suivies :

- traduction depuis le français v1.0 ;
- glossaire validé (`CS7a_glossaire.md`) ;
- point décimal ;
- formes de renvoi historiques.

### Application (`scripts/cs7a_appliquer.py`, idempotente)

Le script part de `e6d9c77`, puis :

1. applique les reports automatiques et manuels ;
2. copie `iws-notations.sty` de v1.0 ;
3. écrit le journal et la table des sites.

Il vérifie trois propriétés :

- chaque hunk non automatique a exactement un report manuel ;
- aucun chevauchement entre reports ;
- aucune ligne reportée deux fois.

## 3. Ressources notationnelles

- `Volume_I/_EN_/iws-notations.sty` est identique octet pour octet aux trois copies suivantes (sha256 `082825d3…`) :
  - la copie v1.0 ;
  - la copie française courante ;
  - `notations/latex/iws-notations.sty`.

  La copie courante ne diffère donc pas de la version G0 : aucune différence n'est à documenter.
- Le paquet est **neutre vis-à-vis de la langue** : 16 définitions de macros mathématiques, aucun texte.
- `\usepackage{iws-notations}` est chargé dans `_EN_/main.tex`, au même endroit qu'en français.
- Ni le registre ni les macros françaises ne sont modifiés.

## 4. Traitement des sites

Le détail est dans `CS7a_sites_G0_traitement.csv` (755 lignes, intervention et mode pour chaque site).

| Nature | Sites | Interventions | Mode |
|---|---|---|---|
| substitutions notationnelles | 678 | 493 (489 automatiques, 4 manuelles) | automatique contrôlé (654 sites) ou manuel |
| interventions rédactionnelles | 62 | 68 | manuel (traduction) |
| corrections scientifiques historiques | 15 | 27 | manuel, vérification sémantique |
| ressource (`\usepackage`, `.sty`) | — | 2 | copie et ajout |

**L1-R300** (`main.tex`, localisé à une ligne près en CS7.0) est traité explicitement. Il est rattaché au hunk `main.tex` 170, où `\rho` devient `\IWSRes` dans le paragraphe sur les équivalences comportementales. La ligne anglaise 170 est reportée et contrôlée.

**Occurrences non visées.** Le contrôle C3 compte, dans chaque fichier, les formes ρ, Ω, u, Σ, ϑ, R_b, D, C, a₁, a₂, **s**, 𝒮, 𝒜, 𝒢_N et leurs formes d'arrivée. Il en trouve autant en anglais qu'en français v1.0. Les 55 occurrences non visées recensées en CS7.0 sont donc intactes, par exemple :

- `D` (Annexe J) ;
- `a_1` et `a_2` (Annexe D) ;
- `\mathcal A` (Partie II) ;
- `u(t)` (Partie I, entrée).

## 5. Corrections scientifiques historiques (15 sites)

Chaque correction a été relue sur le français v1.0 : hypothèses, formules, valeurs et conclusion. Formules et valeurs sont aussi couvertes par le contrôle des squelettes, qui ne montre aucun écart nouveau.

| Décision | Sites | Contenu reporté |
|---|---|---|
| A-G02-14 | L5-E12, L5-E13, L5-E14, L5-E15 | coefficients de la branche résistante : −2.1774 → **−2.1779** (II l. 482, D l. 809, F l. 319) ; 0.3216 → **0.3220** (II l. 484) ; −0.1411 → **−0.1412** (F l. 333) |
| A-G02-15-ARB | A15-E01 à A15-E07 | coefficient quadratique. La phrase historique « They almost cancel. We obtain » et la « near-cancellation between three contributions » sont remplacées par l'**identité exacte** : à l'ordre un, \(Ac_1+B=0\) ; les termes en \(m_2\) forment un carré nul ; forme close \(c_2=-\zeta c_1^2/(3m_1A)\simeq0.3220\). Les parts sont reportées (27.41, −52.29, 26.15 ; parts en \(m_2\) : 26.15, −52.29, 26.15 ; reste \(\zeta c_1^2/3\simeq1.2649\) ; \(m_1A\simeq-3.9287\)). La portée est limitée au coefficient d'ordre deux. Le report couvre D, F et II (l. 490–492) ainsi que les deux items de la liste finale de D |
| A-G02-16 (+ CLOTURE-G05a) | L5-E16 à L5-E19 | ζ_min → **ζ_inf**, \(\min_{x>0}\) → \(\inf_{x>0}\) (D l. 1919–1947, II l. 816, 822, 861). Énoncé d'existence : hypothèses \(\lambda\geq0\), \(q\in\mathbb N\), \(k\) réel ; existence si \(\zeta>\zeta_{\inf}\), non-existence si \(\zeta<\zeta_{\inf}\), infimum atteint si \(\zeta_{\inf}<1\), équivalence « si et seulement si » sous \(\zeta<1\) seulement. Remarque ajoutée : l'infimum n'est pas un minimum pour \(k=0\) |

Après report, aucune occurrence anglaise ne subsiste de *almost cancel*, *near-cancellation*, `\zeta_{\min}`, 2.1774, 0.3216, 0.1411 ou *precision retained*. Deux coordonnées TikZ de planche contiennent le nombre 2.1774 par coïncidence. Aucune correction de CS1–CS6 n'est anticipée.

## 6. Journal anglais (`audits/CS/JOURNAL_EN.csv`)

Le journal compte 590 lignes : une par hunk, plus la copie du paquet. Il contient les champs demandés :

- identifiant `CS7a-<fichier>-<lignes g0>` ;
- origine (sites G0) et décisions G0 ;
- référence française (`iws-notations-v1.0:fichier:lignes`) ;
- fichier, label et lignes anglais ;
- texte avant et après ;
- nature : notationnelle, scientifique, rédactionnelle ou éditoriale ;
- mode et contrôle ;
- état d'intégration : intégré dans l'arbre de travail, non commité.

| Nature | Interventions |
|---|---|
| notationnelles | 493 |
| scientifiques | 27 |
| rédactionnelles | 68 |
| éditoriales (ressource) | 2 |

## 7. Contrôles de sortie

Les sorties sont dans `sorties/`.

| Contrôle | Résultat |
|---|---|
| C1 couverture des 755 sites, rattachement au journal | conforme |
| C2 squelettes FR v1.0 / EN : formules, nombres, labels, renvois, citations, statuts, environnements | 27 blocs non concordants, **identiques** aux 27 écarts légitimes de CS7.0 (`g0-baseline` / `e6d9c77`) ; 0 nouveau, 0 disparu (`CS7a_ecarts_squelette.csv`) |
| C3 concordance des notations et conservation des occurrences non visées | 32 formes × 17 fichiers, 0 écart |
| C4 conformité des macros | paquet identique à v1.0, 16 macros, toutes les macros employées sont définies, décomptes par fichier égaux au français |
| C5 intégrité du français et des exclusions | aucune modification hors `_EN_` ; tags inchangés |
| Compilation EN ×2 (`compilation_cs7a.sh`) | 306 pages, 0 erreur, 0 indéfini, 0 avertissement, 6 overfull (comme l'anglais historique), 8 underfull ; PDF identiques `b1ab6a7e…` |
| Labels et numéros imprimés | FR v1.0 et EN : 525 labels ; 0 absent, 0 en plus, 0 numéro différent. FR v1.0 compile en 309 pages |
| Marqueurs logiques (indicatif) | 55 écarts de traduction, contre 56 en CS7.0 ; aucun nouveau type |

Les 27 écarts résiduels justifiés sont ceux de CS7.0, tableau DH :

- encadrement des planches (DH-01) ;
- indices traduits `next` et `constant` (DH-04, DH-05) ;
- virgule de III l. 441 (DH-06) ;
- contenu de `\text` traduit (DH-07) ;
- reflux de lignes (DH-08).

Ils relèvent de CS7c (DH-01, DH-06) ou sont des traductions légitimes. Les empreintes des 30 fichiers anglais sont dans `sorties/empreintes_EN_CS7a.txt`.

Les contrôles automatiques ne remplacent pas la relecture. Les 100 reports manuels ont été rédigés et relus sur le français v1.0. Les corrections scientifiques ont été vérifiées comme indiqué au § 5.

## 8. Écarts résiduels et anomalies soumis à arbitrage

| id | Objet | Proposition |
|---|---|---|
| AN-CS7a-01 | Huit sites de `CS0_ecarts_EN_sites.csv` ont un `ligne_base_G0` issu d'un état intermédiaire de G0 : A15-E06, H816-E01 à E03, L1-E14, L1-R300, L4-E09, L5-E21. | Ils sont rattachés par contenu ou explicitement (`cs7a_analyse.py`, `DECALES` et `FORCES`). La table CS0 n'est pas modifiée. Documenté. |
| AN-CS7a-02 | La légende de la figure III l. 1704 (français v1.0) cite le libellé français de la figure, *histoires reelles*, sans accent. | Le libellé est cité tel qu'il figure dans l'image. Il sera adapté en CS7c avec la figure (A-CS-45). |
| AN-CS7a-03 | Annexe H l. 63 (v1.0) : « θ désignant ici l'horloge intermédiaire », traduit *intermediate clock* (A-CS-42). | Le passage à *intermediate phase* relève de CS4 (A-CS-33) et sera reporté en CS7b. Non anticipé. |
| AN-CS7a-04 | Les termes nouveaux G-19 à G-28 (glossaire) ont été fixés pendant CS7a. | Validation demandée. G-19 (*state--law presentation equivalence*) compte 13 occurrences, autant que « état--loi » en français v1.0. |
| AN-CS7a-05 | *separability depth* (G-09) est appliqué dans `main.tex` seulement, là où G0 a introduit le terme. Les 13 *separation depth* historiques restent. | CS7c, conformément au plan. |

Aucune anomalie scientifique n'a été trouvée dans le français v1.0 pendant le report.

## 9. Préparation de CS7b (ajustements validés du plan)

**Ordre.** Les campagnes seront reportées dans l'ordre CS1 → CS2 → CS3 → CS5 → CS4 → CS6. Pour un passage modifié plusieurs fois, la référence est son état français définitif ; les étapes intermédiaires restent tracées.

**Inventaire** (`CS7a_inventaire_labels_CS.csv`). Il recense les **16 labels nouveaux** entre `iws-notations-v1.0` (527 définitions dans les sources) et `iws-volI-fr-cs6` (543) :

- **11 propositions** :
  - `prop:B-temoin-non-vacuite` ;
  - `prop:D-solutions-forcees` ;
  - `prop:E-decroissance-monodromie` ;
  - `prop:E-determinant-monodromie` ;
  - `prop:E-existence-cycle-R2` ;
  - `prop:E-gK-premiers-passages` ;
  - `prop:E-transport-dynamique-R1` ;
  - `prop:G-ancree-maximalite` ;
  - `prop:H-compression-structurelle` ;
  - `prop:L-jauges-filtration` ;
  - `prop:t2-existence-cycle` ;
- **4 sections** ;
- **1 équation** (`eq:annexe-G-equivalence-ancree`).

**Couverture.** Les 16 labels sont couverts par au moins une entrée de `JOURNAL_FR.csv`, entrées agrégées comprises. Les créations anglaises de CS7b porteront donc sur ces 16 labels, et pas seulement sur les deux énoncés signalés en CS7.0.

**Rien n'est appliqué** à l'anglais pour CS7b.

## 10. Fichiers

**Sources anglaises** (`Volume_I/_EN_/`) :

- `main.tex` ;
- `IWS_PART_I.tex`, `IWS_PART_II.tex`, `IWS_PART_III.tex` ;
- `TABLE_ENONCES.tex` ;
- `Annexes/IWS_ANNEXE_A.tex` à `IWS_ANNEXE_L.tex` ;
- `iws-notations.sty` (nouveau).

**Journal :** `audits/CS/JOURNAL_EN.csv` (nouveau).

**`audits/CS/CS7/CS7a/` :**

- `CS7a_rapport.md` ;
- `CS7a_sites_G0_traitement.csv` ;
- `CS7a_glossaire.md` ;
- `CS7a_inventaire_labels_CS.csv` ;
- scripts :
  - `cs7a_analyse.py` ;
  - `cs7a_manuels.py` ;
  - `cs7a_appliquer.py` ;
  - `ctrl_cs7a.py` ;
  - `compilation_cs7a.sh` ;
- sorties :
  - `cs7a_hunks.csv` ;
  - `CS7a_ecarts_squelette.csv` ;
  - `ctrl_cs7a_sortie.txt` ;
  - `cs7a_analyse_sortie.txt` ;
  - `compilation_cs7a_sortie.txt` ;
  - `empreintes_EN_CS7a.txt`.

**Reproduction** (Python système `python3 -I`, sans dépendance externe ; TeX Live 2026) :

```bash
python3 -I audits/CS/CS7/CS7a/scripts/cs7a_appliquer.py
```

```bash
python3 -I audits/CS/CS7/CS7a/scripts/ctrl_cs7a.py audits/CS/CS7/CS7a/sorties/CS7a_ecarts_squelette.csv
```

```bash
sh audits/CS/CS7/CS7a/scripts/compilation_cs7a.sh /chemin/temporaire
```

## 11. Décisions demandées

1. Validation de CS7a, y compris des termes G-19 à G-28.
2. Autorisation du commit de CS7a : sources anglaises, `JOURNAL_EN.csv` et dossier CS7a.
3. Ouverture de CS7b.
