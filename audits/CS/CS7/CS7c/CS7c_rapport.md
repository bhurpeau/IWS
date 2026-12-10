# CS7c — Consolidation linguistique, terminologique et éditoriale de l'anglais

Statut : **validé** (10 décembre 2026), avec les arbitrages A-CS-53 à A-CS-57 (§0).
Branche : `consolidation/cs`, sur `1d781d2` (CS7b, tag local `iws-volI-en-cs7b`). Commit des sources : voir §12. Tag local annoté `iws-volI-en-cs7c` sur le commit documentaire final ; ni branche ni tag publiés, pas de fusion dans `main`.
Référence scientifique : français `461e28e` (`iws-volI-fr-cs6`), inchangé.

## 0. Validation et arbitrages de clôture

L'utilisateur valide les 47 corrections, les cinq figures anglaises, le glossaire G-01 à G-53, les 52 lignes du journal, les 53 écarts bilingues, la concordance des 541 labels, les 13 DOI, la compilation reproductible et l'absence d'overfull. Les limites de relecture (§1, §3, AN-CS7c-07) sont conservées.

| arbitrage | objet | mise en œuvre |
|---|---|---|
| A-CS-53 | *lies in the closure of* (G-35) | validé ; domaines relatifs (« in \(Z_{\mathrm{ext}}\) », « in \(C^\circ\) ») et distinction adhérence / accumulation conservés |
| A-CS-54 | *Ultrametric separability inequality* ; *separation depth* gardé en G l. 975 | validé ; notions distinctes non uniformisées |
| A-CS-55 | DH-06 | après lecture de la phrase complète : *subjected to*, placé après la formule, pouvait se rattacher à \(\mathfrak X\). Remplacé par *Consider one and the same initial realization \[X_0\in\mathfrak X,\] and subject it to two histories …* ; *it* désigne sans ambiguïté la réalisation. Même identifiant CS7c-E-01, journal régénéré |
| A-CS-56 | couverture *IWS — Inner World System* / *Volume I* / *Hybrid core, open system, interface and histories* | validée ; couverture française inchangée |
| A-CS-57 | méthodes des figures | validées. Contrôle final ajouté sur les PDF anglais définitifs, distinct du contrôle des PDF intermédiaires : 0 pixel du dessin modifié, graduations et annotations conservées (20/20, 10/10), aucun chevauchement, libellés à plus de 2,9 pt du dessin, lisibilité vérifiée à l'écran (`figures/README.md`). Les expériences numériques du Tome II ne sont pas reproduites ; les cinq originaux et leurs empreintes sont conservés |

## 1. Synthèse

- **Nature des changements.** 47 corrections textuelles, plus 5 figures anglaises. Aucun résultat, hypothèse, définition, statut, valeur numérique ou obligation ouverte n'est modifié (contrôles C1, C3 à C6).

  | catégorie | corrections | identifiants |
  |---|---|---|
  | terminologie (CS7c.1) | 30 | T |
  | langue (CS7c.2) | 1 | L |
  | figures (CS7c.3) | 6 | F |
  | planches et couverture (CS7c.4) | 5 | P |
  | typographie (CS7c.5) | 5 | E |

- **Traçabilité.** Toutes les corrections textuelles sont portées par un seul script déterministe, `scripts/cs7c_corrections.py`. Il repart de `iws-volI-en-cs7b` et vérifie le nombre exact d'occurrences de chaque remplacement. Le contrôle C0 vérifie qu'il redonne l'arbre de travail octet pour octet. 13 fichiers sources sont touchés : +73 / −50 lignes.
- **Figures.** Les cinq figures scientifiques sont adaptées sans recalcul (§4). Les originaux sont conservés avec leurs empreintes G0. Les données et les tracés sont identiques.
- **PDF anglais.**
  - 337 pages, comme le français.
  - 0 erreur, 0 overfull (CS7b : 5).
  - Deux compilations identiques.
  - 541 labels, aucun numéro imprimé différent.
- **Limite.** CS7c a été fait par l'auteur de la traduction. **Ce n'est pas une seconde relecture indépendante.** La relecture linguistique d'ensemble repose sur des recherches systématiques et sur la relecture des passages touchés. Il n'y a pas eu de relecture phrase à phrase des 337 pages (§3).

## 2. CS7c.1 — Terminologie (glossaire G-01 à G-53)

Le glossaire consolidé est `CS7c_glossaire.md` : 53 entrées, état d'application, distinctions maintenues.

| entrée | application |
|---|---|
| G-09 *separability depth* | 13 occurrences, là où le français dit « profondeur de séparabilité » : table, III l. 2386, G l. 33, 1086, 1228, L l. 10, 12, 31, 72, 103, 645, 655, 657. Le titre L.2 devient *Ultrametric separability inequality*. **G l. 975 garde *separation depth*** (« profondeur de séparation »). |
| G-05 *interface cycle* | E l. 1114 (titre de sous-section) et l. 1501. |
| G-50 *period discrepancy* | 6 occurrences en E. |
| G-35 *point in the closure* | 8 occurrences (H ×3, I ×1, J ×4), sous la forme *lies in the closure of*. Aucune *accumulation point* n'est introduite : l'adhérence n'est pas l'accumulation. |
| G-42 *regrading* | L l. 578. La définition \(c'=g\circ c\) et ses hypothèses sont inchangées. |
| G-44 *complete anchored behavioral quotient* | G l. 674. |
| G-52 *compression without a linearity assumption* | Titre de la Prop. H et table des énoncés. |
| AN-CS7b-08 | Titre K.6 : *Detection of plasticity and undecidability of its support* (« indécidabilité »). K l. 239 : *It only prevents deciding whether* (« interdit seulement de décider si »). Les deux lignes suivent le français ; le titre court supprime aussi l'overfull de l'en-tête K.6. *underdetermined* reste en K l. 353 et III l. 2277, où le français dit « sous-déterminé ». |

**Distinctions vérifiées :**

- phase intermédiaire / horloge intermédiaire / trace ;
- point de bascule / point de bifurcation ;
- observation / inférence ;
- extinction exacte / approchée ;
- profondeur de séparabilité / profondeur de séparation / seuil de séparation ;
- non-vacuité de conditions (*non-vacuity*) / non-vacuité d'ensembles (*non-emptiness*).

## 3. CS7c.2 — Langue

- **Anglais américain.**
  - Une seule graphie britannique restait dans le texte : *travelled* → *traveled* (III l. 2409).
  - *behavior*, *behavioral* et *neighborhood* étaient déjà employés partout.
  - Seule exception : le titre publié *A Behavioural Pseudometric…* (bibliographie), conservé comme citation.
- **Contrôles systématiques**, détaillés dans `CS7c_controle_editorial.md` §3 :
  - variantes concurrentes des 53 termes du glossaire ;
  - graphies *-ise / -isation* ;
  - articles *a / an* ;
  - mots doublés ;
  - guillemets et ponctuation à la française ;
  - calques usuels ;
  - casse des titres ;
  - homogénéité des légendes.

  Aucun défaut n'a été trouvé hors des points corrigés. Les tournures correctes (*makes it possible to*, *at the level of*) n'ont pas été réécrites.
- **Portée logique.** Les corrections n'altèrent ni quantificateur, ni condition, ni modalité. Les corrections G-35 conservent le domaine relatif (« in \(Z_{\mathrm{ext}}\) », « in \(C^\circ\) »).
- **Limite.** Pas de relecture phrase à phrase des 337 pages (voir §1).

## 4. CS7c.3 — Figures (A-CS-45, DH-13)

Le dossier de traçabilité est `figures/` : `README.md`, scripts, artefacts intermédiaires, `cs7c_figures_controle.txt`.

| figures | ressources disponibles | méthode | preuve d'identité des données |
|---|---|---|---|
| Tome III (3 PNG) | JSON archivés dans `IWS_1/output_theory` et scripts de tracé historiques (`IWS_1` @ `4240233`) | nouveau rendu des données archivées par le code de tracé recopié tel quel ; seuls les libellés changent | rendu FR **identique pixel pour pixel** aux trois originaux |
| Tome II (2 PDF) | ni script ni données archivés (CS5) | retrait des seuls blocs de texte français du flux PDF original ; libellés anglais composés en DejaVu Sans, même corps et même ligne de base | **0 pixel modifié hors des boîtes des mots retirés** (rasters à 300 dpi) ; taille de page conservée |

**Autres vérifications :**

- Reproductibilité : deux exécutions de `cs7c_figures.sh` donnent des fichiers identiques.
- Aucune simulation n'a été lancée et `IWS_1` est intact.
- Les figures anglaises sont des fichiers nouveaux, dans `_EN_/fig/scientifiques/en/`.
- La légende de `fig:t3-frontiere-reponse` cite désormais *real histories* (CS7c-F-06).
- Distinctions CS5 respectées :
  - \(g_{\mathrm{ign}}\) reste « capture possible *depending on the protocol* » ;
  - aucune figure n'emploie \(g_F\) ;
  - prédiction linéarisée et dyade complète restent distinctes.
- Méthodes validées (A-CS-57). Contrôle final des PDF anglais définitifs : voir §0 et `figures/README.md`.

## 5. CS7c.4 et CS7c.5 — Planches, couverture, typographie

- **DH-01.** Les planches ont le même encadrement qu'en français : centrage vertical et page propre. Elles passent de 335 à 337 pages, comme le français.
- **Couverture anglaise :**
  - *IWS — Inner World System* ;
  - *Volume I* ;
  - sous-titre *Hybrid core, open system, interface and histories*, qui reprend la structure des trois Tomes ;
  - page intérieure des Tomes *Book I–III*.

  La couverture française n'est pas modifiée.
- **Overfull boxes, 5 → 0.**
  - Partie II l. 99–108 : chaîne causale sur deux lignes.
  - D l. 1902 : encadré sur deux lignes.
  - En-tête courant B.12 : `\sectionmark` abrégé ; le titre et la table des matières sont inchangés.
  - En-tête K.6 : il disparaît avec le titre corrigé.
  - En-têtes *Statement* : colonnes de la table des énoncés rééquilibrées, largeur totale inchangée.
- **DH-06.** La virgule de III l. 441 est rétablie. La phrase devient *Consider … \(X_0\in\mathfrak X,\) and subject it to two histories* (A-CS-55). Avec *Let … be subjected*, la virgule aurait été fautive ; avec *subjected to* seul, le rattachement à la réalisation était ambigu.
- **Underfull.** Les 12 underfull ne sont pas traités, conformément au §5.
- **Examen visuel.** Il a porté sur la couverture, les planches, les figures, les formules modifiées, la table des matières et la table des énoncés. Le détail est dans `CS7c_controle_editorial.md`.

## 6. CS7c.6 — Stabilisation et contrôles de sortie

Le script est `scripts/ctrl_cs7c.py` ; sa sortie complète est dans `sorties/ctrl_cs7c.txt`.

| contrôle | résultat |
|---|---|
| C0 traçabilité | L'arbre EN est reproduit par `cs7c_corrections.py` : **oui**. |
| C1 nature (EN cs7b → CS7c) | Renvois, statuts et macros `\IWS…` sont inchangés. Seules différences mathématiques : la virgule DH-06 et les mises en forme `aligned` / `array`. Seuls nombres modifiés : les largeurs de colonnes de la table des énoncés. |
| C2 squelettes FR 461e28e / EN | 39 blocs (CS7b : 33) ; 11 nouveaux (mise en page et chemins de figures), 5 disparus (DH-01, DH-06). Tous sont listés dans `CS7c_ecarts_bilingues.md`. |
| C3 renvois, C5 statuts, C6 macros | 0 écart contre le français. Statuts EN : PROP 61, PROP-COND 11, PROP-NUM 6, DEF 5, NUM 4, OPEN 6, CTRL 2, CHOICE 1, CONJ 1, INTERP 1. |
| C4 valeurs | Seuls écarts : les tableaux de la Partie II (virgule décimale française nue, valeurs identiques) et les largeurs de colonnes. |
| `.sty`, `.bst` | Identiques à 461e28e. |
| C7 DOI | 13 = 13, ensembles identiques. |
| C8 intégrité | Aucune modification hors de `_EN_` dans `Volume_I`, `notations` et `audits/G0`. Les 6 tags sont inchangés. Les originaux des figures sont conformes à G0. |
| labels | 541 = 541 ; 0 numéro imprimé différent. |
| obligations ouvertes | Reportées comme en français, sans en résoudre aucune : K.1, identification canonique des états, instanciations de H, I et J, jonction des Tomes II et III, questions ouvertes de E et F. Les 6 OPEN sont inchangés. |
| dépôts externes | IWS-Lean : seul `M lakefile.toml` (diff local préservé). `IWS_1` propre @ `4240233`. `IWS_2` propre. |

Le journal anglais `audits/CS/JOURNAL_EN.csv` passe de 967 à **1 019 lignes**. Il gagne 52 lignes CS7c : 47 corrections et 5 figures. Les lignes CS7a et CS7b sont conservées octet pour octet. Chaque ligne CS7c donne :

- le texte avant et après ;
- la nature de la correction ;
- la référence au glossaire ou à la décision ;
- les lignes d'arrivée.

## 7. Compilation et empreintes

| objet | valeur |
|---|---|
| EN, compilations 1 et 2 | 337 pages ; 0 erreur, 0 indéfini, 0 avertissement LaTeX ; 0 overfull ; 12 underfull. **PDF identiques**, sha256 `3b396f0060c5844c96f7d884cad29829d95ccc8c25acfaf6a406466ab621cdd1` |
| FR 461e28e | `5dbeff5470f4de594088e24a165c301b7184dfe26e80c4301abc157cb7387efd`, identique à `MANIFESTE_FR.txt` |
| paramètres | pdfTeX 1.40.29, BibTeX 0.99e (TeX Live 2026) ; `SOURCE_DATE_EPOCH=1796816233` (ae032a1) ; `FORCE_SOURCE_DATE=1` |
| empreintes des fichiers | voir `reference_CS8/MANIFESTE_EN.txt` (régénéré sur le commit des sources, §12) |

`MANIFESTE_EN.txt` donne les empreintes des sources, des ressources graphiques (planches, originaux et figures anglaises), de `iws-notations.sty`, de `iws-unsrt-doi.bst` et du PDF. Il est construit comme `CS6/reference_CS7/MANIFESTE_FR.txt` et sera régénéré sur le commit définitif.

## 8. Anomalies

| id | anomalie | état |
|---|---|---|
| AN-CS7c-01 | Le rapport CS7b attribuait l'overfull de 62,9 pt à la « planche D ». Le journal de compilation le situe à la l. 106 de la Partie II (chaîne causale). | corrigé dans les faits (CS7c-E-02) ; le rapport CS7b, commité, n'est pas modifié |
| AN-CS7c-02 | En cours de travail, une première version du script de corrections réappliquait les remplacements dont le nouveau texte contient l'ancien : encadrement et sous-titre étaient dupliqués (343 pages). | détecté par le nombre de pages ; le script est devenu déterministe (départ de `iws-volI-en-cs7b`) ; C0 le garantit |
| AN-CS7c-03 | Figures du Tome II : les libellés anglais sont composés par pdfTeX en DejaVu Sans (même police et même corps que matplotlib), et non par matplotlib. Le dessin hors texte est identique ; la typographie des libellés n'est pas identique au glyphe près. | méthode validée (A-CS-57) ; contrôle final conforme |
| AN-CS7c-04 | Les PNG historiques du Tome III portent des libellés français sans accents (« histoires reelles », « mnesique »). La légende française cite *histoires reelles*. | côté français, hors CS7c ; à considérer en CS8 |
| AN-CS7c-05 | Le français de K emploie « sous-déterminé » (l. 353, III l. 2277) et « indécidable » (corollaire, K.6). L'anglais suit fidèlement les deux. | question de terminologie française, hors CS7c |
| AN-CS7c-06 | Le rendu Tome III utilise matplotlib 3.10.9 (originaux : 3.10.8), seul installé, avec le Python 3.13 du système. Le rendu FR est néanmoins identique pixel pour pixel. | documenté |
| AN-CS7c-07 | Pas de relecture phrase à phrase des 337 pages ; pas de seconde relecture indépendante. | limite déclarée |

Les anomalies CS7b sont résolues : AN-CS7b-04 (G-09), AN-CS7b-07 (en-tête K.6 ; `3\,\%` conservé comme en français) et AN-CS7b-08 (K.6, K l. 239).

## 9. Livrables

- `CS7c_rapport.md` (ce fichier) ;
- `CS7c_glossaire.md` : glossaire consolidé, G-01 à G-53 ;
- `CS7c_controle_editorial.md` : contrôle éditorial ;
- `CS7c_ecarts_bilingues.md` : 53 écarts bilingues résiduels, listés un à un ;
- `figures/` : traçabilité des figures, avec `README.md`, `cs7c_figures.sh`, `cs7c_figures_III.py`, `cs7c_figures_II.py`, `cs7c_ctrl_figures.py`, `cs7c_figures_controle.txt` et `tome_II/` ;
- `reference_CS8/MANIFESTE_EN.txt` et `IWS_volI_EN_CS7c.pdf.sha256.txt` ;
- `scripts/` : `cs7c_corrections.py`, `cs7c_journal_en.py`, `ctrl_cs7c.py`, `compilation_cs7c.sh` ;
- `sorties/` : `cs7c_corrections.csv`, `cs7c_ecarts_squelettes.csv`, `ctrl_cs7c.txt`, `compilation_cs7c.txt` ;
- `audits/CS/JOURNAL_EN.csv` (52 lignes CS7c) ;
- sources : 13 fichiers de `Volume_I/_EN_` modifiés et `Volume_I/_EN_/fig/scientifiques/en/` (5 figures).

**Rejouer**, depuis la racine du dépôt :

```
python3 -I audits/CS/CS7/CS7c/scripts/cs7c_corrections.py
python3 -I audits/CS/CS7/CS7c/scripts/cs7c_journal_en.py
python3 -I audits/CS/CS7/CS7c/scripts/ctrl_cs7c.py audits/CS/CS7/CS7c/sorties/cs7c_ecarts_squelettes.csv
sh audits/CS/CS7/CS7c/scripts/compilation_cs7c.sh REPERTOIRE_TEMPORAIRE
sh audits/CS/CS7/CS7c/figures/cs7c_figures.sh CHEMIN_IWS_1 PYTHON_MATPLOTLIB REPERTOIRE_TEMPORAIRE
```

## 10. Exclusions respectées

Rien n'a été touché hors du périmètre :

- le français stabilisé, Lean, le registre français, les archives G0, les dépôts historiques de calcul et les tags existants sont intacts ;
- le diff local de `lakefile.toml` est préservé ;
- aucune simulation ni formalisation n'a été lancée ;
- aucune obligation n'a été résolue ;
- ni le volume II ni les réserves de recherche n'ont été commencés ;
- rien n'a été fusionné ni publié.

## 11. Suite

CS8 (relecture critique indépendante et préparation de la clôture du volume I) est ouvert dans une nouvelle session de travail, distincte de celle qui a réalisé la traduction. Références : `iws-volI-fr-cs6` et `iws-volI-en-cs7c`, non modifiables.

## 12. Commits et tag

| objet | valeur |
|---|---|
| commit des sources anglaises stabilisées (immuable) | `84dd55ae3c11564f4d3e08c994571f636cdd1c19` : sources EN, figures anglaises, `JOURNAL_EN.csv`, dossier d'audit CS7c |
| commit documentaire | manifeste régénéré sur `84dd55a` et ce §12 ; ne modifie aucune source anglaise ou française (vérifié par `git diff --stat 84dd55a`) |
| tag local annoté | `iws-volI-en-cs7c`, sur le commit documentaire ; non publié |
| PDF anglais (`84dd55a`, deux compilations) | `3b396f0060c5844c96f7d884cad29829d95ccc8c25acfaf6a406466ab621cdd1` |
| `reference_CS8/MANIFESTE_EN.txt` | `305f815046e3522952be72554a3c41cae06e876bf6020b295935dfbc5c74d96f` |
| `JOURNAL_EN.csv` | `86f4ed051717ce227b97265aa3eb109a9d7ecdc0bdfd33c79f44314b23ffd452` |
| `sorties/cs7c_corrections.csv` | `3c3199675811b2fb5670283426829814b8e6b3d0543527d01105f94b643d4884` |
