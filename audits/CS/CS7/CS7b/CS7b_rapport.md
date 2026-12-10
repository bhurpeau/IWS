# CS7b — Report des corrections scientifiques CS1–CS6 dans la version anglaise du volume I

**Statut :** validé (10 décembre 2026), avec les arbitrages de clôture A-CS-49 à A-CS-52 et le glossaire G-29 à G-53 ajusté. Commité sur `consolidation/cs` ; état de reproduction fixé par le tag local annoté `iws-volI-en-cs7b`, non publié.

**Limite maintenue :** la relecture sémantique a été faite par l'auteur de la traduction. Aucune seconde relecture indépendante n'a eu lieu, et CS7c, mené par le même traducteur, n'en tiendra pas lieu.

**Branche :** `consolidation/cs`, HEAD `2f094d0` (clôture de CS7a, tag local `iws-volI-en-cs7a`, non publié).

**Référence unique :** `iws-volI-fr-cs6`, soit :

- le commit documentaire `f8f3739` ;
- les sources françaises `461e28e`.

L'anglais de départ est `iws-volI-en-cs7a`.

**Fichiers modifiés :**

- les sources anglaises de `Volume_I/_EN_/` : 18 fichiers, 2 460 lignes ajoutées et 407 supprimées par rapport à `iws-volI-en-cs7a` ;
- `iws-unsrt-doi.bst`, ajouté ;
- `audits/CS/JOURNAL_EN.csv`, complété ;
- le dossier `audits/CS/CS7/CS7b/`, créé.

Aucune autre source n'est touchée.

## 1. Synthèse

1. **Changements du français.** Entre `iws-notations-v1.0` et `461e28e`, le français compte 1 060 modifications (« hunks ») :
   - 704 sont purement typographiques : espaces insécables, `~`, `\,`, blancs. L'anglais reste inchangé ;
   - 356 sont à traduire. Les 356 sont traités à la main, sur l'état définitif `461e28e` de chaque passage :
     - 326 sont traduits ;
     - 30 sont conservés après vérification : le changement français est sans objet en anglais (« Appendice » → « Annexe », espaces avant deux-points, accords).
2. **Journal français.** Les 259 entrées de `JOURNAL_FR.csv` ont toutes un statut (`CS7b_table_259.csv`, ordre CS1 → CS2 → CS3 → CS5 → CS4 → CS6) :

   | statut | entrées |
   |---|---|
   | intégré | 220 |
   | sans objet | 24 |
   | couvert par une intervention agrégée | 10 |
   | déjà couvert après vérification | 5 |
   | soumis à arbitrage | 0 |

   Les 27 entrées agrégées sont éclatées en 71 lignes élémentaires, soit 330 lignes dans le CSV (A-CS-51). La colonne `cle` (J<rang>, J<rang>.<n>) est une clé non ambiguë. Deux identifiants se répètent légitimement : CS2-C-E01 et CS2-K-E04 figurent seuls et dans une entrée agrégée, car une même intervention CS2 touche deux sites. Chacun des 356 hunks de traduction est rattaché à au moins une entrée.
3. **Seize labels nouveaux.** Les 16 labels (11 propositions, 4 sections, 1 équation) sont présents, traduits en entier et numérotés comme en français. La revue est dans `CS7b_revue_16_labels.md`.
4. **Conformité au français 461e28e.**
   - Les renvois, labels, citations, statuts et macros sont égaux fichier par fichier.
   - Les valeurs numériques sont égales, à la convention décimale près.
   - Les 541 labels sont présents avec des numéros imprimés identiques.
   - Les 13 DOI sont identiques, imprimés et cliquables.
5. **Compilation.** Deux compilations donnent un PDF identique : 335 pages, 0 erreur, 0 renvoi ni citation indéfinis, 0 avertissement LaTeX.
6. **Intégrité.** Restent inchangés :
   - le français, le registre, `notations`, `audits/G0` ;
   - les tags ;
   - IWS-Lean, dont seul le diff de `lakefile.toml` subsiste ;
   - IWS_2.

## 2. Méthode

### Repérage

Les modifications sont repérées par `scripts/cs7b_analyse.py`. Il aligne ligne à ligne, avec difflib, le français v1.0 et le français 461e28e.

La plage anglaise correspondante est localisée par l'alignement des squelettes du français v1.0 et de l'anglais CS7a, entre deux ancres.

Une modification est classée « typographie » lorsque le texte normalisé est identique : espaces insécables, `~`, `\,` et blancs confondus. Toutes les autres sont classées « traduction ».

Les fiches de travail sont dans `travail/`. Chaque fiche donne le français v1.0, le français 461e28e et l'anglais CS7a.

### Traduction

Chaque modification à traduire reçoit un bloc dans `traductions/<fichier>.txt` :

- `@@ id` suivi de la traduction ;
- `CONSERVE` lorsque l'anglais est gardé ;
- `PLAGE a-b` lorsque l'ordre des mots anglais déborde la plage localisée. C'est le cas de deux modifications seulement, J-200 et K-234, et l'écart est borné par une assertion.

### Application

`scripts/cs7b_appliquer.py` repart de l'anglais `iws-volI-en-cs7a` et applique les blocs de bas en haut. L'application est reproductible et idempotente.

### Rattachement au journal

`scripts/cs7b_journal.py` rattache les entrées du journal aux modifications :

- les `lignes_apres` de chaque entrée, relatives à son `commit_FR`, sont transportées dans 461e28e par alignement ;
- on y ajoute les lignes de 461e28e égales à une ligne significative de `texte_apres`.

`scripts/cs7b_table.py` attribue ensuite les statuts.

Conformément au §7, les segments mathématiques ne servent pas de preuve de couverture sémantique : le rattachement est fait sur le texte et les lignes.

## 3. Points scientifiques (§6)

### CS1

- **Annexe G.**
  - Les trois équivalences sont traduites et distinguées partout : équivalence ordinaire, équivalence ancrée à un préfixe, équivalence ancrée à toute coupe.
  - Les conditions de transport (identité `eq:annexe-G-identite-transport`) et de congruence sont traduites.
  - `prop:G-ancree-maximalite` est traduite avec sa démonstration complète.
- **Annexe B.** Les hypothèses corrigées sont traduites. Le témoin de non-vacuité est restreint (λ=0, γ₁=0, u_max=0).
- **Annexes H, I, J.**
  - Le point de bascule est défini par la non-constance locale.
  - La caractérisation est exacte sous continuité, avec la condition d'adhérence et le contre-exemple par tangence.
  - En I : inclusion (a) sous continuité au point ; accessibilité bilatérale nécessaire et suffisante ; témoins d'activité globale, locale et ponctuelle.
  - En J : intérieur relatif \(C^\circ\) ; égalité au niveau zéro si et seulement si chaque zéro est adhérent ; contre-exemple \(D_{\mathrm r}=\{y\leq0\}\) ; raccords en \(K_\kappa\) démontrés.
  - Les démonstrations corrigées sont traduites, pas seulement les énoncés.
- **Annexe L.**
  - La distinction infimum / minimum est conservée : un seuil de séparation n'est pas une séparatrice minimale.
  - L'infimum n'est atteint que sous les conditions indiquées.
  - Une profondeur nulle ne demande pas de séparatrice de complexité nulle.
- **Annexe K.** Statuts :
  - lemme K.1 OPEN : « Correspondence argument --- open proof obligation », avec le paragraphe *Status* ;
  - théorème K.2 PROP-COND ;
  - corollaire `cor:K-horloge-ontologie` découpé en volet (i) structurel (PROP) et volet (ii) conditionnel (PROP-COND, sous la conclusion de K.1 et (P5), non étendu à toute expérience) ;
  - `cor:K-invariance-frontiere` conditionnel, avec la portée topologique ;
  - L : volet (i) général (injection isométrique, surjectivité non établie) et volet (ii) conditionnel.

### CS2

- Les domaines de validité sont traduits, ainsi que la formulation par fenêtres de B, y compris le cas ν = 0.
- *interface cycle* et *periodic rest state* restent distincts.
- Aucune unicité du cycle R2 ni aucune sélection canonique n'est introduite : « neither uniqueness nor attractivity ».

### CS3

- Les 11 propositions et les témoins sont traduits avec leurs hypothèses exactes.
- La compression sans linéarité (`prop:H-compression-structurelle`) reste sous quatre conditions structurelles. Le texte précise qu'il s'agit d'une compression exacte, et rien sous extinction approchée.
- Annexe L : la pseudo-ultramétrique est posée sur les états, l'ultramétrique seulement sur le quotient.

### CS5

- Les quatre catégories restent séparées : résultats historiques, reproduction du protocole historique, recalculs sous le protocole P4, résultats non vérifiables.
- Les valeurs sont identiques au français. Le contrôle C4 vérifie les nombres fichier par fichier : g_F ≃ 0.0753 (P4) et 0.0763 (protocole historique), les deux valeurs de w, g_K = 0.03607 / 0.03608, l'écart quasi statique d'environ 1 %, 0.1285 et 0.12856.
- Aucune unicité ni monotonie n'est démontrée. Les expériences historiques ne sont pas le protocole P4.

### CS4

- Les corrections de portée et les articulations entre les Tomes sont traduites.
- θ suit A-CS-42. Dans la Partie III (l. 806), θ est la *intermediate phase*, « which these appendices also call the intermediate clock ». L'identité avec la trace θ du Tome II n'est pas établie.
- *intermediate clock* est conservé en H (l. 7, 56, 63), où le français dit toujours « horloge ».
- La jonction formelle entre les Tomes II et III reste ouverte.

### CS6

- La note de certification est traduite avec ses limites, ses références versionnées et la distinction entre certifications concrètes et abstraites.
- La nomenclature des statuts est traduite, y compris la définition de CTRL.
- La bibliographie utilise `iws-unsrt-doi.bst`, copié à l'identique. Les 13 DOI passent par `\doilink` → `\href`.
- Les renvois sont faits par labels. Les en-têtes courants sont corrigés : les `\markboth` et `\sectionmark` reprennent des titres courts anglais.
- Les conventions typographiques françaises ne sont pas transposées.

## 4. Traçabilité (§7)

- **`JOURNAL_EN.csv`.**
  - Les 590 lignes CS7a sont conservées octet pour octet (diff en ajout seul).
  - 377 lignes CS7b sont ajoutées :
    - 356 lignes, une par modification traduite ou conservée. Chacune donne la référence française 461e28e, la plage de l'anglais CS7a, l'anglais avant et après, et les entrées `JOURNAL_FR` rattachées. La plage anglaise est donnée dans `lignes_EN_reference`, relativement à `iws-volI-en-cs7a` ;
    - 16 lignes agrégées, une par fichier, pour les modifications typographiques ;
    - 1 ligne pour la ressource `.bst` ;
    - 4 lignes CS7b-SEM-01 à 04 pour les corrections sémantiques de K (A-CS-49, A-CS-50).
  - **Schéma (A-CS-52).** Deux colonnes sont ajoutées en fin de ligne : `revision_EN_reference` et `lignes_EN_reference`. Pour les 590 lignes CS7a, elles valent `e6d9c77` et la valeur historique de `lignes_EN_e6d9c77`, qui reste intacte. Pour les lignes CS7b, `lignes_EN_e6d9c77` est vide ; la plage se rapporte à `iws-volI-en-cs7a`, ou à l'arbre CS7b pour les lignes SEM. Le contenu des 590 lignes CS7a est vérifié identique, colonne par colonne.
- **`CS7b_table_259.csv`.** 330 lignes, clé `cle`. Pour chacune des 259 entrées, elle donne :
  - son rang dans le journal et sa phase ;
  - les lignes 461e28e ;
  - les modifications de traduction et de typographie rattachées ;
  - le taux de texte retrouvé ;
  - le statut et sa justification.
- **Dix entrées « couvertes par une intervention agrégée ».** Leur `texte_apres` a été remplacé par une phase ultérieure ; l'état définitif est traduit dans la modification indiquée :

  | entrée | modification |
  |---|---|
  | CS1-L1-E14 | G-855 |
  | CS1-L2-E10 | T-23 |
  | CS1-L2-E11 | T-40 |
  | CS1-L6-E04 | L-518 |
  | CS1-L6-E06 | PI-36 |
  | CS1-L6-E09 | T-28 |
  | CS2-E-E12 | E-1251 |
  | CS2-E-E16 | E-1385 |
  | CS2-T-E01 | T-23 |
  | CS3-HK-E07 | PIII-726 |

- **Les 24 « sans objet ».**
  - 20 entrées de typographie française (espaces insécables) ;
  - 4 entrées du registre `notations/registry.yaml`, hors sources anglaises : CS6-REG-01 à 03 et CS1-L1-E13.
- **Les 5 « déjà couvert ».** Ce sont les entrées « Appendice → Annexe » de H à L. L'anglais garde *Appendix* (G-15) et ne contient aucune occurrence de *Annex*.

## 5. Contrôles de sortie (§8)

Le script est `scripts/ctrl_cs7b.py` ; sa sortie complète est dans `sorties/ctrl_cs7b.txt`.

| contrôle | résultat |
|---|---|
| C1 couverture | 259 entrées avec statut. Les 356 modifications de traduction sont rattachées au journal français et au journal anglais. Les 590 lignes CS7a sont conservées. |
| C2 squelettes | Entre le français 461e28e et l'anglais, 33 blocs non concordants (référence CS7a : 27). Il y a 9 blocs nouveaux et 3 disparus ; tous sont légitimes, voir ci-dessous. |
| C3 renvois | `\ref`, `\eqref`, `\cite`, `\label`, `\resultstep`, `\resultheading` : 0 écart. |
| C4 valeurs | Un seul fichier en écart, `IWS_PART_II.tex`, dont les tableaux français écrivent la virgule décimale nue (`24,8`). Une fois `,` ramenée à `.`, les valeurs sont identiques. Le reste ne vient que des couples `(0,0)` et `(0,1)`. |
| C5 statuts | 0 écart, après OUVERT→OPEN et CHOIX→CHOICE. |
| C6 macros | 0 écart ; `iws-notations.sty` est identique à 461e28e. |
| C7 intégrité | Aucune modification hors de `_EN_` ; les 5 tags sont inchangés. |

**Blocs C2 nouveaux, tous légitimes :**

- D, E, G : trois blocs « ordre » et le bloc D « math » ne viennent que du reflux de lignes dans une traduction. Les deux blocs D « nouveau » et « disparu » sont le même passage de la planche de synthèse, dont le français dit maintenant « signature spectrale de Hopf ».
- F l. 574 : `d'ordre~\(4\)` devient *fourth-order*.
- F l. 589 : l'intervalle \([1{,}02\,g_K;0{,}16]\) devient \([1.02\,g_K,0.16]\), selon la convention décimale.
- H l. 466 : le texte en mode mathématique est traduit (« en » → *at*).
- H l. 598 : `suppose~:` est fusionné dans la ligne précédente (*Assume:*).
- L l. 4 : le français a joint deux lignes, l'anglais les garde séparées.

**Blocs C2 disparus :** K (insertion historique supprimée, voir K-246) et D (même passage que ci-dessus).

**Labels et numéros.** Les 541 labels sont présents dans les deux langues, sans manquant ni label en trop, et leurs numéros imprimés sont identiques. Les différences de pagination ne sont pas des divergences.

**Obligations ouvertes.** Elles sont reportées comme en français, sans en résoudre aucune :

- K.1 ;
- l'identification canonique des états ;
- les obligations d'instanciation de H, I et J ;
- la jonction entre les Tomes II et III ;
- les questions ouvertes de E et F.

**Relecture sémantique.**

- Chaque bloc a été traduit phrase par phrase sur le français 461e28e.
- Les points du §6 ont été vérifiés un à un dans l'anglais final : énoncés, hypothèses, statuts et valeurs.
- Corrections de clôture de K, journalisées comme corrections sémantiques :
  - A-CS-49 : titre du corollaire *Detectable as a clock, ontologically undecidable*. La même expression française est rendue de même dans la table et dans le registre de statut ; *active clock* reste dans le registre, comme en français. Le corps du corollaire situe l'indécidabilité dans le cadre observationnel déclaré (volet (ii), conditionnel, non étendu à toute expérience) ; les volets PROP et PROP-COND sont inchangés ;
  - A-CS-50 : conclusion de K, *is not observable as soon as the two presentations produce the same executions*, conditions et portée inchangées.
- Les contrôles et les compilations sont rejoués après ces corrections.
- **Limite :** la relecture a été faite par l'auteur de la traduction. Aucune seconde relecture indépendante n'a eu lieu.

## 6. Compilation et empreintes

Commande :

```bash
sh audits/CS/CS7/CS7b/scripts/compilation_cs7b.sh REPERTOIRE_TEMPORAIRE
```

Paramètres : `SOURCE_DATE_EPOCH` du commit `ae032a1`, `FORCE_SOURCE_DATE=1`.

| objet | résultat |
|---|---|
| EN, compilations 1 et 2 | 335 pages ; 0 erreur ; 0 indéfini ; 0 avertissement LaTeX ; 5 overfull ; 12 underfull. **PDF identiques**, sha256 `a62d17459cc5e4b001ba3124ca176156e71ef10d820b37927b18c54d27545494` |
| FR 461e28e | 337 pages ; sha256 `5dbeff5470f4de594088e24a165c301b7184dfe26e80c4301abc157cb7387efd`, identique à `CS6/reference_CS7/MANIFESTE_FR.txt` |
| Sources EN (`.tex`, `.bib`, `.bst`, `.sty`, liste triée) | sha256 `5ebac0e97396f098d9af7a16a88437d1f2fb443e55e71d9cda682553b2adbb63` |
| `JOURNAL_EN.csv` | sha256 `7443b02e743cd5a6139f8bf3de8b8340ce57bdf74043f99d5bdff95d83908f01` |
| `CS7b_table_259.csv` | sha256 `fc63b37003d3a88a6eab1ea31b7d52c4613c698378ec3f3b2607a049bf888e31` |

Les 5 overfull relèvent de la mise en page (CS7c) :

- planche D ;
- tableau D l. 1902 ;
- en-tête courant K.6, trop long de 17 pt ;
- deux en-têtes de colonne de `TABLE_ENONCES`, trop longs de 4 pt.

CS7a en comptait 6.

## 7. Anomalies

| id | objet | nature | traitement proposé |
|---|---|---|---|
| AN-CS7b-01 | Titre de `cor:K-horloge-ontologie`. L'anglais historique dit « Detectable as an active clock, ontologically underdetermined » ; le français dit « Détectable comme horloge, indécidable comme ontologie ». Le français n'a pas changé : il n'y a pas de modification CS7b. | terminologie (A-CS-47) | **Résolu (A-CS-49)** : *Detectable as a clock, ontologically undecidable*. |
| AN-CS7b-02 | Conclusion de K (l. 546) : « is underdetermined by observation » pour « n'est pas observable » (DH-09, AN-CS7-04). Le français n'a pas changé. | nuance (A-CS-47) | **Résolu (A-CS-50)** : *is not observable as soon as…* |
| AN-CS7b-03 | K-246 n'était pas une modification nette. La phrase historique anglaise (3 lignes) a été supprimée, comme en français, où elle est remplacée par le volet (ii). Vérifié à la main. | traçabilité | aucun |
| AN-CS7b-04 | *separation depth* reste dans les lignes retouchées L l. 10 et 657, où le français dit « séparabilité ». | terminologie | Harmonisation G-09 en CS7c (§3). |
| AN-CS7b-05 | Les entrées agrégées sont éclatées avec leurs modifications communes. L'attribution fine de chaque modification à chaque entrée élémentaire n'est pas faite. | traçabilité | **Résolu (A-CS-51)** : granularité validée, pas de décomposition artificielle ; clé `cle`. |
| AN-CS7b-06 | Collision des codes de fichier, Partie I et Annexe I sur `CS7b-I-386`. Corrigée avant livraison : les Parties portent désormais les codes PI, PII et PIII. Les sorties sont régénérées et l'anglais vérifié identique. | outillage | aucun |
| AN-CS7b-07 | En-tête courant K.6 trop long de 17 pt. `3\,\%` est conservé en mode mathématique. | mise en page | CS7c |

| AN-CS7b-08 | Titre de section K.6 *Detection of plasticity and underdetermination of its support* pour « indécidabilité de son support » ; K l. 239 *leaves underdetermined*. Hors du champ de A-CS-49 et A-CS-50. | terminologie (A-CS-47) | CS7c, sous arbitrage. |

**Aucune anomalie scientifique nouvelle n'a été relevée dans le français 461e28e pendant la traduction.**

Les réserves que le français formule lui-même sont traduites telles quelles, par exemple : (P4) « paraît supposer une partie de l'identité ».

## 8. Livrables

Tous les livrables sont dans `audits/CS/CS7/CS7b/`, sauf le journal :

- `CS7b_rapport.md` ;
- `CS7b_table_259.csv` ;
- `CS7b_revue_16_labels.md` ;
- `CS7b_glossaire.md` : G-29 à G-53, validés avec ajustements ;
- `audits/CS/JOURNAL_EN.csv` ;
- `sorties/` : `cs7b_hunks.csv`, `cs7b_journal_hunks.csv`, `cs7b_ecarts_squelettes.csv`, `ctrl_cs7b.txt` ;
- `scripts/` : `cs7b_analyse.py`, `cs7b_appliquer.py`, `cs7b_journal.py`, `cs7b_table.py`, `cs7b_journal_en.py`, `ctrl_cs7b.py`, `compilation_cs7b.sh` ;
- `traductions/` et `travail/`.

Reproduction, depuis la racine du dépôt, dans l'ordre :

```bash
python3 -I audits/CS/CS7/CS7b/scripts/cs7b_analyse.py
python3 -I audits/CS/CS7/CS7b/scripts/cs7b_appliquer.py
python3 -I audits/CS/CS7/CS7b/scripts/cs7b_journal.py
python3 -I audits/CS/CS7/CS7b/scripts/cs7b_table.py
python3 -I audits/CS/CS7/CS7b/scripts/cs7b_journal_en.py
python3 -I audits/CS/CS7/CS7b/scripts/ctrl_cs7b.py audits/CS/CS7/CS7b/sorties/cs7b_ecarts_squelettes.csv
sh audits/CS/CS7/CS7b/scripts/compilation_cs7b.sh REPERTOIRE_TEMPORAIRE
```

## 9. Prochain objectif

CS7c : consolidation linguistique, terminologique et éditoriale de l'anglais (glossaire G-01 à G-53, figures, planches et couverture, typographie, manifeste anglais), avec AN-CS7b-04, 07 et 08.
