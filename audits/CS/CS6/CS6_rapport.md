# CS6 — Consolidation éditoriale du volume I (français)

**Statut : validé (« Validation de CS6, stabilisation française et ouverture de CS7.0 ») ; arbitrages A-CS-36 à A-CS-41 appliqués (§ 11). Les §§ 1 à 10 décrivent l'état soumis ; le § 11 décrit la clôture et prévaut en cas d'écart.**

- Base : `ae032a1` (fin de CS4 ; `Volume_I` identique au commit CS4 `90c20bf`).
- Branche : `consolidation/cs`.
- Dépôts externes inchangés :
  - iws-lean `19ce946`, avec le seul diff local de `lakefile.toml` préservé ;
  - IWS_1 `4240233`, IWS_2 `a39c2d2` et IWS_minimality_package `b1a9738`, sans modification.

CS6 est une consolidation éditoriale, non une campagne scientifique :

- aucun énoncé, hypothèse, conclusion, statut ou valeur numérique n'est modifié ;
- `TABLE_ENONCES.tex` est inchangée à l'octet ;
- aucune obligation ouverte n'est résolue ;
- aucune simulation n'est lancée et aucune figure n'est régénérée ;
- ni Lean, ni G0, ni la version anglaise, ni `main` ne sont touchés.

## 1. Bilan

| Sous-chantier | Réalisation | Contrôle |
|---|---|---|
| CS6.1 terminologie | 41 « Appendice » → « Annexe » (A-CS-34), accords compris ; espaces insécables `Tome~X`, `Annexe~X` | C1, C2 |
| CS6.2 certification | note générale de certification (A-CS-08) dans « Statut du document » ; 4 entrées bibliographiques | C1, compilation |
| CS6.3 numérotation | correspondance de 541 labels sur 7 états compilés ; numéros codés en dur et renvois typés | `correspondance_cs6.py` |
| CS6.4 typographie | 1 161 espaces insécables avant « : ; ! ? » ; en-têtes courants de 4 chapitres non numérotés | C2, compilation |
| CS6.5 notations et reproductibilité | registre conforme ; environnement Python explicite ; commandes documentées | C6, `REPRODUCTION.md` |
| CS6.6 stabilisation | journal consolidé (253 lignes) ; compilation reproductible avec empreintes ; dossier de référence CS7 | C1, `MANIFESTE_FR.txt` |

Différentiel `ae032a1` → CS6 : 17 fichiers, +1 233 / −1 173 lignes. `ctrl_cs6.py` le classe ainsi :

- 667 blocs purement typographiques : texte identique après normalisation des espaces ;
- 33 blocs terminologiques : identiques après l'identification Appendice/Annexe et ses accords ;
- 6 blocs de fond :
  - la note de certification ;
  - la bibliographie ;
  - les 4 en-têtes courants.

## 2. CS6.1 — Terminologie

### Appendice → Annexe

Le remplacement « Appendice » → « Annexe » est fait par `scripts/cs6_terminologie.py`, qui est idempotent.

- **Liste explicite (12 occurrences) :** ces cas exigent un accord, car « annexe » est féminin. Par exemple :
  - « Dans toute l'annexe » ;
  - « de la présente annexe » ;
  - « l'Annexe~H : celle-ci traitait ».
- **Règle `l'Appendice~X` → `l'Annexe~X` (29 occurrences).**

Résultat : 0 occurrence de « appendice » subsiste dans le français. Les labels et renvois sont inchangés : aucun label ne contenait le mot.

### Espaces insécables

Les formes « Tome X », « Tomes X et Y » et « Annexe(s) X » reçoivent une espace insécable. Le préambule de `main.tex` et la table sont exclus.

### Autres termes

- **Tomes et chapitres :** l'usage est homogène (« Tome », « chapitre », « section », « Annexe »).
- **« le mouvement du livre » (`main.tex`, conclusion générale) :** l'expression désigne l'ouvrage entier. Elle est conservée, car elle est d'ordre stylistique.
- **Vocabulaire des chantiers CS1 à CS5** (statuts, « obligation ouverte », « témoin », « horloge/phase intermédiaire » selon A-CS-33) :
  - le contrôle C5 vérifie que les 260 clés de formulation des journaux antérieurs gardent, après normalisation, le même nombre d'occurrences ;
  - aucune formulation retenue n'a été altérée.

## 3. CS6.2 — Certification et bibliographie

### Note de certification

La note générale de certification est un `\paragraph{Note de certification.}` placé dans « Statut du document ». Elle indique :

- **Le dépôt et les versions :**
  - IWS-Lean, avec le commit documentaire `19ce946` comme référence ;
  - Lean et mathlib `v4.36.0` ;
  - LeanForControl épinglé à `21cb162`.
- **Les périmètres, chacun identifié par son tag de certification :**
  - A, B, C, D : systèmes concrets ;
  - E : interfaces réduites R1 et R2 ;
  - G : cadre abstrait puis instance scalaire ;
  - H–K et L : couches abstraites sous hypothèses déclarées.
- **Le cas de l'Annexe A :** son tag (`annex-a-certified-v4.33.1`) a été obtenu sous `v4.33.1`, ré-audité sous `v4.36.0`, et n'est pas publié. Voir l'anomalie AN-CS6-1.
- **L'Annexe F :** aucune certification.
- **Les axiomes :** `propext`, `Classical.choice` et `Quot.sound` seulement.
- **Les limites :**
  - une certification porte sur les énoncés formels et leurs hypothèses ;
  - une certification abstraite ne vérifie pas le modèle canonique ;
  - les correspondances ont été établies sur des états antérieurs du manuscrit ;
  - les résultats numériques (`[PROP-NUM]`, `[NUM]`, `[CTRL]`), les interprétations et les obligations ouvertes ne sont pas certifiés ;
  - la table des énoncés ne porte aucune indication de certification ;
  - l'achèvement des programmes de certification ne vaut pas démonstration de tout le manuscrit.

Aucune colonne Lean n'est ajoutée. Les renvois ciblés par annexe ou par énoncé ne sont pas insérés : ils supposeraient une correspondance par énoncé, établie sur l'état actuel. Voir AN-CS6-2.

### Bibliographie

Quatre entrées sont ajoutées.

| Clé | Contenu | Vérification |
|---|---|---|
| `demoura2021lean4` | de Moura & Ullrich, CADE-28, LNCS 12699, p. 625–635 | DOI 10.1007/978-3-030-79876-5_37 résolu, métadonnées Crossref conformes |
| `mathlib2020` | The mathlib Community, CPP 2020, p. 367–381 | DOI 10.1145/3372885.3373824 résolu, métadonnées Crossref conformes |
| `leanforcontrol` | dépôt GitHub, commit `21cb162` | URL et commit lus dans le manifeste de IWS-Lean |
| `iwslean` | dépôt GitHub, commit `19ce946`, tags `annex-*-certified-*` | URL distante de IWS-Lean |

- Les 11 DOI préexistants ont tous été résolus, et leurs métadonnées Crossref concordent.
- Le style `unsrt` n'imprime ni `doi` ni `url`. Les deux entrées `@misc` portent donc l'URL dans `howpublished`.
- Les deux DOI des entrées `@inproceedings` ne sont pas imprimés, comme ceux des entrées préexistantes. Ce comportement est inchangé.

## 4. CS6.3 — Références et numérotation

### Correspondance

`CS6_correspondance_numeros.csv` donne une ligne par label, avec son numéro dans 7 états compilés par la même chaîne :

- pré-CS `e6d9c77` ;
- fin de CS1 `67b69bf` ;
- fin de CS2 `f197838` ;
- fin de CS3 `96cbbaf` ;
- fin de CS5 `f362582` ;
- fin de CS4 `ae032a1` ;
- état CS6.

Chaque numéro est lu dans le `.aux` de la compilation : aucun décalage n'est supposé. Le type de chaque label est déduit de son ancre hyperref : énoncé, équation, figure ou structure.

Résultats :

- 541 labels : 482 inchangés, 43 renumérotés et 16 nouveaux. 15 apparaissent en CS3 (énoncés et sections de E, D, H…) et 1 en CS1.
- Les 43 renumérotations datent de CS1 (10) et de CS3 (33). **CS6 ne renumérote rien** : les numéros CS6 et CS4 coïncident pour tous les labels.
- 7 énoncés ont changé de numéro depuis l'état pré-CS :

| Label | Numéro pré-CS | Numéro actuel |
|---|---|---|
| `def:D-appropriation` | D.3 | D.4 |
| `prop:E-trace-moyenne-R2` | E.2 | E.5 |
| `prop:G-c-independance-quotient` | G.3 | G.4 |
| `prop:G-monotonie-observabilite` | G.4 | G.5 |
| `cor:H-localisation-bascules` | H.5 | H.6 |
| `prop:H-extinction-approchee` | H.6 | H.7 |
| `cor:L-invariance-rebapteme` | L.5 | L.6 |

Les rapports Lean et G0 historiques qui citent un numéro se lisent avec cette table. Ils ne sont pas modifiés.

### Ambiguïté de la forme X.n

Dans les annexes, sections, énoncés et équations partagent la forme X.n. Dans l'état final, 88 numéros désignent à la fois des objets de types différents : par exemple, A.1 est à la fois la section `annexe-existence-objet` et la proposition `prop:A-existence-unicite-locale`. La liste complète figure dans `sorties/correspondance_cs6_sortie.txt`.

Un numéro codé en dur est donc ambigu par construction. Le volume en contient 9, tous dans `TABLE_ENONCES.tex` :

- « Ann. A.1--A.2 » ;
- « Ann. B.1 » ;
- « Ann. A.3--A.4 » ;
- « Ann. D.1 », « Ann. D.2 », « Ann. D.4 » ;
- « Ann. H.4 ».

Chacun désigne, dans l'état actuel, l'énoncé correspondant à la ligne de la table. Par exemple, D.4 est `def:D-appropriation` et H.4 est `cor:H-compression-sous-critique`. Ils sont donc exacts. La table n'est pas modifiée ; leur remplacement par `\ref` est proposé en AN-CS6-3.

### Renvois typés

Sur les 318 renvois `\ref` ou `\eqref` du français, un seul est introduit par un mot dont le type diffère de celui de la cible :

- J, l. 198 : « la définition \eqref{eq:annexe-J-K} » désigne l'équation qui définit K. Ce n'est pas une erreur.

97 renvois ne sont précédés d'aucun mot de type, notamment dans les listes de dépendances et les tables.

## 5. CS6.4 — Typographie, figures, tableaux

### Ponctuation haute

Le volume charge le français par `\babelprovide` et neutralise les raccourcis de babel. Une espace saisie avant « : » est donc sécable, et le signe pouvait être rejeté en début de ligne : 32 cas dans le PDF de clôture de CS4.

`scripts/cs6_ponctuation.py` remplace cette espace par `~`, en mode texte seulement. Il exclut :

- les modes mathématiques et `verbatim` ;
- les commentaires ;
- le préambule ;
- la table.

Le script a posé 1 161 espaces insécables. Il reste 4 lignes du PDF qui commencent par « ? » : ce sont des `\overset{?}{=}` dans des formules, ce qui est correct.

La comparaison mot à mot du texte des PDF, avant et après, montre 15 blocs différents. Tous sont des déplacements de mise en page : rejet d'un « ; », coupure, flottant de tableau, ordre d'extraction d'une formule. Aucun mot n'est ajouté ni retiré.

### En-têtes courants

Avant CS6, les chapitres non numérotés héritaient de l'en-tête précédent :

- « Statut du document » affichait « TABLE DES MATIÈRES » ;
- la « Conclusion générale » affichait « CHAPITRE 38 ».

Un `\markboth` a été ajouté à « Avant-propos », « Positionnement bibliographique », « Statut du document » et « Conclusion générale ». Les en-têtes ont été vérifiés sur le PDF.

### Bilan de compilation

| Indicateur | État CS6 |
|---|---|
| Pages | 337 |
| Erreurs | 0 |
| Références indéfinies | 0 |
| Overfull | 0 |
| Underfull | 15 (14 en CS4 ; 1 nouveau, badness 4492, paragraphe contenant « une habituation scalaire », sans débordement) |
| Avertissements bibtex | 0 |
| Avertissement `tcolorbox` « nobreak failed » | 1, déjà présent en CS4 |

Les underfull ne sont pas poursuivis.

### Figures et tableaux

- Les figures (`fig/`) sont inchangées et n'ont pas été régénérées.
- Les légendes et les distinctions de protocole de CS5 sont intactes : contrôle C5, clés CS5.
- La table des matières a été relue : 10 pages, numérotation continue.

## 6. CS6.5 — Notations et reproductibilité

### Registre et macros

- `check_notations` et `check_macros_latex` sont conformes.
- `render_registry --check` est conforme : 307 objets, 16 macros, 20 motifs.
- La copie `Volume_I/iws-notations.sty` est inchangée.
- Les archives G0 sont inchangées : contrôle C0.

### Anomalie résiduelle de CS4

Le registre décrit toujours g_K par la forme `g_K=…=0{,}03608` (objet `I.R2.EVENT_THRESHOLD`) :

- `registry.yaml` l. 10979 ;
- `canonical.yaml` ;
- `NOTATIONS.md`.

Le manuscrit retient désormais 0,03607 (A-CS-32). Ce registre est un livrable G0, régénéré par `render_registry`. Sa mise à jour toucherait le référentiel G0 et ses contrôles. Elle n'est donc pas faite et elle est soumise à arbitrage (AN-CS6-4). La valeur n'intervient dans aucune macro.

### Environnement Python

- `audits/CS/requirements-cs.txt` renvoie à `notations/requirements-g0.txt` (PyYAML 6.0.2 épinglé). La résolution a été vérifiée avec `pip --dry-run`.
- Les scripts CS n'utilisent que la bibliothèque standard. PyYAML n'est requis que par les outils de notations et par la suite G0, appelés par `.venv-g0/bin/python`.
- `python-yq` n'est une dépendance d'aucun outil.
- Le `python3` du système n'a pas PyYAML. L'environnement `.venv-g0` est donc une condition des contrôles, et `REPRODUCTION.md` le dit.

### Reproduction

`REPRODUCTION.md` contient :

- la création de l'environnement ;
- les commandes de compilation et de contrôle, à exécuter séquentiellement : la suite G0 réécrit puis restaure des fichiers de `audits/G0` ;
- la distinction entre conformité actuelle et reproductibilité historique.

Les 6 états historiques ont été recompilés sans erreur : 309, 312, 319, 330, 332 et 334 pages.

## 7. CS6.6 — Stabilisation française

### Journal

`JOURNAL_FR.csv` compte 253 lignes :

| Chantier | Lignes |
|---|---|
| CS1 | 55 |
| CS2 | 94 |
| CS3 | 34 |
| CS5 | 25 |
| CS4 | 18 |
| CS6 | 27 |

- Les lignes antérieures sont conservées à l'identique, ce que vérifie `ctrl_cs4`.
- Les lignes CS6 suivent la méthode des chantiers précédents :
  - une ligne par modification de fond ;
  - une ligne agrégée par fichier pour la typographie, avec `etat_EN` « sans objet » ;
  - une ligne agrégée par fichier pour la terminologie, avec `etat_EN` « à faire » : le choix entre « Appendix » et « Annex » relève de CS7.
- Traçabilité vérifiée par C1 :
  - tout fichier français modifié depuis l'état pré-CS `e6d9c77` a des lignes ;
  - chaque `commit_FR` désigne le commit de son chantier.
- La forme des `commit_FR` est hétérogène : hachages complets pour CS1 à CS3, courts pour CS5 et CS4. Elle est conservée telle quelle pour ne perdre aucune référence historique.

### Compilation de contrôle

La compilation de contrôle est reproductible (`SOURCE_DATE_EPOCH` = date de `ae032a1`, `FORCE_SOURCE_DATE=1`). Deux exécutions donnent la même empreinte.

PDF sha256 : `6c657309fe7317124361624cd3e8aa5303831e9fcc3585430069164ee2eca665`

Les empreintes des 30 fichiers suivis de `Volume_I/` hors `_EN_` figurent dans `reference_CS7/MANIFESTE_FR.txt`.

### Dossier de référence CS7

`reference_CS7/` contient le manifeste et un `LISEZMOI.md`.

**Tag proposé, non créé :** `iws-volI-fr-cs6`, sur le commit CS6 après validation. Le manifeste devra alors être régénéré pour y inscrire le HEAD. Les empreintes ne changent pas si `Volume_I/` est commité tel quel.

## 8. Contrôles

`ctrl_cs6.py` est conforme (sortie : `sorties/ctrl_cs6_sortie.txt`).

| Contrôle | Résultat |
|---|---|
| C0 | Seuls le français hors table, la bibliographie, le journal, `requirements-cs.txt` et `CS6/` changent ; exclusions inchangées ; dépôts externes à leurs commits |
| C1 | Différentiel entièrement classé ; journal à jour ; traçabilité depuis CS1 |
| C2 | 0 « appendice » ; 0 espace sécable avant la ponctuation haute ; 4 en-têtes |
| C3 | 541 labels identiques à la base ; aucun renvoi non résolu |
| C4 | Multisets des nombres décimaux identiques dans les 17 fichiers |
| C5 | 260 clés antérieures conservées |
| C6 | Notations conformes |
| C7 | `ctrl_cs4` (inchangé) : code 1. Ses 17 écarts sont tous classés comme induits par CS6 ; aucun autre écart |

Les 17 écarts de C7 se répartissent ainsi :

- fichiers modifiés hors du périmètre CS4 ;
- `Volume_I` différent du commit CS4 ;
- 1 clé et 9 corrections CS4 décalées par une espace insécable, retrouvées exactement après normalisation ;
- lignes CS6 ajoutées au journal, avec les lignes antérieures identiques à `f362582` et `ae032a1` ;
- 1 clé CS2 (`CS2-E-E02`) décalée par une espace insécable, retrouvée après normalisation.

Les contrôles antérieurs ne sont pas modifiés.

## 9. Anomalies soumises à arbitrage

| N° | Objet | Proposition |
|---|---|---|
| AN-CS6-1 | La note cite le tag `annex-a-certified-v4.33.1`, qui n'existe que localement (non publié sur le dépôt distant). | Le publier dans IWS-Lean, hors CS6, ou citer pour A la ré-certification sous `v4.36.0` sans tag. Formulation actuelle : « ce tag n'est pas publié ». |
| AN-CS6-2 | Renvois Lean ciblés par annexe ou par énoncé (A-CS-08) non insérés. | Les insérer en CS7 ou dans un chantier dédié, à partir d'une correspondance énoncé par énoncé établie sur l'état actuel (cf. les 7 renumérotations du § 4). |
| AN-CS6-3 | 9 numéros codés en dur dans `TABLE_ENONCES.tex`, exacts mais ambigus (forme X.n partagée). | Autoriser leur remplacement par `\ref`, en modifiant la table. |
| AN-CS6-4 | Registre G0 : g_K = 0,03608 (`I.R2.EVENT_THRESHOLD`). | Autoriser la mise à jour du registre (`registry.yaml`, puis régénération par `render_registry`) avec une entrée de décision, ou la consigner comme valeur historique. |
| AN-CS6-5 | Le README de IWS-Lean (§ 7.3) cite g_K = 0,03608 et g_F = 0,0763. | Hors périmètre (Lean non modifié) ; à signaler lors de la prochaine révision documentaire de IWS-Lean. |
| AN-CS6-6 | Les DOI des entrées `@inproceedings` ne sont pas imprimés par `unsrt`. | Conserver le style, ou passer à `unsrtnat` ou `plainnat`, ce qui modifierait la présentation de toute la bibliographie. |

## 10. Fichiers

**Modifiés :**

- `Volume_I/` : 12 annexes, 3 tomes, `main.tex` et la bibliographie (17 fichiers ; table inchangée) ;
- `audits/CS/JOURNAL_FR.csv`.

**Créés :**

- `audits/CS/requirements-cs.txt` ;
- `audits/CS/CS6/` :
  - `CS6_rapport.md` ;
  - `CS6_correspondance_numeros.csv` ;
  - `REPRODUCTION.md` ;
  - `reference_CS7/` (`MANIFESTE_FR.txt`, `LISEZMOI.md`) ;
  - `sorties/` ;
  - `scripts/` (`cs6_terminologie.py`, `cs6_ponctuation.py`, `correspondance_cs6.py`, `journal_cs6.py`, `ctrl_cs6.py`, `manifeste_cs6.sh`).

**Après validation :**

1. commit CS6 ;
2. `CIBLE` renseigné dans `journal_cs6.py` et `commit_FR` mis à jour (commit documentaire) ;
3. régénération du manifeste ;
4. tag `iws-volI-fr-cs6` si autorisé ;
5. ouverture de CS7.

## 11. Clôture de CS6

### 11.1 Arbitrages appliqués

| Arbitrage | Application | Vérification |
|---|---|---|
| A-CS-36 — certification de A | Le tag historique local n'est ni publié ni cité comme identifiant. La note désigne la certification de A par le commit `e1dcb10` (Lean et mathlib `v4.33.1`), qui est publié sur `origin/main` d'IWS-Lean. Elle mentionne le tag historique conservé localement et le ré-audit sous `v4.36.0`, avec le même résultat. Les autres périmètres restent identifiés par leurs tags publiés. | `git branch -r --contains e1dcb10` : `origin/main` ; `git ls-remote --tags` : 8 tags de certification publiés, sans celui de A |
| A-CS-37 — renvois Lean | La note indique que le volume ne renvoie pas énoncé par énoncé à la formalisation. Elle oriente vers les dossiers de certification et les tables de correspondance d'IWS-Lean, ainsi que vers `CS6_correspondance_numeros.csv`, qui relie leurs numéros aux numéros actuels. | Aucune nouvelle campagne de correspondance |
| A-CS-38 — table | Les 9 numéros codés en dur sont remplacés par 7 renvois typés : `Prop.~\ref{…}`, `Déf.~\ref{def:D-appropriation}` et `Cor.~\ref{cor:H-compression-sous-critique}`. Les numéros imprimés sont inchangés (A.1–A.2, B.1, A.3–A.4, D.1, D.2, D.4, H.4) et désignent les mêmes énoncés qu'avant. Contenu, statuts et autres lignes de la table sont inchangés. | `ctrl_cs6` C2 (différentiel limité aux 7 renvois) ; PDF relu |
| A-CS-39 — registre | `I.R2.EVENT_THRESHOLD` porte désormais la forme canonique symbolique `g_K=\frac{\Theta\kappa_3\lambda_\chi}{\kappa_\chi\sqrt2w}`. Les valeurs 0,03607 (P4, retenue, A-CS-32) et 0,03608 (historique) sont documentées dans `remarques`, avec une révision `CS6`. `canonical.yaml` et `NOTATIONS.md` sont régénérés par `render_registry.py`. Les archives G0 et les macros ne sont pas modifiées. | `ctrl_cs6` C6 : un seul objet modifié (3 champs) ; 2 lignes par fichier généré ; `render_registry --check` et `check_notations` conformes |
| A-CS-40 — README Lean | IWS-Lean n'est pas modifié. La mise à jour documentaire future (g_K = 0,03607 au lieu de 0,03608 ; g_F en l'état) est consignée au § 11.4. | C0 : iws-lean `19ce946`, seul `lakefile.toml` modifié |
| A-CS-41 — DOI | Le style local `Volume_I/iws-unsrt-doi.bst` est `unsrt.bst` (TeX Live 2026), renommé conformément à sa notice. Seules différences : le champ `doi` est déclaré et imprimé en fin d'entrée par `\doilink`, un lien `https://doi.org/` défini par `\providecommand` dans le préambule bibliographique. La base `.bib` n'est pas modifiée par A-CS-41, et rien n'est dupliqué en `note`. | `ctrl_cs6` C8 : 13 DOI, 13 liens `doi.org` identiques dans le PDF ; rendu relu (« doi:… » en fin d'entrée) |

Constat complémentaire de A-CS-38 : la colonne « Dépendances principales » des lignes d'annexes contient 43 numéros nus (A.1, G.1–G.2, L.4…). L'analyse CS6.3 initiale ne les avait pas relevés, parce qu'aucun mot ne les introduit. `correspondance_cs6.py` les recense désormais : chacun désigne exactement un énoncé, qui est la dépendance attendue de la ligne. Ils ne sont pas couverts par A-CS-38 et n'ont donc pas été modifiés (anomalie AN-CS6-7).

### 11.2 Reproductibilité (§ 3 de la validation)

`REPRODUCTION.md` distingue désormais les deux interpréteurs :

- **contrôles CS :** `python3` du système, CPython 3.15.2, sans PyYAML ;
- **outils notationnels et suite G0 :** `.venv-g0`, CPython 3.15.2 (`/opt/homebrew/opt/python@3.15`), pip 26.2.2, PyYAML 6.0.2 en implémentation Python pure.

La compatibilité de PyYAML 6.0.2 avec un autre interpréteur n'est pas supposée.

Reconstruction dans un environnement temporaire propre :

- `pip install -r audits/CS/requirements-cs.txt` installe PyYAML 6.0.2 seul (`pip freeze` identique) ;
- `check_notations` est conforme ;
- `render_registry --check` régénère à l'identique.

Les scripts historiques ne sont pas modifiés, et les contrôles ont été exécutés séquentiellement.

### 11.3 Contrôles de clôture

`ctrl_cs6.py --pdf …` est conforme (`sorties/ctrl_cs6_sortie.txt`).

| Contrôle | Résultat |
|---|---|
| C0 | Fichiers modifiés tous déclarés ; exclusions inchangées ; dépôts externes à leurs commits |
| C1 | Différentiel classé : 667 blocs typographiques, 33 terminologiques, 12 de fond. Journal : 33 lignes CS6. Traçabilité depuis `e6d9c77` |
| C2 | 0 « appendice » ; 0 espace sécable avant la ponctuation haute ; table limitée aux 7 renvois ; 4 en-têtes |
| C3 | 541 labels identiques ; aucun renvoi non résolu |
| C4 | Multisets des nombres décimaux identiques dans les 17 fichiers `.tex` |
| C5 | 260 clés antérieures conservées. Deux écarts attendus de A-CS-38 : CS3-T-E01 (« Ann. D.4 », remplacé) ; CS1-L2-E11 (`\ref{prop:B-bornitude-conditionnelle}`, désormais aussi en dépendance) |
| C6 | Notations conformes ; différentiel du registre limité à `I.R2.EVENT_THRESHOLD` ; suite G0 : 12 échecs |
| C7 | `ctrl_cs4` (inchangé) : 19 écarts, tous classés ; aucun autre. Le classement est désormais strict : toute ligne non conforme qui n'est pas explicitement classée compte comme écart |
| C8 | 13 liens DOI |

Les 12 échecs de la suite G0 en C6 se décomposent ainsi :

- **10 échecs antérieurs à A-CS-39**, classés par la chaîne `ctrl_cs4` → `ctrl_cs5` → `ctrl_cs2`.
- **2 échecs propres à A-CS-39**, attendus :
  - `test_G09.ConsolidationG09.test_historique_conserve` ;
  - `test_G09.ConsolidationG09.test_construction_conforme_et_decomptes`.

  Ces deux tests exigent que les champs historiques du registre (dont `notations`) restent égaux à l'archive `reference_305`. La forme courante de `I.R2.EVENT_THRESHOLD` en diffère désormais par décision A-CS-39, tandis que l'archive conserve la forme historique. Le mécanisme G0.9 `etat_final_G09` aurait évité cet écart, mais il exige des sources G0 (journal G0.5, lots, `RESERVES.md`) et une nouvelle consolidation G0.9. Il n'a pas été employé.

Les écarts de `ctrl_cs4` classés en C7 :

- les fichiers modifiés hors du périmètre CS4, `notations` et la table compris ;
- les clés et corrections CS4 décalées par une espace insécable ;
- les lignes ajoutées au journal ;
- la clé CS2 `CS2-E-E02`.

Numérotation : les numéros de l'état CS6 coïncident avec ceux de CS4 pour les 541 labels (`CS6_correspondance_numeros.csv`, recalculé sur la compilation finale). Il n'y a aucune renumérotation.

Compilations finales : deux compilations reproductibles de l'arbre de travail avant commit (`manifeste_cs6.sh arbre`), identiques octet pour octet.

| Indicateur | Valeur |
|---|---|
| Pages | 337 |
| Erreurs | 0 |
| Références indéfinies | 0 |
| Overfull | 0 |
| Underfull | 15 |

Le manifeste définitif est écrit après le commit, sur les sources extraites du commit de référence (§ 11.5).

### 11.4 Anomalies : état final

| N° | Décision | État |
|---|---|---|
| AN-CS6-1 | A-CS-36 | appliquée |
| AN-CS6-2 | A-CS-37 | appliquée (note) |
| AN-CS6-3 | A-CS-38 | appliquée |
| AN-CS6-4 | A-CS-39 | appliquée ; écart G0 attendu documenté (§ 11.3) |
| AN-CS6-5 | A-CS-40 | consignée : à la prochaine révision documentaire d'IWS-Lean, le README (§ 7.3) devra citer g_K = 0,03607 (P4) et 0,03608 comme valeur historique. g_F = 0,0763 n'est pas modifié par CS4. CD0 n'est pas rouvert. |
| AN-CS6-6 | A-CS-41 | appliquée |
| AN-CS6-7 | — | **ouverte, pour un arbitrage ultérieur.** Les 43 numéros nus de la colonne des dépendances sont exacts, mais ont la forme X.n partagée. Les remplacer par des `\ref` ne changerait pas le PDF. Proposition : les traiter après CS8, puisque la référence française est gelée pendant CS7. |

### 11.5 Commits, manifeste et tag

1. Commit scientifique et éditorial CS6 : `Volume_I`, notations, journal (`commit_FR` « à renseigner ») et dossier CS6.
2. Commit documentaire :
   - `CIBLE` renseigné dans `journal_cs6.py` et `commit_FR` fixé ;
   - manifeste régénéré (`manifeste_cs6.sh <commit CS6>`), qui désigne le commit CS6 comme commit de référence. Le manifeste ne cite pas le commit qui le contient.
3. Vérification : le commit documentaire et le commit de référence ont des sources françaises identiques (`git diff --quiet <CS6> <documentaire> -- Volume_I`).
4. Tag annoté `iws-volI-fr-cs6` sur le commit documentaire, ni publié ni fusionné dans `main` avant CS8.
