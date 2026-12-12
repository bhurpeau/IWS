# CS8-final — Candidat de publication du volume I, version 1.0

Statut : **candidat soumis à validation (12 décembre 2026)**. Commits locaux sur `consolidation/cs` seulement : aucune fusion, aucun tag, aucun push, aucune release.

## 1. Références

| élément | valeur |
|---|---|
| commit des sources FR et EN | `276142226c2d1e9dd7da278e8b3c4cf6a784d6e4` |
| commit documentaire | celui qui contient ce rapport ; il sera désigné par le tag `iws-volI-v1.0` |
| PDF français | `c40eaef9b546ab1c8b0c562e1ac0c277479ca6ee06ac903106f037a21452a4d4` |
| PDF anglais | `af8b247b05df457cc6ed131eb20a7614bc485b4ec379a4d1ead43b898592bd3d` |
| références antérieures, inchangées | `iws-volI-fr-cs6` (sources `461e28e`), `iws-volI-en-cs7c` (sources `84dd55a`) |
| empreintes complètes | `CS8F_MANIFESTE_BILINGUE.txt` |

## 2. Bilan des 19 arbitrages

| arbitrage | décision | correction réalisée |
|---|---|---|
| AR-01 | A-CS-58 | *priming*, *interface priming*, *priming episode*, *primed histories* : 37 occurrences sur 35 lignes EN. CS8 en annonçait 34 ; *preconditioned histories* (Annexe H) n'avait pas été compté. Les 13 autres lignes (*preconditioner*, *history-dependent preconditioning*) sont conservées. Entrée G-54 |
| AR-02 | A-CS-60 | couvertures identiques dans leur structure ; « Version 1.0 — décembre 2026 » / *Version 1.0 — December 2026* ; BadH conservé ; septembre 2026 rappelé dans les notes de version |
| AR-03 | A-CS-60 | trois figures FR accentuées dans `Volume_I/fig/scientifiques/fr/` ; originaux conservés ; légende : « histoires réelles » |
| AR-04 | A-CS-59 | G l. 975 : « profondeur de séparabilité » / *separability depth* ; G-09 révisée |
| AR-05 | A-CS-60 | « puits positif » (Annexe D) |
| AR-06 | A-CS-60 | « Partie » sur les six pages de partie |
| AR-07 | A-CS-60 | boîte de numéro élargie dans les deux tables des matières |
| AR-08 | A-CS-60 | pages blanches sans en-tête ni folio ; planches sans en-tête, folio en pied de page |
| AR-09 | A-CS-60 | titre, auteur, langue (`fr-FR`, `en-US`) lus dans les PDF produits |
| AR-10 | A-CS-61 | *inertness of ssc* (Annexe I) ; *inertia* conservé pour l'inertie dynamique (4 lignes) |
| AR-11 | A-CS-61 | *A witness pair*, *is a witness of* (Annexe K) ; *control* conservé pour les témoins expérimentaux, et là où le français dit « contrôle » |
| AR-12 | A-CS-61 | *Separability tree* |
| AR-13 | A-CS-61 | *Ultrametrics and separability* |
| AR-14 | A-CS-61 | `\backmatter` final supprimé |
| AR-15 | A-CS-62 | rectification de l'écart #52, au §5 ; CS7c non modifié |
| AR-16 | A-CS-62 | états actualisés dans les deux journaux ; 63 lignes CS8-final ajoutées (14 FR, 49 EN) ; empreintes au manifeste |
| AR-17 | A-CS-62 | `SHA256SUMS` avec noms relatifs |
| AR-18 | A-CS-62 | README : deux versions du volume I et leur statut, IWS-Lean `19ce946` |
| AR-19 | A-CS-62 | `.git/refs/.DS_Store` supprimé après identification (fichier Finder, en-tête `Bud1`, 6148 octets) ; `git fsck --full` sans erreur |

## 3. Contrôles

| contrôle | résultat |
|---|---|
| différentiel par rapport aux références | texte de référence + 63 remplacements déclarés = texte actuel, octet pour octet, dans les 15 fichiers modifiés ; 3 figures ajoutées ; rien de supprimé (`sorties/cs8f_differentiel.txt`) |
| rattachement | chaque remplacement porte son arbitrage (`sorties/cs8f_corrections.csv`) |
| formules, nombres, renvois, citations, statuts | inchangés dans tous les fichiers de contenu (hors préambules) |
| relecture comparative des passages modifiés | faite sur toutes les corrections, avec le français en regard ; hypothèses, conclusions et portées inchangées |
| texte des PDF avant et après | comparé page par page : chaque différence relève d'un arbitrage |
| labels | 541 dans chaque langue, mêmes numéros entre FR et EN et par rapport aux références |
| statuts de la table | 67 : 53 PROP, 7 PROP-COND, 4 DEF, 2 PROP-NUM, 1 OUVERT ; identiques |
| citations et DOI | 17 et 13, identiques ; `.bbl` inchangés |
| compilations | 2 par langue depuis le commit, identiques ; 337 pages chacune |
| références indéfinies, débordements | 0 et 0 |
| avertissements LaTeX | 0 ; *Underfull* : 15 (FR), 12 (EN), comme dans les références |
| avertissements de paquets | 1 par langue (`tcolorbox`, *Using nobreak failed*), déjà présent dans les références |
| examen visuel | couvertures, planches, pages blanches, page de partie, page v de la table des matières (contient 37.10 à 37.12), les trois figures FR et leurs pages |
| figures FR | 0 pixel modifié hors des zones de libellés (cadre de légende compris) ; production reproductible (`figures/cs8f_figures_controle.txt`) |
| CSV CS8 | `couverture_lecture` : 23 lignes, dont 5 mal structurées, à 10 champs désormais ; `concordance_scientifique` : 28 lignes, dont 27 mal structurées, à 7 champs désormais ; identifiants et texte conservés |

Les CSV comptent des lignes physiques. Dans `CS8_ecarts_bilingues.csv`, 55 lignes représentent 63 éléments : 45 lignes pour les 53 écarts de CS7c,
1 ligne de pagination et 9 écarts supplémentaires.

## 4. Figures françaises

Le code de tracé de CS7c et les données archivées d'IWS_1 (`4240233`, lecture seule) ont été réemployés sans simulation. Deux précautions ont été nécessaires :
- les accents changent la hauteur des textes, ce qui déplaçait légèrement les axes. Les marges ont été figées sur celles du rendu historique ;
- pour `figure_raccord_frontiere`, les pixels de l'original sont conservés partout hors des libellés modifiés (voir §5).

## 5. Rectificatifs à CS7c et CS8

1. **Écart #52.** Les deux bibliographies compilées emploient `\doilink` (14 occurrences chacune). Il n'y a pas de passage à `\href` en anglais.
2. **Identité au pixel des figures du Tome III.** CS7c (`figures/README.md`, `cs7c_figures_controle.txt`) puis CS8 annonçaient que le rejeu français était identique au pixel près aux trois originaux.
   C'est exact pour deux figures. Pour `figure_raccord_frontiere`, 213 pixels d'anticrénelage, sur les segments de transition, diffèrent de 1 niveau sur 255.
   L'écart est invisible et ne touche ni les données ni les libellés. Il n'avait pas été vu parce que `ImageChops.difference(...).getbbox()` n'examine que le canal alpha d'une image RGBA.
   La figure anglaise correspondante vient du même code ; elle est conservée telle quelle. Le contrôle CS8-final compare les quatre canaux.

Les fichiers de CS7c ne sont pas modifiés. Les rapports CS8, jamais commités auparavant, portent ces rectificatifs datés.

## 6. Écarts résiduels

- Les trois originaux français sans accents et leurs copies dans `_EN_` restent dans le dépôt comme ressources historiques ; aucun PDF ne les emploie.
- Les notations mathématiques des figures françaises et leur ponctuation (« -- ») restent celles des originaux.
- La légende de `fig:t3-raccord-frontiere` conserve *serves as a control* : le français dit « sert de contrôle ».
- La date de couverture est donnée au mois ; voir `CS8F_procedure_publication.md`.
- `.git` contient trois autres `.DS_Store` (racine, `objects`, `logs`), sans effet sur `git fsck` ; ils sont laissés en place, l'autorisation ne visant que celui de `refs`.
- `git fsck` signale deux objets fantômes (un commit et un blob non référencés), sans erreur ; ils ne sont pas touchés.

## 7. Limites de la validation

- Une seule relecture comparative, interne, faite sur les sources ; pas de lecture visuelle intégrale des PDF. Ce n'est pas une expertise scientifique externe.
- Démonstrations non revérifiées ; certifications Lean non rejouées.
- Figures du Tome II : ni script ni données archivés, contrôles limités à la zone de dessin et aux libellés.
- Reproductibilité établie pour TeX Live 2026 (pdfTeX 1.40.29) et les paramètres documentés.

## 8. État distant

Relevé en lecture seule (`CS8F_etat_distant.txt`) : la branche `main` distante est à `a129eb6`, ancêtre de `consolidation/cs`. La fusion en avance rapide est possible. Ni `consolidation/cs`, ni
aucun tag CS, ni `iws-volI-v1.0` n'existent sur le distant. Il n'y a aucune collision.

## 9. Livrables

`CS8F_MANIFESTE_BILINGUE.txt`, `CS8F_procedure_publication.md`, `CS8F_etat_distant.txt`, `CS8F_obligations_ouvertes.md`, `CS8F_bilan_campagne.md`, `CS8F_glossaire.md`,
`publication/` (notes de version FR et EN, message de tag, `SHA256SUMS`, et les deux PDF, présents localement et non versionnés), `scripts/`, `figures/`, `sorties/`.
