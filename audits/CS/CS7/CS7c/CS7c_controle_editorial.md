# CS7c — Rapport de contrôle éditorial de l'anglais

Statut : **validé** (10 décembre 2026). Objet : PDF anglais `3b396f00…` (337 pages), sources de l'arbre de
travail décrites par `reference_CS8/MANIFESTE_EN.txt`.

## 1. Compilation

| élément | résultat |
|---|---|
| deux compilations reproductibles | PDF identiques octet pour octet, sha256 `3b396f0060c5844c96f7d884cad29829d95ccc8c25acfaf6a406466ab621cdd1` |
| pages | 337 (français 461e28e : 337) |
| erreurs, références indéfinies, avertissements LaTeX | 0, 0, 0 |
| overfull | **0** (CS7b : 5) |
| underfull | 12 (français : 15) ; non traités, conformément au §5 (CS7c.5) |
| labels | 541 = 541 ; 0 numéro imprimé différent |

## 2. Défauts traités

| id | défaut (CS7b) | traitement |
|---|---|---|
| CS7c-E-02 | Partie II l. 99–106 : chaîne causale trop large de 62,9 pt (le rapport CS7b l'attribuait à la « planche D » ; le journal de compilation le situe à la l. 106 de la Partie II, voir AN-CS7c-01) | `aligned` sur deux lignes |
| CS7c-E-03 | Annexe D l. 1902 : encadré trop large de 31,6 pt | `array{c}` sur deux lignes dans `\boxed` |
| CS7c-E-04 | en-tête courant de B.12 trop large de 64,6 pt (apparu après l'encadrement des planches, qui change la parité des pages) | `\sectionmark` abrégé |
| — | en-tête courant de K.6 (17 pt, AN-CS7b-07) | disparu : le titre devient *… undecidability of its support* (CS7c-T-29), plus court |
| CS7c-E-05 | deux en-têtes *Statement* de la table des énoncés (4 pt) | colonnes 0,085 / 0,45 |
| CS7c-E-01 | DH-06 : virgule de fin de formule (III l. 441) | rétablie ; après lecture de la phrase complète (A-CS-55), *Consider …, and subject it to* : *subjected to*, placé après la formule, pouvait se rattacher à \(\mathfrak X\) |
| CS7c-P-01, P-02 | DH-01 : planches sans centrage vertical ni saut de page | `\hspace{0pt}\vfill … \vfill\hspace{0pt}\newpage`, comme en français |
| CS7c-P-03, P-04 | couverture | *IWS — Inner World System* / *Volume I* / sous-titre des trois Tomes |
| CS7c-P-05 | casse du titre de planche I (*The Furrow*) | *The furrow*, comme II et III |

`3\,\%` (AN-CS7b-07) reste en mode mathématique comme en français : convention typographique sans défaut à l'impression.

## 3. Vérifications

- **Équations** : C1 compare les contenus mathématiques EN `iws-volI-en-cs7b` → CS7c ; seuls changent la virgule DH-06 et les deux mises en forme `aligned` / `array` (texte identique).
- **Tableaux** : largeurs de colonnes de la table des énoncés seulement ; valeurs inchangées (C4).
- **Figures et légendes** : cinq figures anglaises vérifiées à l'écran (pages 65, 68, 131, 141, 145) ; légendes homogènes (phrase complète, point final) ; une légende adaptée (CS7c-F-06).
- **En-têtes, pieds de page** : 0 overfull ; en-têtes B.12 et K.6 contrôlés.
- **Table des matières** : *Book I — …* à *Book III — …* ; titres de chapitres et sections en casse de phrase (contrôle automatique : aucun titre en casse de titre, hors noms propres *R1*, *R2*).
- **Couverture et planches** : pages 1, 17 et suivantes vérifiées à l'écran.
- **Contrôles linguistiques automatiques** (sources) : aucune graphie britannique hors titre bibliographique publié ; aucune faute *a / an* ; aucun mot doublé ; aucun guillemet ni espace insécable français (`«`, `»`, `~:`, `~;`) ; aucun calque *allows to / permits to / in function of / it is question*. *makes it possible to* (29) et *at the level of* (4) sont de l'anglais correct et n'ont pas été réécrits.
- **Conventions françaises non transposées** : point décimal, pas d'espace avant `:` `;` `?` `!`, guillemets ``…''.

## 4. Limites

- L'examen visuel du PDF a porté sur les pages modifiées, la couverture, les planches, les figures, la table des matières et la table des énoncés, pas sur les 337 pages une à une.
- La relecture d'ensemble de CS7c.2 a été faite par recherches systématiques (variantes du glossaire, graphies, calques, articles, doublons, titres, légendes) et par la relecture des passages touchés, non par une relecture phrase à phrase des 337 pages. Elle est faite par l'auteur de la traduction : **ce n'est pas une seconde relecture indépendante**.
