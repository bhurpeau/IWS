# CS2 — Précisions définitionnelles et rédactionnelles ; déclaration des limites

Statut : **validé** (message « Validation de CS2 et ouverture de CS3 »), puis **clos** après application des arbitrages A-CS-16 à A-CS-24 et des vérifications complémentaires (§ 8 et § 9). Branche `consolidation/cs`, sur `67b69bf` (fin de CS1). Les §§ 1 à 7 décrivent l'état soumis ; les chiffres de clôture (63 entrées, 94 lignes de journal, 107 clés contrôlées, 319 pages) figurent au § 9.

Périmètre :
- les entrées PD, PR, O, OI et HP affectées à CS2 par CS0 (`CS0_plan_travail.md`, § Réconciliation), selon les arbitrages A-CS-01 à A-CS-11 ;
- les consignes particulières du message « Validation de CS1 et ouverture de CS2 », pour B, E, L, les obligations ouvertes et la note Lean.

Exclusions respectées :
- aucune modification de Lean, des tags historiques, de `main`, de `Volume_I/_EN_/` ni des archives G0 ;
- aucune simulation nouvelle et aucune obligation mathématique ouverte résolue ;
- aucun enrichissement de CS3 intégré (§ 6, points 5 et 6) ;
- aucun travail sur le volume II.

Les contrôles de ce rapport sont des contrôles de texte. Ils ne constituent pas une preuve de cohérence scientifique. Chaque précision a été rédigée à partir des déclarations Lean citées dans `CS0_inventaire.csv` et des dossiers `iws-lean/docs`, dont les signatures ont été relues (par exemple `gEffInf_lt_of_cap_le` avec `0 ≤ g`, `pSol_le_bound`, `not_isFirstPassage_of_le_gK`, `exists_isFirstPassage`, `IsFirstPassage`, `noHysteresis`).

## 1. Table des entrées (`CS2/CS2_entrees.csv`)

La table compte 62 entrées, dont les colonnes `traitement_CS2` et `journal` sont renseignées par `CS2/scripts/correspondance_cs2.py`.

| Catégorie | Nombre | Entrées |
|---|---|---|
| à traiter en CS2 | 41 | voir la table |
| partiellement intégrées en CS1 | 8 | 009, 025, 070, 089, 093, 096, 102, 124 |
| intégrées en CS1 | 4 | 008, 011, 026, 095 |
| reportées à CS4 | 4 | 019, 028, 057, 107 |
| reportée à CS6 | 1 | 125 (note Lean, A-CS-08) |
| conservées sans modification | 3 | 074, 099, 106 |
| retirée | 1 | 031 (PD-E-g : énoncé exact) |

Correspondance :
- chaque entrée à traiter ou partiellement intégrée renvoie à au moins une ligne du journal (49 entrées), et CS0-099 renvoie à la phrase de non-entreprise de G (50 au total) ;
- aucune entrée inactive ne renvoie au journal, sauf CS0-099 et CS0-124 (table des énoncés).

Le script échoue si l'une de ces conditions n'est pas satisfaite.

**Hors table.** CS0-047 (E-E-int, classe E) porte le jalon CS2 dans l'inventaire avec « aucune action, éventuellement hypothèses explicites ». La formule est présente et exacte (l. 418–431 de E). Aucune modification n'est faite (§ 6, point 9).

## 2. Modifications par lot

Le journal compte 93 lignes CS2 (`CS2-<lot>-Enn`), générées par `CS2/scripts/journal_cs2.py` à partir du diff contre `67b69bf`.

### B — bornitude (CS0-009, 010, 012)

- **PD-B-ν.** L'inégalité de temps de séjour est écrite sans division : \((1-r_P)\Theta\le\nu(K)(t_k-t_j)\).
  - La fenêtre \(T\) vérifie \(T\nu(K)\le(1-r_P)\Theta\), et chaque nœud y saute au plus une fois.
  - Cette forme couvre le cas \(\nu=0\).
  - \(\delta(K)\) n'est défini que si \(\nu>0\), et il n'est jamais défini par une division par zéro.
- **Combinaison.** Elle est rédigée pour une fenêtre \(T\), avec \(W_n=[nT,(n+1)T)\).
  - \((Z_R^\sharp)\) correspond au choix \(T=\delta\) lorsque \(\nu>0\).
  - Lorsque \(\nu=0\), la condition se réduit à \(R\ge 2r_JR_\infty\).
  - Correspondance Lean : `ZRwin`, `ZRwin_of_ZRsharp`.
- **PR-B-A.** `prop:B-bornitude-conditionnelle` est énoncée :
  - sous les hypothèses de A, \(\zeta\ge0\), \((S)\) et l'existence d'une fenêtre ;
  - pour l'exécution de Carathéodory issue d'un état admissible ;
  - avec la conclusion aux points \((t,j)\) du domaine hybride, états intermédiaires des cascades inclus (`lyapL_le_Rhat`, `exists_execution_lyapL_le_Rhat`).

  Le livre I (`prop:t1-bornitude-conditionnelle`) et la table des énoncés sont alignés.
- **PR-B-trace.** L'encadrement \(m_0I\preceq M\preceq I\) vaut pour toute trace. Les hypothèses initiales de trace et leur propagation sont explicitées.

### A, C, D

- **A (CS0-021, 022).** Le texte définit l'exécution hybride de Carathéodory (segments absolument continus) et la condition initiale admissible. La sémantique hors du domaine admissible est déclarée non traitée.
- **C (CS0-023).** \(\tau_{\mathrm{ign}}\) est un énoncé à trace gelée, à \(r\) fixé. Ce n'est pas une bifurcation du système complet.
- **D (CS0-025).**
  - `prop:D-bifurcation-transcritique` reçoit des hypothèses explicites.
  - Le sens de « transcritique » est précisé : structure locale et échange de stabilité linéarisée, sans variété centrale.
  - Le texte indique quelles hypothèses de friction interviennent.
  - Le livre II et la table des énoncés sont alignés.
- **D (CS0-027).** Le texte emploie « condition spectrale de Hopf » ; la bifurcation de Hopf au sens complet est classée en limite. Le franchissement est établi numériquement.
- **D (CS0-029).** Les équations du couplage mutuel sont explicitées.
- **D et livre II (CS0-030 avec CS0-081).** Une phrase de portée précise que l'attracteur autonome reste une hypothèse : la non-vacuité de l'ensemble ω-limite et sa qualification d'attracteur ne sont pas établies en général, et la définition ne fournit aucun verdict effectif.

### E — interfaces R1 et R2 (CS0-032 à 040, 051 à 056, 058), annexe E et livre II

- **g_K (PD-E-χ).** Le domaine de la caractérisation est \(\{0\le\chi\le\chi_\infty,\ p<\Theta\}\), invariant par le flot et par les sauts.
  - Pour \(g\le g_K\), la pression reste sous la majoration et aucun premier passage n'a lieu.
  - Pour \(g>g_K\), il existe un premier passage depuis tout \(p_0<\Theta\).
  - Hors du domaine, rien n'est affirmé.
  - « Soutenue » désigne une infinité d'événements à instants divergents, notion distincte du seul premier passage (§ 6, point 5).
- **Premier passage (PD-E-Δ).** \(\Delta\in(0,\infty]\) est le plus petit temps de passage s'il existe, et \(\infty\) sinon ; ce minimum est atteint par continuité, puisque \(p_0<\Theta\). L'application de retour n'est définie que là où \(\Delta\) est fini. Un temps absent n'est jamais assimilé à un temps nul.
- **Monodromie (PD-E-𝓜).** \(\mathcal M_g\) se lit \(\mathcal M(\Delta,\chi_\ast^-(\Delta))\) pour un cycle choisi. L'unicité n'étant pas démontrée, la notation présuppose une sélection, qui n'est ni canonique ni continue. Le cycle utilisé est celui que fournit la résolution numérique. La période de \(A_g\) est celle du cycle choisi.
- **Structure triangulaire (PD-E-tri).** Elle est explicitée, et l'horaire fixé est déclaré hypothèse de modèle, non théorème. Le modèle linéaire impulsif réduit est explicité. Le livre II emploie « réduction linéaire impulsive ».
- **Terminologie (PR-E-stab).** « Cycle de l'interface » désigne \((\chi,p)\) ; « repos périodique » désigne \(x=v=0\), avec sa stabilité de Floquet. La distinction est propagée dans E, le livre II (texte, table des seuils, conclusion) et la table des énoncés (`prop:E-trace-moyenne-R2`).
- **Cinq propriétés distinguées** dans les limites de E : existence, unicité, attractivité, sélection dynamique, stabilité de Floquet.
- **Formulations numériques conservées (PR-E-gF, PR-E-hier).**
  - La phrase validée sur l'unique franchissement observé est ajoutée en E et au livre II. Elle n'est ni une preuve d'unicité ni une preuve de monotonie.
  - La chaîne \(g_K<g_F<g_{\mathrm{app}}^{R2}<0{,}30<g_H^{R2}\), où la dernière inégalité suppose que \(g_H^{R2}\) existe, est marquée numérique.
  - \(g_K<g_F\) est donné comme comparaison numérique.
- **Seuil quasi-statique (PR-E-qs).** Le texte emploie « seuil quasi-statique ». L'inaccessibilité est stricte pour tout \(g\ge0\), y compris dans le cas d'égalité (E, livre II, table des énoncés).
- **Hystérésis (PR-E-hyst).** Le texte emploie « hystérésis propre de l'interface ». L'unicité porte sur \(q\), et le receveur forcé peut avoir des équilibres coexistants.
- **HP-E-22.** \(\theta_{\mathrm{ign}}=\tau_{\mathrm{ign}}/\sqrt2\) est un changement de variable exact. Seul le remplacement de la trace par sa moyenne est approché.
- **Questions ouvertes (O-E-*, A-CS-11).** Une sous-section « Questions ouvertes » est ajoutée aux limites de E, avec `[OUVERT]`. Elle couvre :
  - l'unicité et l'attractivité du cycle ;
  - la stabilité non linéaire ;
  - le franchissement spectral ;
  - la monotonie ;
  - l'ordre des seuils.

  Une phrase de synthèse est ajoutée au livre II (chapitre des seuils de R2). Aucune question n'est résolue.
- **Sites F** (PD-E-Δ, PD-E-𝓜, PR-E-gF, PR-E-stab, PR-E-hier, O-E-franch, O-E-ordre, HP-E-22) : reportés à CS5, comme prévu par l'inventaire.

### G, H, I, J — cadre des histoires et annexes d'observation

- **G : précisions C1 à C14.**
  - C1 : système inverse indépendant de (O4).
  - C2 : quatre objets ; « limite idéale » interprétative.
  - C3–C4 : dépendance directe et indirecte.
  - C5 : infimum non atteint ; \(\ell\) peut être nulle ; distinction avec la profondeur événementielle du volume II.
  - C6 : suffisance relative au niveau.
  - C7 : exemple d'un épisode.
  - C8 : inclusion non stricte, « plus fin ou égal ».
  - C9 : régime terminal déclaré sous (O2′).
  - C10–C12 : quatre propriétés, aucun verdict effectif.
  - C13 : épisode d'intensité nulle.
  - C14 : exécution segmentée.
- **G : obligations du cadre abstrait (OI-G, CS0-098 et 099).** Elles sont déclarées dans la conclusion, avec la non-entreprise de l'instanciation hybride complète.
- **D2 (CS0-072).** « Identité de transport », avec renvoi à l'équation (I, J).
- **D3 (CS0-073).**
  - G était déjà conforme depuis G0 (site L5-E07) et n'est pas modifié ; une attribution erronée du journal a été retirée en cours de lot.
  - H : l'attracteur de référence est fixé par le protocole.
  - I : formulation conditionnelle (§ 6, point 1).
- **H.** PD-H1 : la référence \((y_0,0,0,0)\) est donnée pour les variables omises, avec l'indépendance sous (E3). OI-H : un paragraphe « Instanciation ».
- **I.**
  - PD-I2 : unicité sur les résumés effectivement atteints.
  - PR-I1 : la factorisation n'utilise que (A3) et (A4).
  - PR-I3 : l'accessibilité bilatérale est nécessaire et suffisante ; la condition n'est pas différentielle.
  - OI-I : paragraphe « Instanciation ».
- **J.**
  - PR-J-K : \(K_\kappa\) est exactement le lieu de non-constance, et il est fermé.
  - PR-J3 : la régularité d'hypersurface n'est pas utilisée.
  - PD-J-switch et PD-J-mixte : traités dans le texte des chemins.
  - OI-J : paragraphe « Instanciation ».

### K, L

- **K.**
  - PR-K-comp : la correspondance des exécutions n'est pas une comparaison fidèle.
  - PR-K-exp : la détection est conditionnelle à K3 et P5, et restreinte à la réponse sur \(\mathfrak B\) ; il en va de même du corollaire (ii).
  - PR-K6 : portée de la cinquième coordonnée.
  - PD-K7 : `cor:K-invariance-frontiere` est conditionnel à K3 et P5, avec la distinction entre frontières ambiante et relative.
  - OI-K2 : dans le paragraphe Statut de K3.
- **L.**
  - PR-L-can : canonicité relative aux données déclarées et jauge. « Complexité minimale » est remplacée par l'infimum, non nécessairement atteint (L, introduction `main.tex`).
  - PR-L-mon : renvoi à (O3).
  - PR-L-K : injection isométrique ; surjectivité non établie.
  - PD-L-ex : témoin Toy.R3 en prose, autonome (A-CS-07).
  - PR-L-c : quatre opérations.
  - PR-L-stoch : relation d'équivalence.
  - HP-L (CS0-106) : vérifié, sans modification. Les limites « Arbre non causal » et « Échantillon fini » sont présentes, et la profondeur événementielle n'est pas développée en L.

### Table des énoncés

Lignes modifiées :
- `prop:t1-bornitude-conditionnelle` et `prop:B-bornitude-conditionnelle` : fenêtre ;
- `prop:D-bifurcation-transcritique` : portée et friction ;
- `prop:E-transport-seuil-R1` : seuil quasi-statique ;
- `prop:E-trace-moyenne-R2` : sur un cycle de l'interface.

Aucun statut n'est modifié.

### Typographie (hors inventaire)

L'ajout du paragraphe C (CS0-023) a changé la pagination, ce qui a fait apparaître deux en-têtes trop larges (C.7 et C.12, 44 pt et 1 pt). Ils existaient déjà à la référence G0. Pour ces deux seules sections, une redéfinition locale et à usage unique de `\sectionmark` abrège le titre courant. Le titre de section et la table des matières sont inchangés (journal CS2-C-E01).

## 3. Changements d'énoncés et d'hypothèses

Ces changements sont soumis à validation (§ 6) :
1. **`prop:B-bornitude-conditionnelle` et `prop:t1-bornitude-conditionnelle`.**
   - L'hypothèse \((Z_R^\sharp)\) avec \(\nu>0\) est remplacée par la condition de fenêtre. Celle-ci est impliquée par \((Z_R^\sharp)\) lorsque \(\nu>0\) et couvre \(\nu=0\).
   - Il s'agit d'un affaiblissement d'hypothèse conforme à la forme certifiée `ZRwin` ; la conclusion est inchangée.
   - L'énoncé du livre I garde la forme \((Z_R^\sharp)\) et ajoute la forme à fenêtre.
2. **`prop:B-bornitude-conditionnelle`.** La conclusion est énoncée aux points \((t,j)\) du domaine hybride, ce qui est plus précis que « pour tout \(t\) ».
3. **`prop:E-trace-moyenne-R2`.** « Dans le cycle événementiel stationnaire » devient « Sur tout cycle de l'interface de R2, la trace étant en régime stationnaire ». L'énoncé ne présuppose plus l'unicité du cycle, et l'identité est inchangée.
4. **`prop:E-transport-seuil-R1`.** La formule est inchangée. L'énoncé ajoute :
   - « seuil quasi-statique » ;
   - l'explicitation de l'inaccessibilité stricte pour \(g\ge0\).
5. **`prop:D-bifurcation-transcritique` et `prop:I-etat-lent-aligne`.**
   - Pour D, les hypothèses jusque-là implicites sont rendues explicites.
   - Pour I, l'unicité est restreinte aux résumés atteints (PD-I2). Ce n'est pas une restriction réelle : l'unicité hors de ces résumés n'était pas démontrée.

## 4. Contrôles

| Contrôle | Résultat |
|---|---|
| Compilation (scratchpad, sans `_EN_`, pdfLaTeX + BibTeX + 3 passes) | 317 pages ; 0 référence ou citation indéfinie ; 0 overfull ; 0 erreur ; 12 underfull (14 en fin de CS1) ; sha256 `83792aa6…d2ce` |
| `ctrl_cs2.py` (nouveau, contrôles CS courants) | **conforme** |
| `ctrl_cs1.py` (inchangé) | conforme |
| `check_notations` | conforme |
| `render_registry --check` | OK, 307 objets |
| `check_macros_latex` | conforme |
| Labels | 526 labels FR ; 0 renvoi non résolu ; aucun label nouveau en CS2 ; seul `eq:annexe-G-equivalence-ancree` (CS1) est absent de `_EN_` |
| Intégrité | `_EN_` et `audits/G0` inchangés ; 3 tags, aucun ne contient la fin de CS1 ; iws-lean à `19ce946` (§ 6, point 10) |
| Worktree temporaire `wt_base` | supprimé |

Les contrôles de `ctrl_cs2.py` sont les suivants :
- **C0** : intégrité ;
- **C1** : 29 formulations remplacées, absentes ;
- **C2** : les 101 clés du journal CS2, présentes ;
- **C3** : statuts de 17 énoncés ;
- **C4** : labels ;
- **C5** : les six questions ouvertes de E et le marqueur `[OUVERT]` ;
- **C6** : non-régression CS1 ;
- **C7** : suite G0 classée, avec comparaison de la liste exacte des sites G0 absents et des sites finaux en écart.

## 5. Reproductibilité historique G0 et conformité courante

Les contrôles historiques ne sont ni modifiés ni neutralisés. La suite G0 compte 120 tests et produit 10 échecs, les mêmes qu'en fin de CS1. Ils mesurent la reproductibilité de l'état figé G0.9 ; la conformité courante est mesurée par `ctrl_cs2.py` et les contrôles de notation. Deux causes sont complétées :
- **`test_persistance_reproductible`.** Le site G0 **L5-E07** (résolution binaire terminale, G) est prolongé par l'insertion CS2-G-E05 (C10–C12) entre « par exemple le repos. » et « Une résolution plus fine ». Son texte est conservé mais n'est plus contigu. Les sites absents sont L1-E03, L4-E07, L4-E08, L4-E11 et L5-E07.
- **`test_sites_finaux_a_jour`.**
  - CS2 modifie LX-22 annexe D (CS2-D-E01, dans la plage), LX-22 livre II et LX-30 (CS2-D-E07).
  - **Correction de la documentation CS1.** La cause CS1 (« les 18 autres références identiques ») est incomplète. Comparées valeur à valeur à l'archive, LX-22 livre II et LX-30 diffèrent dès la fin de CS1 (+6 lignes par CS1-L6-E07), alors qu'elles sont identiques à `e6d9c77`. CS1 comparait les listings imprimés. La cause complète figure dans `ctrl_cs2.py` ; les fichiers CS1 ne sont pas modifiés.
  - **Limite de l'outil G0.** `lean_sites_check.py` reporte les lignes par le diff référence..HEAD mais lit les paragraphes dans l'arbre de travail. Avant le commit CS2, ses valeurs mêlent donc deux états.
  - Une copie de l'outil, placée dans le scratchpad et pointant le diff vers l'arbre de travail, a simulé l'état commité. Elle donne le même ensemble de sites en écart (LX-02, LX-22 D, LX-22 II, LX-30). `ctrl_cs2.py` ne compare donc que les identifiants.

## 6. Anomalies et points soumis à arbitrage

1. **D3 en I (CS0-073, arbitrage « oui » à l'inventaire).** Le texte rend la lecture terminale conditionnelle : elle n'est terminale que si l'attracteur déclaré par le protocole est fixé. Faut-il plutôt fixer l'attracteur dans I, comme en H ?
2. **Forme des déclarations OI (CS0-097, arbitrage « oui » à l'inventaire).** Le choix retenu est un paragraphe « Instanciation » par annexe (H, I, J) et un paragraphe d'obligations dans la conclusion de G, plutôt qu'une section commune.
3. **Énoncés B à fenêtre** (§ 3, points 1 et 2) : à valider comme changement d'énoncé.
4. **`prop:E-trace-moyenne-R2`** (§ 3, point 3) : à valider.
5. **« Activité soutenue ».**
   - Le sens est fixé (infinité d'événements à instants divergents). L'annexe E déclare qu'elle établit le premier passage et son itération, mais n'y développe pas la divergence des instants.
   - L'emploi existant « l'interface produit déjà des événements soutenus » (`annexe-r2-gf`) repose donc, pour la divergence, sur E-E-seq (`exists_eventSequence`), certifié mais intégré en CS3 (A-CS-10).
   - Aucune anticipation n'est faite. Faut-il signaler ce renvoi dans le texte d'ici CS3 ?
6. **Existence du cycle.** Le manuscrit la présente toujours comme numérique, alors qu'elle est certifiée (E-E-cyc, `exists_isCycle_det_mem_Ico`) ; son intégration relève de CS3. La liste des questions ouvertes n'inclut donc pas l'existence, et les limites la disent « établie ici numériquement ».
7. **Défaut préexistant du livre II.** La table des seuils de R2 contient une ligne parasite « & non observée jusqu'à 0,30 & seuil éventuel non identifié » (cellule initiale vide), présente depuis le commit initial `22e1462`. Elle est hors inventaire et n'a pas été corrigée. Correction proposée en CS3 ou sur arbitrage.
8. **Titres courants C.7 et C.12** (§ 2, Typographie) : intervention hors inventaire, à valider.
9. **CS0-047** (classe E, jalon CS2) : aucune modification. Faut-il expliciter « éventuellement les hypothèses » \(g\ge0\) ?
10. **iws-lean.** `lakefile.toml` présente une modification locale antérieure à CS2, non introduite par CS. Elle est signalée et n'a pas été touchée. HEAD est `19ce946`.
11. **Formulation « globalement stable » (R1, E et livre II).** `noHysteresis` certifie l'unicité de l'équilibre et la convergence de toute solution, c'est-à-dire l'attractivité globale. La stabilité de Lyapunov, immédiate pour cette équation scalaire linéaire, n'est pas énoncée en Lean. Le texte n'est pas modifié.
12. **Note Lean générale (A-CS-08, CS0-125).** Elle relève du jalon CS6 et n'est pas ajoutée en CS2.

## 7. Fichiers

Fichiers modifiés :
- `Volume_I/Annexes/IWS_ANNEXE_{A,B,C,D,E,G,H,I,J,K,L}.tex` ;
- `Volume_I/IWS_PART_I.tex`, `Volume_I/IWS_PART_II.tex`, `Volume_I/TABLE_ENONCES.tex`, `Volume_I/main.tex` ;
- `audits/CS/JOURNAL_FR.csv` : 55 lignes CS1 conservées à l'identique et 93 lignes CS2 ajoutées, avec `commit_FR` = « à renseigner » et `etat_EN` = « à faire ».

Le diff contre `67b69bf` porte sur 15 fichiers du manuscrit (573 insertions, 162 suppressions).

Fichiers créés :
- `audits/CS/CS2/CS2_entrees.csv` ;
- `audits/CS/CS2/CS2_rapport.md` ;
- `audits/CS/CS2/scripts/journal_cs2.py`, `correspondance_cs2.py`, `ctrl_cs2.py`.

**Après validation :**
1. Commit CS2.
2. Commit documentaire ultérieur fixant `CIBLE` et `COMMIT_FR` dans `journal_cs2.py` et renseignant `commit_FR`, sans inscrire dans un commit son propre SHA. Une fois `CIBLE` fixé, `journal_cs2.py` lit l'état « après » au commit.

Prochain objectif : CS3 (enrichissements validés par A-CS-10), après validation de CS2.

## 8. Arbitrages de validation (A-CS-16 à A-CS-24) et leur application

| Arbitrage | Décision | Application |
|---|---|---|
| A-CS-16 — D3 dans I | attracteur de référence fixé par le protocole, comme en H ; non universel | I (`annexe-I-frontiere`) : référence fixée par le protocole, lecture terminale ; fixation distinguée de l'existence, de la non-vacuité des ensembles ω-limites et de la qualification d'attracteur ; autres lectures du cadre général non exclues, alors non terminales (CS2-I-E04) |
| A-CS-17 — Instanciations | paragraphes locaux validés ; pas de section commune | aucune modification ; contrôle transversal en CS4 |
| A-CS-18 — Bornitude B | forme à fenêtre validée | B : deux cas distingués. Si ν>0, la contrainte de séjour borne T par δ et T=δ donne (Z_R^♯). Si ν=0, elle ne limite pas T ; comme a>0, l'existence d'une fenêtre admissible se réduit à R≥2r_JR_∞, et la condition exponentielle reste exigée pour la fenêtre choisie (CS2-B-E06). La proposition rappelle que τ̄ est défini à partir de x₀ (CS2-B-E07) ; T>0 et les trois conditions certifiées sont explicites |
| A-CS-19 — Trace moyenne R2 | énoncé sur tout cycle admissible | `prop:E-trace-moyenne-R2` : « sur tout cycle admissible de l'interface de R2, la trace étant en régime stationnaire, sans hypothèse d'unicité ni d'attractivité du cycle » (CS2-E-E08) |
| A-CS-20 — Activité soutenue, existence du cycle | démonstrations en CS3 ; note provisoire autorisée | E : « Note de portée provisoire » mentionnant les résultats formalisés (cycle sous g>g_K, 0≤r_P<1, 0≤r_χ≤1 ; suite à instants divergents depuis χ₀∈[0,χ∞]), sans démonstration, et précisant qu'il ne s'agit pas de questions ouvertes (CS2-E-E30). La liste des questions ouvertes n'en contient aucune |
| A-CS-21 — Tableau R2 | correction autorisée | livre II : la ligne parasite (« & non observée jusqu'à 0,30 & seuil éventuel non identifié », cellule initiale vide) est fusionnée dans la ligne g_H^{R2} : « … observée jusqu'à cette borne ; seuil éventuel non identifié ». Aucune perte d'information : « non observée jusqu'à 0,30 » répétait la ligne principale (CS2-E-E35, journalisé pour CS7) |
| A-CS-22 — Typographie | validé | aucune modification |
| A-CS-23 — E-E-int | hypothèses exactes, statut de certification | E (`annexe-r1-fenetre-initiale`) : ρ>0, η>0, g≥0, w>0, donc a_R(g)>0 ; tout q₀ ; intégrabilité sur (0,∞) (`integrableOn_excess`, `integral_excess`). CS0-047 ajoutée à la table, catégorie « traitée sur arbitrage » (CS2-E-E33) |
| A-CS-24 — R1 | « équilibre unique, globalement attractif, vers lequel toute solution converge exponentiellement » | E (`annexe-r1-solution`, `annexe-r1-absence-hysteresis`) et livre II ; distinction interface / receveur couplé conservée (CS2-E-E31, E32, E34) |

## 9. Vérifications complémentaires et clôture

**Vérifications.**
- **Invariance.** Seul [0,χ∞] est présenté comme invariant, par le flot et par les sauts. Le texte précise désormais que p<Θ n'est pas invariant par le flot non interrompu pour g>g_K : la pression atteint Θ, puis p=r_PΘ après le saut. La formule « itération sur le domaine invariant » a été remplacée.
- **Premier passage.** Pour g>g_K et p₀<Θ, il existe quelle que soit χ₀ (`exists_isFirstPassage`), sans restriction. La phrase « hors de ce domaine, rien n'est affirmé » est restreinte au nombre et à la finitude des événements au-delà de ce premier passage.
- **Sélection du cycle.** Le texte dit « aucune sélection canonique, ni continue en g, n'est établie ». Aucune impossibilité n'est affirmée.
- **Conventions pré-saut et post-saut.** Elles sont cohérentes :
  - χ_n⁺ et χ_*⁺ sont post-événement, χ_*⁻ est pré-événement ;
  - la période est le premier passage depuis l'état post-événement ;
  - la monodromie R_VΦ(Δ) va d'un instant post-événement au suivant ;
  - (O2′) et la convention de G sont inchangées.
- **ZRwin.** La définition Lean est `0 < T ∧ T·ν(R̂) ≤ (1−r_P)Θ ∧ r_J e^{−2aT} ≤ 1/2 ∧ 2r_JR_∞ ≤ R`. `BoundednessHyp` porte :
  - EnergyHyp, ζ≥0 et FlowHyp ;
  - Θ>0, 0≤r_P<1, 0≤r_V≤1 ;
  - P_i(x₀)≥0, ‖τ_i(x₀)‖≤τ̄, α√d/β≤τ̄ et L(x₀)≤R ;
  - P_i(x₀)≤Θ pour l'existence.

  Ces hypothèses sont reprises dans `prop:B-bornitude-conditionnelle`. Les hypothèses de trace sont réalisées par le choix de τ̄.
- **Journal et clés.** Le journal compte 94 lignes : ce sont des blocs de diff regroupés, et un bloc peut porter plusieurs modifications. `ctrl_cs2.py` contrôle 107 clés : chaque modification identifiée (`CS2-…-Enn`) a sa clé, et plusieurs clés peuvent tomber dans la même ligne. Les deux nombres ne sont donc pas comparables.
- **Intégrité.** Les archives G0 et CS1 sont inchangées. Le diff local de `lakefile.toml` (iws-lean) est préservé.

**Clôture.**

| Élément | Valeur |
|---|---|
| Table de correspondance | 63 entrées (CS0-047 ajoutée) ; 51 reliées au journal |
| Journal | 55 lignes CS1 inchangées + 94 lignes CS2 |
| `ctrl_cs2.py` | conforme : 34 formulations interdites, 107 clés, 17 statuts, labels, questions ouvertes, non-régression CS1, suite G0 (10 écarts classés, archives intactes) |
| Notations | `check_notations` conforme ; `render_registry --check` OK ; `check_macros_latex` conforme |
| Compilation | 319 pages ; 0 indéfini ; 0 overfull ; 0 erreur ; 12 underfull ; sha256 `0f052202…df54` |

Commits : CS2 `c744e80` (« CS2 : précisions définitionnelles et rédactionnelles, limites déclarées (volume I, français) ») ; commit documentaire ultérieur fixant `CIBLE` = `COMMIT_FR` = `c744e805e03a0216bed5469d75ba38435f803103` dans `journal_cs2.py` et renseignant `commit_FR` des 94 lignes CS2 (aucun autre champ modifié). Après ce commit, `ctrl_cs2.py` reste conforme dans l'état commité (sites G0 en écart : même ensemble d'identifiants).
