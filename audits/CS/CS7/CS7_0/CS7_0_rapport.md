# CS7.0 — Inventaire et réconciliation historique de la version anglaise du volume I

**Statut :** validé (9 décembre 2026), commit documentaire de `audits/CS/CS7/CS7_0/` seul.

La validation retient qu'aucune divergence scientifique historique n'a été détectée **dans le périmètre des vérifications réalisées**. L'identité des squelettes mathématiques ne vaut pas démonstration exhaustive d'identité scientifique.

Arbitrages rendus à la validation (appliqués à partir de CS7a ; voir `../CS7a/CS7a_rapport.md`) :

- A-CS-42 : θ ;
- A-CS-43 : glossaire ;
- A-CS-44 : statuts ;
- A-CS-45 : figures ;
- A-CS-46 : titre ;
- A-CS-47 : traduction de K.

Le plan CS7abc est ajusté pour CS7b : ordre des campagnes CS1 → CS2 → CS3 → CS5 → CS4 → CS6, et inventaire des labels et propositions nouveaux.

**Branche :** `consolidation/cs` à `f8f3739`. C'est la cible du tag `iws-volI-fr-cs6`.

**Périmètre :** CS7.0 seulement. Aucune source anglaise n'a été modifiée. Les éléments suivants n'ont pas été touchés :

- la version française stabilisée ;
- Lean ;
- les dépôts de calcul ;
- les archives G0 ;
- les tags.

CS7a n'est pas ouvert.

## 1. Synthèse

1. La référence anglaise historique (`e6d9c77:Volume_I/_EN_`) est **intègre et compilable**.
   - Les 29 empreintes sha256 sont identiques à `CS0/EN_reference.md`.
   - L'arbre `_EN_` n'a pas changé depuis `e6d9c77`.
   - La version compile en 303 pages, avec 0 erreur et 0 référence indéfinie.
   - Deux compilations reproductibles donnent le même PDF.
2. **L'anglais historique est une traduction fidèle de `g0-baseline`.**
   - Même structure : 29 fichiers, 21 sources, 525 labels dans le même ordre, mêmes numéros imprimés, mêmes renvois, mêmes citations, même bibliographie et mêmes figures (fichiers identiques).
   - Squelettes mathématiques concordants.
   - Mêmes nombres et mêmes statuts.
   - Aucune divergence scientifique, définitionnelle, d'hypothèse ou numérique.
   - On relève 17 écarts : traductions légitimes, mise en page, ponctuation, terminologie, et des figures restées en français (tableau, § 3).
3. Les **755 sites G0** sont localisés dans l'anglais.
   - 754 sur la ligne alignée.
   - 1 à une ligne près.
   - Nature des sites : 678 substitutions notationnelles, 62 interventions rédactionnelles, 15 corrections scientifiques historiques.
   - Dix couples (fichier, forme) ont 55 occurrences anglaises **non visées**, à préserver.
4. Les **259 lignes de `JOURNAL_FR.csv`** sont rattachées à un site anglais ou à une situation explicite.
   - 227 à harmoniser scientifiquement ;
   - 9 à traduire ;
   - 5 déjà couvertes ;
   - 16 sans objet ;
   - 2 nécessitant un arbitrage.
5. Le glossaire provisoire compte 18 entrées : 12 confirmées ou proposées, 5 à arbitrer, et CTRL à confirmer. Le plan CS7a/b/c est détaillé. Sept anomalies sont signalées, dont aucune scientifique.

## 2. Références figées

Tous les objets sont accessibles par `git cat-file`. Les tags G0 sont publiés sur `origin` : `git ls-remote` donne les mêmes objets.

| Référence | Objet | Commit | Arbre ou empreinte | Accessibilité |
|---|---|---|---|---|
| Référence anglaise historique (antérieure à CS1) | commit | `e6d9c778e9b3031063150e76445d42d3bd31a30d` (CS0, A-CS-09) | `Volume_I/_EN_` : arbre `47734a43a2c7…`, 29 fichiers | local seulement (branche `consolidation/cs`, non publiée jusqu'à CS8). Les annexes sont aussi récupérables dans IWS-Lean `4bebae9` (publié). AN-CS7-01 |
| `g0-baseline` | tag annoté `4622b8c` | `c74fa047171f…` | `Volume_I` : arbre `1d0974a25f21…` | publié |
| `g0.1-inventaire-ref` | tag annoté `c6c646e` | `05afddd8149d…` | `audits/G0/G0_01_inventory` : arbre `67595cf98a4d…` | publié |
| `iws-notations-v1.0` | tag annoté `72a2054` | `6ec49050040f…` | `notations` : `7dc1271df5a6…` ; `G0_01_inventory` : `1921c207112d…` ; `G0_09_inventory` : `19c68d605948…` | publié |
| `iws-volI-fr-cs6` | tag annoté `7bafaf9` | `f8f37395528d…` (documentaire ; sources identiques à `461e28e`) | `Volume_I` : arbre `f32e3b208f46…` | local (non publié, conformément à la décision de CS6) |

Ces deux arbres d'inventaire sont **identiques** dans `iws-volI-fr-cs6`. Les archives G0 n'ont pas changé depuis `iws-notations-v1.0`, à l'exception du procès-verbal de publication (`a129eb6`), qui est antérieur à CS.

Empreintes sha256 dans `iws-volI-fr-cs6` :

| Fichier | sha256 |
|---|---|
| `audits/CS/JOURNAL_FR.csv` (journal consolidé, 259 lignes) | `2c419c3206b033555111edfca73e44a06b6ed7480d659fd421856b471b35c3a9` |
| `audits/CS/CS6/reference_CS7/MANIFESTE_FR.txt` | `603d68f46a0cdd49f8d03f9d428c6cba5d598208eb132f80d44b86dc3bcba482` |
| `audits/CS/CS0/EN_reference.md` | `422f085f94f2496d8a711fa6102da80978702c7b8540167ce05045ff2b03879f` |
| `audits/CS/CS0/CS0_ecarts_EN_sites.csv` (755 sites) | `1d5a687b0155635ecf77b3e20785088699af28a9437828c383f08b56361fdb14` |
| `audits/CS/CS0/CS0_ecarts_EN_motifs.csv` (98 motifs) | `2af2ed04c8954b3e9cec776fd8f989c4a791c1c71a694311cf89a30d3df0c38d` |
| `notations/registry.yaml` | `fc1aa00acbdd6545274ee91a75e076b652079920888d43790925214d40e498ec` |
| `notations/collisions.yaml` | `f24276a2e6a9084e0efbba514cac7bc68c274556f01587eccc3abec889e244bd` |

`HEAD` est identique à `iws-volI-fr-cs6` pour `Volume_I`, `notations` et le journal.

## 3. Comparaison historique des deux versions antérieures à G0

**Méthode** (`scripts/comparaison_historique.py`, `scripts/correspondance_structurelle.py`) :

- **Squelettes.** Chaque ligne est réduite à un squelette indépendant de la langue :
  - mathématiques normalisées ;
  - labels, renvois, citations et environnements ;
  - sectionnement ;
  - nombres ;
  - un jeton `T` pour le texte seul.
- **Alignement et classement.** Les squelettes sont alignés (difflib), puis chaque bloc non concordant est classé.
- **Marqueurs logiques.** Les paragraphes alignés sont comparés sur leurs marqueurs logiques (nécessaire, suffisant, unicité, existence, au moins, au plus, local, numérique, ouvert). Les 56 écarts ont été **revus un à un**.
- **Statuts.** Ils sont comparés à part, par les balises de statut et la table des énoncés.
- **Labels.** Leur identité n'a **pas** été prise pour une identité de contenu.

**Résultats :**

- **Structure** (`CS7_0_correspondance_structurelle.csv`).
  - Les 29 fichiers sont présents des deux côtés.
  - Douze sont identiques octet pour octet : la bibliographie, les 3 planches avec leurs sources, et les 5 figures scientifiques.
  - Dans les 21 sources, les décomptes sont égaux : 55 chapitres, 318 sections, 115 sous-sections, 1383 affichages, 17 tableaux, 6 inclusions de figures, 18 citations.
  - Les labels sont dans le même ordre, les renvois et les clés citées sont identiques.
  - Après compilation, les 525 labels ont les mêmes numéros imprimés. Les pages diffèrent : 306 contre 303.
- **Contenu.**
  - Les squelettes concordent sur 99,7 % des lignes françaises.
  - Les blocs non concordants sont les suivants : 10 mathématiques, 13 de texte seul, 2 d'ordre, 1 d'insertion et 1 de suppression. Aucun nombre n'est discordant.
  - Les 86 balises de statut et les 53 lignes de la table sont identiques en ordre et en valeur, aux traductions CHOIX → CHOICE et OUVERT → OPEN près.

### Tableau des divergences historiques

Le détail est dans `CS7_0_divergences_historiques.csv`, 17 lignes.

| Catégorie | Écarts | Qualification |
|---|---|---|
| Scientifique, définitionnelle, hypothèses, numérique | aucun (DH-16) | — |
| Notation | DH-04 et DH-05 : indices textuels traduits (`\mathrm{suivante}` → `next`, `constante` → `constant`) ; DH-06 : virgule de fin de formule absente (III l. 441) | traductions légitimes ; ponctuation |
| Éléments absents, ajoutés ou déplacés | DH-02 : titre `IWS` → `Inner World System` ; DH-08 : reflux de lignes, propositions réordonnées dans la phrase | divergence éditoriale (arbitrage) ; reflux légitime |
| Bibliographique | aucun (DH-14) | — |
| Ressources, structure de compilation | DH-01 : encadrement des pages de planche absent ; **DH-13 : les cinq figures scientifiques portent des libellés français dans la version anglaise** | mise en page ; ressources à traduire |
| Traduction | DH-03, DH-07, DH-10, DH-17 : légitimes. **DH-09 (K 479–486) :** « n'est pas observable » est rendu par « is underdetermined by observation » | nuance à revoir |
| Terminologie | DH-11 : *separation depth* au lieu de *separability depth* ; DH-12 : *terminal/path readout* | arbitrage (glossaire) |

**Le paragraphe « Positionnement bibliographique »** compte onze paragraphes des deux côtés, dans le même ordre. Le paragraphe sur les équivalences comportementales est le cinquième dans les deux langues. Aucun réordonnancement n'existe : l'hypothèse provisoire d'un ordre différent est levée.

## 4. Intégrité et compilabilité de la référence anglaise

Le contrôle est fait par `scripts/integrite_EN.sh` ; la sortie est dans `sorties/integrite_EN_sortie.txt`.

- La référence est extraite par `git archive e6d9c77`. Les 29 empreintes sont identiques à `EN_reference.md`.
- `_EN_` est identique entre `e6d9c77` et `HEAD`.
- Chaîne de compilation : TeX Live 2026, pdfTeX 1.40.29, BibTeX 0.99e, avec `SOURCE_DATE_EPOCH` du commit `ae032a1`.
- Deux compilations donnent 303 pages, 0 erreur, 0 indéfini, 6 overfull et 8 underfull. Le PDF est identique dans les deux cas : sha256 `1b0bb25c0847dc9954af1769c5ebd9b0de01cc16369d8ef7a7596322890f1d16`.
- Pour comparaison, le français à `g0-baseline` compile en 306 pages, 0 erreur, 2 overfull et 7 underfull.

L'empreinte relevée en CS0 (`31f99b5c…`) était celle d'une compilation sans date fixée. La nouvelle empreinte est reproductible (AN-CS7-01).

## 5. Localisation anglaise des sites G0 (préparation de CS7a)

Le fichier est `CS7_0_sites_G0_EN.csv`, 755 lignes. Pour chaque site, il donne :

- la ligne anglaise alignée ;
- le label anglais précédent ;
- le nombre d'occurrences de la forme sur les lignes FR et EN, compté dans les segments mathématiques avec frontière de symbole ;
- le nombre d'occurrences dans le fichier anglais, et celles qui ne sont pas visées ;
- l'appartenance au catalogue des collisions.

**Statuts :**

- 677 substitutions sont localisées sur la ligne alignée, avec le même nombre d'occurrences qu'en français.
- 1 substitution est localisée à une ligne près : L1-R300 dans `main.tex`, effet du reflux du paragraphe.
- Les 77 interventions rédactionnelles sont localisées par alignement : les segments mathématiques du passage français sont présents dans le passage anglais.
- Aucun site n'est à examiner.

**Nature pour CS7a :**

- 678 substitutions notationnelles ;
- 62 interventions rédactionnelles, à traduire à partir du français d'après G0, sans remplacement lexical ;
- 15 corrections scientifiques historiques : A-G02-14 (4 sites), A-G02-15-ARB (7 sites), A-G02-16 (4 sites). Elles sont traitées à part.

**Collisions et polysémie :**

- 665 des 678 formes remplacées figurent dans `notations/collisions.yaml`.
- 10 couples (fichier, forme) totalisent **55 occurrences anglaises non visées**, qui ne doivent pas être remplacées. Le détail est dans le plan.

**Macros :** `iws-notations.sty` est absent de l'anglais. CS7a doit l'ajouter, sous forme de copie générée, avant toute substitution par macro.

## 6. Correspondance avec `JOURNAL_FR.csv` (préparation de CS7b)

Le fichier est `CS7_0_correspondance_journal.csv`, 259 lignes. Les identifiants `id_mod` et `id_cs0` ainsi que le `commit_FR` sont conservés.

| Catégorie | CS1 | CS2 | CS3 | CS4 | CS5 | CS6 | Total |
|---|---|---|---|---|---|---|---|
| à harmoniser scientifiquement | 55 | 92 | 34 | 16 | 25 | 5 | 227 |
| à traduire (report éditorial) | | 2 | | | | 7 | 9 |
| déjà couverte | | | | | | 5 | 5 |
| sans objet pour l'anglais | | | | | | 16 | 16 |
| nécessitant un arbitrage | | | | 2 | | | 2 |

**Sites :**

| Type de site | Lignes |
|---|---|
| Label présent dans l'anglais | 201 |
| Renvoi présent | 15 |
| Lignes agrégées (`multiple`) | 21 |
| Passages sans label | 8 |
| Registre notationnel | 4 |
| Fichier nouveau (`iws-unsrt-doi.bst`) | 1 |
| Labels d'énoncés ajoutés en CS3 et CS4 | 2 |
| Lignes de table renvoyant à des propositions ajoutées en CS3 | 7 |

Les deux labels ajoutés sont `prop:G-ancree-maximalite` et `prop:E-existence-cycle-R2`. Leurs sites sont à créer après le label anglais précédent. Les sept lignes de table sont absentes de l'anglais, et leur report suit la création des propositions.

**« Déjà couvertes » :** CS6-TERM-01 à 05. L'anglais historique emploie « Appendix / Appendices » 117 fois, toutes casses confondues (61 occurrences avec majuscule), et jamais « Annex » hors noms de fichiers.

**Indice de couverture possible :** pour 7 lignes, tous les segments mathématiques nouveaux figurent déjà dans la section anglaise. Elles sont à examiner, et ne sont pas classées « déjà couvertes ».

## 7. Glossaire provisoire

Le glossaire est dans `CS7_0_glossaire.md`, 18 entrées.

**Termes confirmés par l'usage historique :**

- équivalence observationnelle → *observational equivalence* ;
- congruence comportementale → *behavioral congruence*, en orthographe américaine comme l'ensemble de l'anglais ;
- repos périodique → *periodic rest state* ;
- trace → *trace* ;
- activité locale → *local activity* ;
- accessibilité → *accessibility* ;
- frontière relative → *relative boundary* ;
- Annexe → *Appendix* ;
- Tome → *Book* ; le volume s'appelle *Volume I*.

**Termes proposés (absents de l'anglais historique) :**

- *anchored equivalence* ;
- *observational quotient* ;
- *observation resolution*.

**Termes à arbitrer :**

- **G-04** *terminal/path readout* (historique, recommandé) ou *reading* (programme). « Readout » rend partout la lecture ρ et coïncide avec II.PRES.READOUT.
- **G-05** *interface cycle* ou *cycle of the interface*.
- **G-08** θ : *intermediate phase* (A-CS-33) ou *intermediate clock* (historique).
- **G-09** *separability depth* (programme, recommandé, cohérent avec *separability*) ou *separation depth* (historique, 13 occurrences).
- **CTRL** (balise apparue après G0) : à confirmer.

## 8. Plan de CS7a, CS7b et CS7c

Le plan est dans `CS7_0_plan_CS7abc.md`. Il fixe :

- l'ordre de travail ;
- le journal anglais proposé (`JOURNAL_EN.csv`) ;
- un contrôle structurel à chaque étape, par la même comparaison de squelettes :
  - après CS7a, contre `iws-notations-v1.0` ;
  - après CS7b, contre `iws-volI-fr-cs6`, sur 541 labels ;
- deux compilations reproductibles par étape ;
- les points à arbitrer avant chaque sous-jalon.

## 9. Anomalies

| id | Objet | Nature | Proposition |
|---|---|---|---|
| AN-CS7-01 | La référence anglaise (`e6d9c77`) n'existe que localement. L'empreinte PDF de CS0 n'était pas reproductible. | conservation, reproductibilité | Garder `e6d9c77` jusqu'à CS8 (publication de la branche). L'empreinte reproductible `1b0bb25c…` remplace celle de CS0 pour la suite. |
| AN-CS7-02 | Les 5 figures scientifiques de la version anglaise ont des libellés français (DH-13). | ressources | Arbitrage CS7c : régénérer les libellés hors des dépôts de calcul historiques, ou garder des figures françaises avec une légende anglaise. |
| AN-CS7-03 | Titre du volume : `IWS` (FR) / `Inner World System` (EN) (DH-02). | éditoriale | Arbitrage CS7c. |
| AN-CS7-04 | K 479–486 : « n'est pas observable » rendu par « is underdetermined by observation » (DH-09). | nuance de traduction, sans divergence établie | Revoir en CS7b ou CS7c à partir de l'état français de référence, sans modifier le français. |
| AN-CS7-05 | Termes à arbitrer : G-04, G-05, G-08 (deux lignes du journal), G-09, CTRL. | terminologie | Arbitrage avant CS7a pour G-08, avant CS7c pour les autres. |
| AN-CS7-06 | 21 lignes du journal agrégées (`multiple`) et 8 sans label. | traçabilité | Éclater site par site au moment du report en CS7b. |
| AN-CS7-07 | Trois occurrences de *behaviour* dans un anglais par ailleurs américain. | orthographe | CS7c. |

Aucune anomalie scientifique n'a été trouvée dans la comparaison historique.

## 10. Exclusions et contrôles de non-modification

| Objet | Contrôle |
|---|---|
| `Volume_I`, `notations`, `audits/G0` | identiques à `HEAD` (`git diff --quiet`) |
| Tags `g0-baseline`, `g0.1-inventaire-ref`, `iws-notations-v1.0`, `iws-volI-fr-cs6` | inchangés (objets du § 2) |
| IWS-Lean (`19ce946`) | seul le diff local de `lakefile.toml` est présent, et préservé |
| IWS_1 (`4240233`), IWS_2 (`a39c2d2`) | propres |
| `_EN_` | non modifié |

Aucune simulation, formalisation ou obligation ouverte n'a été traitée.

Le seul ajout au dépôt est le répertoire non suivi `audits/CS/CS7/CS7_0/`. Les compilations ont été faites dans le répertoire temporaire de session.

## 11. Fichiers livrés (`audits/CS/CS7/CS7_0/`)

**Rapport et livrables :**

- `CS7_0_rapport.md` (ce rapport) ;
- `CS7_0_divergences_historiques.csv` ;
- `CS7_0_correspondance_structurelle.csv` ;
- `CS7_0_sites_G0_EN.csv` ;
- `CS7_0_correspondance_journal.csv` ;
- `CS7_0_glossaire.md` ;
- `CS7_0_plan_CS7abc.md`.

**Scripts** (Python système `python3 -I`, sans dépendance externe ; lecture seule par `git show`) :

- `scripts/comparaison_historique.py` ;
- `scripts/correspondance_structurelle.py` ;
- `scripts/localisation_sites_g0.py` ;
- `scripts/correspondance_journal.py` ;
- `scripts/integrite_EN.sh`.

**Sorties :** `sorties/CS7_0_ecarts_bruts.csv` (83 blocs) et les sorties texte des cinq scripts.

## 12. Décisions demandées

1. Validation de CS7.0 et de ses livrables, et commit de `audits/CS/CS7/CS7_0/`.
2. Arbitrage de G-08 (θ), requis avant CS7a, puisque CS4-III-02 et CS4-III-03 en dépendent en CS7b.
3. Orientation sur G-04, G-05, G-09, CTRL, AN-CS7-02 (figures) et AN-CS7-03 (titre). Ces points peuvent attendre CS7c.
4. Autorisation d'ouvrir CS7a.
