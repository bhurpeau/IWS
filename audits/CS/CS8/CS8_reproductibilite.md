# CS8.1 — Intégrité et reproductibilité du volume I (FR et EN)

Statut : **validé le 12 décembre 2026**. Les suites données sont dans `CS8-final/CS8F_rapport.md`. Les contrôles ont été exécutés par des scripts écrits en CS8
(`scripts/`), indépendants de ceux des campagnes précédentes. Les sorties brutes sont restées dans un répertoire
temporaire de session et ne sont pas versionnées ; les résultats sont reportés ici.

## 1. Références contrôlées

| référence | commit sources | commit documentaire / tag | manifeste |
|---|---|---|---|
| français | `461e28e` | `f8f3739` = `iws-volI-fr-cs6` | `audits/CS/CS6/reference_CS7/MANIFESTE_FR.txt` |
| anglais | `84dd55a` | `5382363` = `iws-volI-en-cs7c` | `audits/CS/CS7/CS7c/reference_CS8/MANIFESTE_EN.txt` |

Aucun fichier de ces références n'a été modifié. Le dépôt n'a reçu que les fichiers créés dans `audits/CS/CS8/`.

## 2. Recompilation propre

Procédure (`scripts/cs8_compile.sh COMMIT SOUS-DOSSIER RÉPERTOIRE`) : `git archive` du commit, extraction dans un
répertoire vide, `_EN_` retiré pour le français, `SOURCE_DATE_EPOCH=1796816233` (date du commit `ae032a1`),
`FORCE_SOURCE_DATE=1`, variables `TEXINPUTS`, `BIBINPUTS` et `BSTINPUTS` vidées, puis pdflatex → bibtex → pdflatex → pdflatex.
Chaîne utilisée : pdfTeX 3.141592653-2.6-1.40.29 et BibTeX 0.99e (TeX Live 2026).

| id | compilation | sha256 du PDF | attendu | pages | overfull | underfull | réf. indéfinies | avertissements |
|---|---|---|---|---|---|---|---|---|
| R-01a | FR à `461e28e` | `5dbeff5470f4de594088e24a165c301b7184dfe26e80c4301abc157cb7387efd` | identique | 337 | 0 | 15 | 0 | 1 (tcolorbox) |
| R-01b | FR à `f8f3739` (tag) | identique à R-01a | identique | 337 | 0 | 15 | 0 | 1 |
| R-02a | EN à `84dd55a` | `3b396f0060c5844c96f7d884cad29829d95ccc8c25acfaf6a406466ab621cdd1` | identique | 337 | 0 | 12 | 0 | 1 (tcolorbox) |
| R-02b | EN à `5382363` (tag) | identique à R-02a | identique | 337 | 0 | 12 | 0 | 1 |

Le seul avertissement est un avertissement de paquet tcolorbox (« Using nobreak failed »), présent dans les deux langues.
L'affirmation « 0 avertissement LaTeX » des manifestes est exacte au sens strict des lignes `LaTeX Warning`, mais pas au
sens large (C-012).

## 3. Labels, renvois, citations, DOI (`scripts/cs8_labels.py`)

- Labels : 541 dans le `main.aux` FR et 541 dans le `main.aux` EN. Ce sont les mêmes clés, aucune n'est absente ou en plus, et aucun numéro imprimé ne diffère.
- Renvois : aucune référence indéfinie dans les deux journaux de compilation. Le criblage des sources appariées (`screen.py`)
  ne trouve aucune différence de `\ref`, `\eqref`, `\label` ou `\cite` entre blocs alignés.
- Citations : 17 clés, identiques.
- DOI : 13 DOI identiques dans les deux `.bbl`, et 13 liens `doi.org` dans chaque PDF.
- Les `.bbl` sont identiques, à l'exception de quatre champs traduits dans deux entrées (`leanforcontrol` : note ; `iwslean` : titre, `howpublished`, note), sans changement des URL, du commit `19ce946` ni de la version.
  Les deux `.bbl` emploient `\doilink` : la mention « `\doilink` → `\href` » de l'écart #52 de CS7c est donc inexacte (C-009).

## 4. Manifestes, objets et registres (`scripts/cs8_integrite.py`)

- MANIFESTE_FR : ses 42 entrées sont conformes aux blobs de `461e28e`. Le fichier JOURNAL_FR diffère à `f8f3739`, ce qui est attendu puisque le manifeste porte sur le commit de référence.
- MANIFESTE_EN : ses 36 entrées sont conformes aux blobs de `84dd55a`, de `5382363` et de l'arbre de travail.
- Exhaustivité des fichiers suivis : 60/60 (FR) et 36/36 (EN).
- Empreintes : sha256(MANIFESTE_EN) = `305f8150…` et sha256(JOURNAL_EN) = `86f4ed05…`, conformes au §12 de CS7c.
- `iws-notations.sty` et `iws-unsrt-doi.bst` sont identiques octet pour octet en FR et en EN.
- Entre `461e28e` et `HEAD`, aucune modification ne touche `Volume_I` hors `_EN_`, `notations/` ou `audits/G0/`. L'intervalle
  `84dd55a..5382363` ne modifie que trois fichiers documentaires.
- Les 7 tags annotés sont présents et leurs cibles sont conformes (voir le manifeste bilingue). `main` = `origin/main` = `a129eb6`,
  ancêtre de `consolidation/cs` : une fusion en avance rapide est possible. **L'état distant n'a pas été interrogé** : la
  branche `consolidation/cs` et les tags CS ne figurent pas parmi les références de suivi locales.
- `git fsck` signale `badRefName` pour `.git/refs/.DS_Store`, un fichier Finder (C-008). Aucun objet n'est corrompu.
  Je propose de supprimer ce fichier ; ce n'est pas fait.

## 5. Dépôts externes (lecture seule)

- `IWS_1` et `IWS_2` : arbres propres avant et après CS8. Le rejeu des figures du Tome III a lu `IWS_1/output_theory`
  sans rien y écrire.
- `iws-lean` : seul `M lakefile.toml` est présent, et ce diff local est préservé. Le commit `19ce946` cité par le volume existe.
  Le `README.md` racine d'IWS cite encore `e9fb1a6` (C-007, C-013).

## 6. Anomalies documentaires relevées (sans effet sur les PDF)

| id | objet | constat | proposition |
|---|---|---|---|
| C-008 | `.git/refs/.DS_Store` | `badRefName` dans fsck | supprimer le fichier (hors objets Git) |
| C-009 | écart #52 de CS7c | « `\doilink` → `\href` » inexact | rectifier dans le rapport de clôture, sans réécrire CS7c |
| C-010 | `IWS_volI_EN_CS7c.pdf.sha256.txt` | chemin absolu d'un répertoire temporaire d'une autre session | nom de fichier relatif dans le manifeste de publication |
| C-011 | `JOURNAL_FR.csv` (243 lignes « à faire » en `etat_EN`) ; `JOURNAL_EN.csv` (1003 lignes « non commité ») | états périmés | mise à jour documentaire **à la clôture**, dans un commit distinct. JOURNAL_FR figurant au manifeste FR, il faudra documenter son nouveau sha |
| C-012 | « 0 avertissement LaTeX » | il existe un avertissement de paquet | préciser « 0 LaTeX Warning, 1 Package Warning » |
| C-013 | `README.md` racine | référence IWS-Lean périmée (`e9fb1a6`) | actualiser à la clôture |

## 7. Contrôles non faits

- Les PDF n'ont pas été compilés avec une autre version de TeX Live : la reproductibilité est établie pour la chaîne ci-dessus seulement.
- L'état du dépôt distant (`origin`) n'a pas été vérifié.
- Les certifications Lean n'ont pas été rejouées (hors mandat).
