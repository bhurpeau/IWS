# CS8.3 — Contrôle éditorial et graphique (FR 461e28e / EN 84dd55a)

Statut : **validé le 12 décembre 2026**. Les suites données aux arbitrages sont dans `CS8-final/CS8F_rapport.md`.
Ce document ne contient que des propositions ; leur application est décrite dans `CS8-final/`.
Aucune figure n'a été régénérée dans le dépôt. Les PDF examinés sont ceux recompilés en CS8.1, dont les empreintes sont égales à celles des manifestes.

## 1. Contrôles faits

| objet | méthode | étendue | résultat |
|---|---|---|---|
| structure des PDF | `pdfinfo`, `pdftotext -layout` | 2 × 337 pages, A4 | conforme |
| tables des matières | extraction et alignement des entrées | intégrale : 386 entrées de chaque côté | même numérotation, dans le même ordre. Les numéros de page diffèrent de 1 à partir de 36.2 ; c'est admis, la pagination n'est pas imposée |
| couvertures | rendu raster côte à côte | p. 1 | différence #40 (C-045) |
| pages de Tome et de partie | rendu raster côte à côte | Tome I p. 15, partie I p. 53 ; titres de toutes les autres pages relus dans le texte extrait | C-040 |
| planches I–III | rendu raster côte à côte (p. 17) ; diff des sources TikZ | planche I examinée visuellement ; les trois sources sont identiques octet pour octet | dessin identique, légendes traduites |
| pages blanches et en-têtes | rendu raster (p. 48) ; texte extrait des pages 48, 50, 96, 98 | échantillon | C-041, C-043 |
| légendes de figures | texte extrait | 5/5 | numérotation 18.1, 19.1, 37.1, 38.1, 38.2 identique ; contenu concordant (lecture des sources) |
| tableaux | sources et texte extrait | tous | aucun flottant « Tableau ». Les tableaux en ligne ont été lus dans les sources (C-021 à C-033) |
| figures scientifiques EN | voir §2 | 5/5 | conformes |
| corps des pages | — | **non relu à l'écran page à page** | la lecture sémantique a porté sur les sources (CS8.2) |

## 2. Figures scientifiques (C-037, C-038)

| figure | label | méthode EN (CS7c) | contrôle CS8 | verdict |
|---|---|---|---|---|
| trois seuils | `fig:t2-trois-seuils` | A : couche texte remplacée | sha256 = README ; rendu raster 110 dpi : aucune différence au-dessus du seuil 120/255 dans la zone de dessin (écarts faibles = anticrénelage) ; libellés relus | conforme |
| durée critique | `fig:t2-duree-appropriation` | A | sha256 ; intérieur des axes sans différence ; libellés relus | conforme |
| F-III.3 séparabilité | `fig:t3-separabilite-budgets` | B : retracé | **rejeu indépendant** de `cs7c_figures_III.py` (matplotlib 3.10.9, données archivées `IWS_1/output_theory`, aucune simulation, sortie hors dépôt) : le rendu FR est identique pixel pour pixel (RGBA) à l'original, le rendu EN est identique octet pour octet au fichier du dépôt ; un seul code, où la langue n'est qu'un dictionnaire de libellés | conforme |
| F-III.9 frontière | `fig:t3-frontiere-reponse` | B | idem | conforme |
| F-III.10 raccord | `fig:t3-raccord-frontiere` | B | idem | conforme |

**Rectificatif CS8-final.** Pour F-III.10 (`figure_raccord_frontiere`), le rendu FR rejoué n'est pas strictement identique à l'original : 213 pixels
d'anticrénelage, sur les segments de transition, diffèrent de 1 niveau sur 255 (invisible). Le contrôle utilisé en CS7c et repris ici (`ImageChops.difference(...).getbbox()`)
n'examine que le canal alpha d'une image RGBA et ne pouvait pas détecter cet écart. F-III.3 et F-III.9 sont identiques au pixel près (recontrôlé sur les quatre canaux).
Le rendu EN reste identique octet pour octet au fichier du dépôt.

Traductions des libellés vérifiées : fronce → *cusp* ; plafond → *ceiling* ; ligne morte → *dead line* ;
raccords K (flanc droit) → *K junctions (right flank)* ; « capture possible selon le protocole » → *capture possible depending on the protocol*.
La figure ne mentionne pas g_F, et la prédiction linéarisée reste distincte de la dyade complète.

**C-038 (anomalie FR historique, AN-CS7c-04).** Les trois PNG français du Tome III ont des libellés sans accents :
« frontiere », « inferieure », « superieure », « bornee », « reelles », « region de reorganisation », « approprie », « mnesique ».
La légende française de F-III.9 cite *histoires reelles* (écart #46).
*Proposition :* retracer les trois PNG français avec le même script et un dictionnaire FR accentué (aucune simulation :
mêmes données archivées). Corriger ensuite la citation dans la légende (« histoires réelles »). Le contrôle serait que seules
les zones de texte diffèrent. Cette correction **modifie la référence française gelée** : elle demande un arbitrage et un nouveau
cycle FR (sources, manifeste, empreinte PDF).

## 3. Anomalies éditoriales

| id | portée | lieu | constat | proposition |
|---|---|---|---|---|
| C-039 | commune | tables des matières, §37.10–37.14 | numéro collé au titre (« 37.13Rencontre », « 37.13Meeting ») | élargir la boîte de numéro des sections (`\l@section`, ou `tocloft` avec `\cftsecnumwidth`) |
| C-040 | FR seul | pages de partie (6) | « partie I » en minuscule (`\partname` de babel-french) ; la table des matières n'est pas touchée | `\renewcommand\partname{Partie}` dans les captions françaises |
| C-041 | commune | pages blanches avant les pages de Tome (p. 48, 50, 96, 98) | en-tête courant du chapitre précédent sur une page vide | `\cleardoublepage` avec page vide sans en-tête (par ex. paquet `emptypage`) |
| C-042 | commune | métadonnées PDF | `Title` et `Author` vides | `\hypersetup{pdftitle=…, pdfauthor=BadH, pdflang=fr-FR / en-GB}` |
| C-043 | commune, mineure | pages de planche (p. 17, 51, 99) | en-tête courant hérité de la section précédente | `\thispagestyle{plain}` (ou `empty`) dans `\planche` |
| C-001 | EN seul, sans effet | `main.tex` EN l. 328 | `\backmatter` placé juste avant `\end{document}` : aucun effet sur le PDF ; absent des 53 écarts | supprimer (ou ajouter au FR) |
| C-019 | FR seul | Annexe D l. 42 | « puit positif » au lieu de « puits » (EN *positive well*) | corriger « puits » |
| C-005 | commune | couverture | « septembre 2026 » | actualiser la date au moment de la publication |

Chacune de ces propositions modifierait les empreintes des PDF. Elles ne sont pas bloquantes ; je recommande de les grouper dans
un seul cycle « éditorial de publication » ou de les reporter à une version 1.1.

## 4. Couvertures (C-045, écart #40, A-CS-56)

| | français actuel | anglais actuel (validé A-CS-56) |
|---|---|---|
| titre | IWS | IWS — Inner World System |
| ligne 2 | — | Volume I |
| sous-titre | Noyau hybride, système ouvert, interface et histoires | Hybrid core, open system, interface and histories |
| auteur, date | BadH, septembre 2026 | BadH, September 2026 |

*Proposition d'harmonisation (choix d'auteur), sans modifier l'anglais validé :* utiliser pour le français le titre
« IWS — Inner World System », garder le nom du projet en anglais, ajouter « Volume I » et conserver le sous-titre ; actualiser la date dans les deux langues.
*Variante :* « IWS — Inner World System », puis « Volume I », puis « Noyau hybride, système ouvert, interface et histoires ».
Toute modification de la couverture française rouvre la référence FR (nouveau commit de sources, nouveau manifeste).

## 5. Écarts bilingues

Les 53 écarts de CS7c ont été revus (`CS8_ecarts_bilingues.csv`). 52 sont conformes, et un est inexact :
- #52 est inexact (C-009) ;
- parmi les écarts conformes, #46 et #50 sont fidèles à la source mais renvoient à des anomalies françaises ou communes (C-038, C-026).

Neuf écarts supplémentaires, non répertoriés, ont été relevés (S8-01 à S8-09). Le seul à arbitrer sur le fond est S8-02,
la traduction « amorçage » → *preconditioning*.
