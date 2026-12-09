# CS7.0 — Plan détaillé de CS7a, CS7b et CS7c (version anglaise du volume I)

**Statut :** proposition, soumise avec CS7.0. Rien n'est appliqué avant validation.

## Règles communes

- La **référence unique** est la version française stabilisée, tag `iws-volI-fr-cs6` (commit `f8f3739`). Les sources sont identiques à celles du commit `461e28e`.
- La version française n'est pas modifiée pendant CS7. Toute anomalie scientifique trouvée en traduisant est signalée et arbitrée, jamais corrigée en silence.
- **Point de départ anglais :** `e6d9c77:Volume_I/_EN_`, arbre `47734a4`. C'est la traduction fidèle de `g0-baseline` (voir le rapport, § 3) :
  - mêmes 525 labels ;
  - mêmes numéros imprimés ;
  - mêmes squelettes mathématiques ;
  - aucune divergence scientifique.
- **Une étape, un commit.** Chaque sous-jalon est soumis séparément. Chacun a son journal, `JOURNAL_EN.csv` (proposé), avec :
  - l'identifiant d'origine (`id_site_G0` ou `id_mod`) ;
  - le commit FR de référence ;
  - le site EN (fichier, ligne, label) ;
  - le texte avant et après ;
  - le contrôle.
- **Pas de remplacement aveugle.** Chaque remplacement est fait site par site, à la ligne et au label donnés par `CS7_0_sites_G0_EN.csv`. Le nombre d'occurrences de la ligne est contrôlé avant et après.
- **Contrôle structurel de chaque étape :** on compare l'anglais modifié à l'état français correspondant avec `comparaison_historique.py`, paramétré par révision.
  - Après CS7a, l'état cible est `iws-notations-v1.0` (fin de G0).
  - Après CS7b, l'état cible est `iws-volI-fr-cs6`.
  - Critère : aucun écart de squelette mathématique, de nombre, de label, de renvoi ou de citation, hors liste d'écarts attendus justifiée (par exemple `\mathrm{next}`).
- **Compilation :** deux compilations reproductibles à chaque étape, avec `SOURCE_DATE_EPOCH`. Exigences : 0 erreur, 0 référence indéfinie, et les mêmes labels et numéros imprimés que la cible française.

## CS7a — Notation G0 et corrections historiques

**Entrée :** `CS7_0_sites_G0_EN.csv`, 755 sites.

| Site | Nombre | Localisation |
|---|---|---|
| Substitution | 677 | sur la ligne alignée |
| Substitution | 1 | à ±1 ligne (L1-R300, `main.tex`) |
| Rédactionnel | 77 | par alignement |

Aucun site n'est sans localisation.

### Ordre de travail

1. **Ressources.**
   - Ajouter `Volume_I/_EN_/iws-notations.sty`, copie générée par `notations/scripts/render_registry.py`, identique à la copie française.
   - Ajouter `\usepackage{iws-notations}` dans `_EN_/main.tex`.
   - Les macros sont neutres vis-à-vis de la langue. Aucune évolution du registre n'est requise pour les substitutions.
   - Une évolution possible concerne les libellés anglais des tables de notation, si le registre en porte. Elle est à examiner et non présumée.
2. **Substitutions notationnelles** (678 sites, aucun dans les lots scientifiques), par couple de formes :

   | Avant | Après | Sites |
   |---|---|---|
   | ρ | `\IWSRes` | 389 |
   | Ω | `\IWSRespMap` | 71 |
   | Ω | `\IWSProbeDom` | 28 |
   | u | `\IWSProbe` | 57 |
   | Σ | `\IWSFront` | 34 |
   | ϑ | `\IWSDiag` | 18 |
   | ϑ | θ | 16 |
   | ϑ | θ₁ | 5 |
   | R_b | `\widehat R` | 14 |
   | D | `D_{\mathrm r}` | 11 |
   | C | `R_\infty` | 9 |
   | a₂ | a_x | 8 |
   | a₁ | a_g | 5 |
   | **s** | `\IWSMem` | 6 |
   | 𝒮 | `\IWSContents` | 3 |
   | 𝒜 | 𝒜₁ | 3 |
   | 𝒢_N | 𝔊_N | 1 |

   - **Polysémie et collisions.** 665 des 678 formes remplacées figurent dans le catalogue des collisions, `notations/collisions.yaml`.
   - Dix couples (fichier, forme) ont des occurrences anglaises **non visées**, 55 au total, à **ne pas** remplacer :

     | Fichier | Forme | Non visées |
     |---|---|---|
     | J | D | 11 |
     | D | a₁ | 13 |
     | D | a₂ | 12 |
     | II | 𝒜 | 6 |
     | I | C | 4 |
     | III | ρ | 4 |
     | L | ρ | 2 |
     | H | Ω | 1 |
     | C | ϑ | 1 |
     | II | u | 1 |

   - **Contrôle par fichier :** occurrences visées remplacées et occurrences non visées intactes, comptées dans les segments mathématiques avec frontière de symbole.
3. **Interventions rédactionnelles** (62 sites). Elles sont traduites à partir du texte français d'après G0 (`iws-notations-v1.0`), sans remplacement lexical. Le détail par décision G0 est donné par `decisions_G0` :

   | Décision | Sites |
   |---|---|
   | C4 | 13 |
   | C7 / C7-COMPL | 6 |
   | T-1 | 5 |
   | S7 | 4 |
   | autres décisions (C1, C2, C5, C6, C8–C10, C9, D-A1 à D-A4, D-B1, R-G0-04, S1, S3, S4, combinaisons) | 34 |

4. **Corrections scientifiques historiques** (15 sites, lots L5 et A15). Décisions concernées : A-G02-14 (4 sites), A-G02-15-ARB (7 sites), A-G02-16 (4 sites, dont 1 avec CLOTURE-G05a). Elles sont traitées à part et journalisées une à une. Pour chacune, on vérifie que la valeur ou l'énoncé anglais d'arrivée est celui du français à `iws-notations-v1.0`, puis à `iws-volI-fr-cs6` s'il a été modifié depuis. Cela couvre ζ_min, −2,1774, 0,3216 et la phrase « They almost cancel ».
5. **Contrôle de fin :** squelette anglais contre `iws-notations-v1.0`, labels, deux compilations.

### Points à arbitrer avant CS7a

- Libellés anglais éventuels du registre (à examiner).
- Forme anglaise de la « résolution d'observation » (G-18) dans les phrases qui la nomment.

## CS7b — Modifications de CS1 à CS6

**Entrée :** `CS7_0_correspondance_journal.csv`, 259 lignes. Les identifiants historiques et les colonnes `commit_FR` sont conservés.

| Catégorie | Lignes | Traitement |
|---|---|---|
| à harmoniser scientifiquement | 227 | CS1 55, CS2 92, CS3 34, CS4 16, CS5 25, CS6 5 : traduction de l'état français de référence du passage, avec vérification de l'énoncé, des hypothèses, des statuts et des valeurs |
| à traduire | 9 | report éditorial (renvois de la table, en-têtes courants, style bibliographique `iws-unsrt-doi.bst`, note) |
| déjà couverte | 5 | CS6-TERM-01..05 : l'anglais emploie déjà « Appendix » (aucun « Annex » hors noms de fichiers) |
| sans objet pour l'anglais | 16 | espaces insécables de la typographie française |
| nécessitant un arbitrage | 2 | CS4-III-02 et CS4-III-03 : forme anglaise de θ (G-08) |

### Sites

| Situation | Lignes |
|---|---|
| Label présent dans l'anglais | 201 |
| Renvoi présent (table, renvois) | 15 |
| Lignes agrégées sur plusieurs sites (`multiple`) | 21 |
| Passages sans label | 8 |
| Registre notationnel, sans site anglais | 4 |
| Fichier nouveau (`iws-unsrt-doi.bst`) | 1 |
| Énoncés ajoutés en CS (`prop:G-ancree-maximalite`, `prop:E-existence-cycle-R2`), sites à créer | 2 |
| Lignes de la table des énoncés renvoyant à des propositions ajoutées en CS3, à traduire après elles | 7 |

Les 21 lignes `multiple` sont à éclater site par site au moment du report.

### Ordre de travail

1. **CS1**, corrections scientifiques. Les corrections fixent les énoncés que les étapes suivantes précisent.
2. **CS2**, puis **CS3**. Les nouvelles propositions sont créées avant les lignes de table et les mentions qui y renvoient.
3. **CS4**, puis **CS5**.
4. **CS6** : bibliographie et style, note de certification, renvois de la table, en-têtes.

Sept lignes (CS1-L1-E01, CS2-E-E06, CS2-I-E07, CS2-L-E05, CS3-E-E09, CS5-E-N25, CS4-III-02) ont tous leurs nouveaux segments mathématiques déjà présents dans la section anglaise. Ce n'est qu'un indice de couverture possible : chacune est examinée, aucune n'est supposée couverte.

**Contrôle de fin :** squelette anglais contre `iws-volI-fr-cs6`, soit 541 labels, numéros imprimés, renvois et citations, puis deux compilations.

## CS7c — Terminologie, langue et édition

- **Glossaire.** Fixer G-04, G-05, G-08, G-09 et G-17 (CTRL) après arbitrage, puis les appliquer de façon uniforme. G-09, par exemple, touche 13 occurrences de *separation depth*.
- **Orthographe américaine.** Harmoniser les 3 occurrences de *behaviour*.
- **Mise en page.**
  - Planches (DH-01).
  - Titre du volume (DH-02, arbitrage).
  - Virgule de III l. 441 (DH-06).
  - Nuance de K 479–486 (DH-09, arbitrage).
- **Figures scientifiques (DH-13).**
  - Les cinq figures portent des libellés français.
  - La traduction des libellés doit se faire sans toucher aux données.
  - Les dépôts de calcul historiques sont exclus. Il faut donc identifier une source de régénération, ou accepter des figures françaises avec une légende anglaise. Arbitrage requis.
- **Typographie anglaise.** Aucune espace insécable française. Les en-têtes courants suivent `\markboth`, comme en CS6.
- **Contrôle de fin :** glossaire appliqué (décomptes), compilation, puis comparaison finale avec `iws-volI-fr-cs6`.

## Livrable attendu à CS8

Les éléments suivants sont livrés à CS8 :

- version anglaise compilée ;
- manifeste anglais, analogue à `MANIFESTE_FR.txt` ;
- tag anglais proposé à CS8 ;
- publication et fusion décidées à CS8.
