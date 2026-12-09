# CS4 — Cohérence scientifique transversale du volume I (version française)

**Statut : validé (lecture, dix corrections, cartographie, synthèse) ; arbitrages A-CS-32 à A-CS-35 appliqués ; clôture au § 11.** Base : `f362582` (fin de CS5 ; `Volume_I` identique à `9464bff`).
Branche `consolidation/cs`. Aucune simulation, aucune formalisation Lean, aucune obligation ouverte résolue.

## 1. Mandat et méthode

Le mandat CS4 demandait une lecture intégrale de l'avant-propos, du positionnement, des trois tomes, de la conclusion générale et de la table des énoncés. Il demandait aussi d'en lire les articulations avec les annexes A–L, en traitant le manuscrit comme une œuvre scientifique autonome et non par recherche de mots-clés.

Méthode :

1. Lecture linéaire de `main.tex` (avant-propos, positionnement, conclusion), de `TABLE_ENONCES.tex` et des trois tomes : I (l. 1–1468), II (l. 1–1890), III (l. 1–2413). Notes au fil de la lecture : [`CS4_notes_lecture.md`](CS4_notes_lecture.md).
2. Pour chaque renvoi d'un tome vers une annexe, et pour chaque énoncé du corps, confrontation avec l'énoncé de l'annexe. Sont vérifiés les hypothèses, la lecture (terminale ou de chemin), le statut et la portée.
3. Relevé inverse des mentions des tomes dans les annexes, pour détecter les annexes qui soutiennent un tome sans être citées par lui.
4. Confrontation avec l'état de clôture de CS1, CS2, CS3 et CS5 : valeurs propagées, précisions de statut, obligations ouvertes.
5. Corrections limitées aux cas où le texte d'un tome affirme plus que ce que l'annexe établit, ou omet une précision déjà acquise dans les annexes. Aucun énoncé, aucune définition et aucune hypothèse n'a été modifié. Les cas qui l'exigeraient sont soumis à arbitrage (§ 6).

## 2. Carte de cohérence tomes ↔ annexes

| Tome | Chapitres porteurs | Annexes citées (renvois `\ref`) | Annexes qui citent le tome | Constat |
|---|---|---|---|---|
| I — noyau hybride | existence, bornitude, Zénon, dépendance à l'histoire | A (1), B (`annexe-energie-*` ×7, `prop:B-bornitude-conditionnelle`), C (1) | A (« Tome I ») ; G (renvoi au réseau du Tome I) | Concordance des énoncés ; deux écarts de portée ou de synthèse corrigés (CS4-I-02, I-03) |
| II — interactions, interfaces, temporalités | dyade, branche résistante, seuils, appropriation, R1/R2, amorçage, mémoire directionnelle | D (×7 dont `prop:D-bifurcation-transcritique`), E (×9 dont cinq `prop:E-*`), F (×3), G (1) | C (5 mentions, section `annexe-reduction-scalaire-tome-ii`) ; E (4) ; F (2) ; G (1) | Annexe C non citée par le Tome II alors qu'elle en justifie la réduction scalaire (corrigé, CS4-II-01) ; trois précisions de portée ou de valeur (II-02 à II-04) ; deux précisions de statut (II-05, II-06) |
| III — constructions observationnelles | histoires, sondes, équivalence, contenu survivant, conditionnalité, accessibilité, frontières | G (×2), H (`thm:H-contenu-survivant`, `prop:H-compression-structurelle`), I (`prop:I-etat-lent-aligne`), J (`prop:J-pli-couture`), K (`thm:K-equivalence-plasticite`, `lem:K-identite-executions`), L (×2) | G (6) ; H (5 renvois `t3-*`) ; I (1) ; L (2) ; F (« Raccord avec le Tome III ») | Concordance des hypothèses et des statuts. Une restriction de lecture manque dans le texte (corrigé, CS4-III-01). θ (horloge) est à articuler avec θ (trace) (P-CS4-2). L'emploi de « Appendice » dans H–L est à arbitrer (P-CS4-3) |

Les chaînes de dépendance vérifiées sont les suivantes :

- **Tome I.** Le noyau est soutenu par A (existence, unicité, absence de Zénon) et B (bornitude conditionnelle, témoin de non-vacuité sans forçage). C (réduction homogène) prépare le Tome II.
- **Tome II.** Le Tome II s'appuie sur :
  - C pour la réduction scalaire, désormais citée ;
  - D pour la branche résistante (transcritique démontrée, Hopf : condition spectrale seule démontrée) ;
  - E pour l'existence du cycle si et seulement si g > g_K, la monodromie et le critère de Schur–Jury ;
  - F pour les localisations numériques, le protocole P4 de CS5, g_F ≃ 0,0753 et g_H point de balayage.
- **Tome III.** Le Tome III s'appuie sur :
  - G pour l'équivalence, le transport par préfixe et la congruence sur le monoïde complet ;
  - H pour le contenu survivant en extinction exacte ;
  - I pour l'état lent aligné sous (A1)–(A4) ;
  - J pour le pli et la couture par signature hybride ;
  - K pour l'équivalence état–loi, conditionnelle à `lem:K-identite-executions`, qui reste ouvert ;
  - L pour l'ultramétrique relative.

  Les statuts du corps (« sous hypothèses de fermeture », « conditionnelle », « obligation ouverte », « exacte ; ne s'étend pas à une extinction approchée ») coïncident avec ceux des annexes et de la table.

- **Raccords inter-tomes.**
  - Le Tome II se clôt par « Passage vers le Tome III » et par la liste de ce qu'il ne montre pas.
  - Le Tome III reprend l'écriture 𝓡_{𝓗₀}(·) du Tome II en déclarant explicitement que le raccord formel n'est pas établi (III l. 339).
  - F (« Raccord avec le Tome III ») et G (verdict d'appropriation du Tome II comme lecture terminale sous condition) sont cohérents avec ce choix.

## 3. Sites examinés

| Ensemble | Sites | Sans anomalie (vérifiés) |
|---|---|---|
| `main.tex` | avant-propos (taxonomie des statuts), positionnement (Nerode, préfixage, quotients d'observation), conclusion générale | M-01, M-03, M-04. M-02 : « stable par préfixage » = transport par préfixe de G (`lem:G-transport-prefixe`, G l. 750–765), réservé à la lecture terminale ; la lecture de chemin passe par l'équivalence ancrée, comme le dit le positionnement |
| Table des énoncés | 64 statuts ; énoncés du corps et des annexes | T-02 : `prop:t2-rupture-hopf` [PROP-NUM] cohérent avec D, F et CS5 (P-AN4). Seul T-01 (formulation du Tome I sur la portée de la table) est corrigé |
| Tome I | Sherman–Morrison (M, m_∥, m_0) ; borne de trace ; P ≥ 0 ; cascade ≤ N sauts ; Grönwall ; Zénon ; non-commutativité des Kairos ; invariance de Δ ; non-téléologie non démontrée | I-03 (r_V : E plus large, cohérent) ; I-04 (finalité, cohérent avec la conclusion) |
| Tome II | τ_ign = 0,3780 ; g_c = 0,03273 ; développement en ζ − ζx²/3 ; pente −w/α ; g_c^{R1} = 0,0913 ; 2π/ω = 14,63 ; c_s s = 7,6 % ; tables d'amorçage ; intégration CS5 (g_F ≃ 0,0753, chaîne inter-protocoles, écart ≈ 1 %) ; renvois vers le Tome III | II-07 (271 Kairos, historique, non assimilé à P4) ; II-08 (labels `t3-*` résolus) |
| Tome III | composition 𝓗₁·𝓗₂ et Φ_{𝓗₂}∘Φ_{𝓗₁} ; lectures terminale et de chemin ; équivalence et séparabilité ; contenu survivant ; prop:t3-compression-sous-critique (preuve et rattachement à H) ; formule de récence ; conditionnalité, chevauchement, délais ; accessibilité, profils, frontières (déplacement, déformation, organisation, graphe, pli, couture) ; prudence observationnelle ; plasticité (K, conditionnelle) ; profondeur de séparabilité (L) | Énoncés et statuts concordants ; « ce tome » et les subdivisions `\part` sont homogènes avec le Tome II |

## 4. Anomalies nouvelles

Codes de traitement :

- **C** : corrigé ici ;
- **A** : soumis à arbitrage, sans modification ;
- **—** : sans action.

| Id | Site | Nature | Traitement |
|---|---|---|---|
| T-01 | Tome I l. 37 | La table couvre aussi les énoncés des tomes ; le texte disait « des annexes » | C (CS4-I-01) |
| I-01 | Tome I l. 866 | « Les états restent bornés » (λ = 0, γ₁ = 0, entrée bornée). Vrai le long du flot (ISS) ; pour le système hybride, les sauts peuvent accroître l'énergie, et B ne conclut pas pour un forçage B > 0 | C (CS4-I-02) |
| I-02 | Tome I l. 1397–1414 | La synthèse omet l'absence de Zénon et l'unicité de l'exécution hybride, pourtant démontrées | C (CS4-I-03) |
| I-05 | `prop:t1-bornitude-conditionnelle`, `prop:B-bornitude-conditionnelle` | L'hypothèse ζ ≥ 0 n'est pas nécessaire à la majoration du forçage (\|ζ\| suffit) | A → A-CS-35 : énoncés conservés, variante non entreprise (§ 11) |
| II-01 | Tome II, E, F | g_K = 0,03608 correspond à w = tanh(2,2959) ; avec w = 0,98006 (P4) : 0,03607 | A (P-CS4-1) → A-CS-32, appliqué (§ 11) |
| II-02 | Tome II l. 600–606 | g_H = 0,1285 présenté comme seuil exact ; F distingue le point du balayage et la racine 0,12856 (CS5, P-AN4) | C (CS4-II-02) |
| II-03 | Tome II l. 844 | « stabilise » alors que le calcul porte sur l'existence (ζ_inf) | C (CS4-II-03) |
| II-04 | Tome II l. 1182 | « 10⁻⁴ sur les quatre intensités » ; E : 5·10⁻⁴ sur la plus faible | C (CS4-II-04) |
| II-05 | Tome II l. 1718–1724 | L'inhibition repose sur une seule durée appropriante sur douze | C (CS4-II-05) |
| II-06 | Tome II, « Ce que le Tome II établit » | Douze points sous « établit », sans distinction de statut (sauf le point 4) | C (CS4-II-06) |
| II-09 | Tome II, `t2-reduction-scalaire` | La justification de la réduction (Annexe C, section dédiée au Tome II) n'est pas citée | C (CS4-II-01) |
| III-01 | Tome III l. 801, 1183 ; H–K | θ « horloge intermédiaire » (H–K, III) et θ trace (II, C–F) ; homonymie déclarée en G0, identité « non instruite ». La hiérarchie p < χ < θ < s reprend les variables de R2 (κ₃ = 0,5, λ_χ = 0,2) et le Tome III les cite ensemble | A (P-CS4-2) → A-CS-33, distinction explicitée (§ 11) |
| III-02 | Annexes H–L | 38 « Appendice » et 3 « appendice » alors que le volume emploie « Annexe » (titres, renvois du corps, A–G) | A (P-CS4-3) → A-CS-34, reporté en CS6 |
| III-03 | Tome III l. 726 | Le corps énonce la compression structurelle pour « toute sonde » sans la restriction de lecture de `prop:H-compression-structurelle` (terminale ; chemin compatible au suffixe, lecture ancrée) | C (CS4-III-01) |
| T-02 | Table, `prop:t2-rupture-hopf` | Objet et statut cohérents avec CS5 | — |

## 5. Modifications soumises (10, journalisées ; 18 à la clôture, § 11)

Les remplacements sont appliqués par [`scripts/cs4_corrections.py`](scripts/cs4_corrections.py). Chaque ancien texte devait apparaître exactement une fois. Les lignes du journal sont produites par [`scripts/journal_cs4.py`](scripts/journal_cs4.py) dans `audits/CS/JOURNAL_FR.csv` (10 lignes `CS4-*`, commit_FR « à renseigner », état EN « à faire »).

| id_mod | Fichier, label | Modification | Justification |
|---|---|---|---|
| CS4-I-01 | I, `statut-document` | « énoncés numérotés des trois tomes et des annexes » | Contenu effectif de la table |
| CS4-I-02 | I, `t1-cas-sans-preconditionnement-historique` | Bornitude restreinte au flot ; sauts renvoyés aux conditions de B ; non-vacuité seulement sans forçage | B, `prop:B-temoin-non-vacuite` et « Portée » |
| CS4-I-03 | I, `t1-ce-que-ce-noyau-permet-daffirmer` | Point 2 complété : absence de Zénon (r_P < 1) et unicité de l'exécution hybride | `prop:t1-absence-zenon` [PROP] ; nombre de points inchangé |
| CS4-II-01 | II, `t2-reduction-scalaire` | Renvoi à C, `annexe-reduction-scalaire-tome-ii` | Justification de l'exactitude |
| CS4-II-02 | II, `t2-g_h-seuil-de-stabilite-de-la-branche` | g_H : point du balayage historique ; racine recalculée 0,12856 (F) | Propagation CS5 (P-AN4) ; valeur 0,1285 conservée |
| CS4-II-03 | II, `t2-etats-alignes` | « élargit … le domaine d'existence … ; stabilité non examinée » | Le calcul porte sur l'existence |
| CS4-II-04 | II, `t2-carte-de-la-trace` | 10⁻⁴ sur trois intensités, 5·10⁻⁴ sur la plus faible | Tableau de E (`annexe-r2-verification-moyenne`) |
| CS4-II-05 | II, section des résultats directionnels | 1/12 < 2/12 : une seule durée, sans estimation de robustesse | F, `annexe-num-resultats-specificite` |
| CS4-II-06 | II, `t2-ce-que-le-tome-ii-etablit` | Phrase de statut des douze points selon la table | Distinction analytique, numérique, définition |
| CS4-III-01 | III, `prop:t3-compression-sous-critique` (commentaire) | Restriction de lecture explicitée | Énoncé de `prop:H-compression-structurelle` |

Les statuts de CS4-II-06 sont les suivants :

| Points | Statut selon la table |
|---|---|
| 1, 2, 6 | démontrés ou définition |
| 3, 4, 7, 8 | résultat analytique avec localisations ou valeurs numériques |
| 5, 9–12 | protocoles numériques déclarés |

Aucun énoncé encadré, aucune définition, aucune hypothèse et aucune entrée de la table n'a été modifié. Les annexes, les figures, `main.tex` et la version anglaise sont inchangés. Une seule valeur numérique a été ajoutée, `0{,}12856` au Tome II, déjà présente dans F. Aucune n'a été retirée.

## 6. Propositions soumises à arbitrage (sans modification)

- **P-CS4-1 (g_K et w).** Il faut choisir entre trois options :
  - (a) conserver 0,03608 avec une note de provenance en E et au Tome II (w des scripts) ;
  - (b) recalculer g_K avec w = 0,98006 (0,03607), ce qui exigerait une vérification déterministe, exclue en CS4 ;
  - (c) statu quo documenté en F (état actuel).
- **P-CS4-2 (θ horloge et θ trace).** La question est de savoir si l'horloge intermédiaire des annexes H–K et du Tome III est la trace θ de R2. Dans l'affirmative, une phrase d'articulation suffirait au Tome III (l. 801 ou 1183), sans renommage ; sinon, une définition dans le corps serait nécessaire. La décision G0 (S2/D-A2 : pas de renommage) est respectée dans les deux cas.
- **P-CS4-3 (« Appendice »).** Remplacer par « Annexe » les 41 occurrences des annexes H–L, en annexes uniquement, sans renvoi ni label modifié.
- **I-05 (ζ ≥ 0).** Affaiblir l'hypothèse dans `prop:t1-bornitude-conditionnelle` et `prop:B-bornitude-conditionnelle` (|ζ| au lieu de ζ). C'est une généralisation d'énoncé, à décider avec la table.

## 7. Synthèse du récit consolidé

Le volume suit une progression sans saut injustifié une fois les corrections appliquées.

**Tome I — le noyau hybride.**
- Le modèle est défini sans ambiguïté. Il admet une exécution hybride unique, sans accumulation de sauts, et une trace bornée par construction.
- La bornitude globale n'est démontrée que sous des conditions suffisantes ; leur non-vacuité n'est établie qu'en l'absence de forçage et elles ne sont pas satisfaites pour la réduction de référence.
- Deux dépendances à l'histoire sont démontrées : par la trace et par l'ordre des Kairos. La non-téléologie n'est pas démontrée, et le texte le dit.

**Tome II — interactions, interfaces, temporalités.**
- Dans la dyade minimale, l'influence agit par la trace sans déplacer un repos exact.
- La branche résistante naît par une transcritique démontrée. Sa perte de stabilité possède la signature spectrale de Hopf : la condition spectrale est démontrée, la localisation est numérique (point de balayage 0,1285, racine 0,12856).
- L'appropriation est une définition par changement de bassin.
- Les interfaces R1 et R2 :
  - séparent activité événementielle, stabilité du repos périodique (g_F ≃ 0,0753, protocole P4) et appropriation ;
  - montrent l'effet de la phase, de l'amorçage et de la mémoire directionnelle.
- L'activité événementielle soutenue, l'existence d'un cycle de l'interface si et seulement si g > g_K et le critère de stabilité linéaire du repos périodique réduit sont démontrés. Les localisations des seuils (g_F, g_app), l'attractivité observée du cycle, l'appropriation, la phase, l'amorçage et la mémoire directionnelle relèvent de protocoles numériques déclarés.
- Le Tome II se clôt sur ce qu'il ne montre pas : composition irréductible et ordre au-delà de la récence.

**Tome III — constructions observationnelles.**
- Le Tome III reprend exactement ces questions ouvertes :
  - les histoires deviennent des mots ;
  - les sondes et les lectures définissent une équivalence relative ;
  - la compression au contenu survivant est exacte sous extinction exacte (H), puis paramétrée par l'état lent sous fermeture (I).
- La conditionnalité et le chevauchement transitoire distinguent la composition de la récence.
- L'accessibilité et les frontières de réponse donnent une géométrie relative au protocole (J pour pli et couture, L pour l'ultramétrique).
- La plasticité illustre la sous-détermination sous une obligation ouverte (K).

Les principes fondateurs restent constants dans les trois tomes :

- absence de finalité dans la dynamique ;
- relativité au protocole ;
- distinction entre ce qui est observé et ce qui est inféré ;
- séparation des statuts.

Les points encore fragiles du récit sont ceux soumis à arbitrage :

- le double θ, qui ouvre un pont implicite entre la trace du Tome II et l'horloge du Tome III ;
- g_K à la 5ᵉ décimale ;
- la terminologie « Appendice ».

## 8. Propagation des campagnes antérieures (vérification)

- **CS1 et CS2.** Les précisions de statut du corps restent présentes. ctrl_cs3, via ctrl_cs5, confirme les clés CS2 ; les quatre clés absentes (E12, E16, E24, E30) sont exactement celles qu'admet ctrl_cs5.
- **CS3.** Les enrichissements sont intacts (ctrl_cs3 via ctrl_cs5 ; mêmes écarts classés qu'à la clôture de CS5).
- **CS5.** Intégration exacte dans le Tome II : g_F, la chaîne inter-protocoles et l'écart ≈ 1 % étaient déjà en place. La seule lacune, g_H, est comblée par CS4-II-02. Les 36 clés CS5 sont présentes.
- **Obligations ouvertes.** Elles restent signalées comme telles dans le corps :
  - bornitude hybride du régime de référence ;
  - unicité et attractivité du cycle R2 ;
  - nature de la bifurcation de Hopf ;
  - `lem:K-identite-executions` ;
  - spectre minimal (K) ;
  - raccord formel Tome II / Tome III.

## 9. Contrôles

- **Compilation** (rsync sans `_EN_`, pdflatex, bibtex, pdflatex ×2) : 334 pages (332 avant), 0 erreur, 0 citation ou référence indéfinie, 0 overfull, 14 underfull (inchangé). SHA-256 du PDF : `398bb719cbf95c3b…`.
- **Notations** : `check_notations.py` conforme ; `render_registry.py --check` OK (307 objets) ; `check_macros_latex.py` conforme.
- **`ctrl_cs4.py`** (exécuté seul) : **conforme**. Il vérifie :
  - C0 : périmètre limité aux trois fichiers des tomes ; EN, annexes, figures, `main.tex`, G0, CS1–CS5 et notations inchangés ; HEAD `f362582` ; iws-lean `19ce946` avec `M lakefile.toml` seul ; IWS_1 `4240233`, IWS_2 `a39c2d2` et le paquet minimalité propres ;
  - C1 : formulations retirées absentes ;
  - C2 : 10 clés présentes une fois ;
  - C3 : table inchangée ;
  - C4 : 541 labels inchangés, aucun renvoi non résolu ;
  - C5 : ajout déclaré `0{,}12856` seulement ;
  - C6 : journal avec 10 lignes CS4 et 208 lignes antérieures identiques ;
  - C7 : non-régression `ctrl_cs5.py`.
- **Non-régression CS5.** `ctrl_cs5.py` rend le code 1 par construction. Son unique écart est l'ajout CS4 `0{,}12856` au Tome II, inconnu de sa liste d'ajouts (base fin de CS3). ctrl_cs4 admet cet écart ; toutes ses autres sections sont OK (ctrl_cs3, ctrl_cs2, suite G0, verif_cs5 : 28 vérifications).

## 10. Exclusions respectées (état soumis)

Aucune modification de `main`, de Lean, d'IWS_1, d'IWS_2, des archives historiques, des tags ou de la version anglaise. Le diff local de `lakefile.toml` est préservé. Aucune simulation, aucune formalisation, aucune obligation résolue. Aucun commit avant validation.

Après validation, il restera à :

1. fixer `CIBLE` dans `journal_cs4.py` ;
2. faire le commit CS4, puis le commit documentaire (commit_FR) ;
3. ouvrir CS6.

## 11. Validation et clôture

### 11.1 Décisions

| Décision | Contenu | Application |
|---|---|---|
| Validation | La lecture transversale, les dix corrections, la cartographie et la synthèse sont validées. Les obligations ouvertes sont maintenues et aucun énoncé n'est modifié | — |
| A-CS-32 | g_K selon le paramétrage P4 | Recalcul déterministe et propagation (§ 11.2) |
| A-CS-33 | θ : trace et horloge intermédiaire | Examen, puis phrase de distinction (§ 11.3) |
| A-CS-34 | « Annexe » / « Appendice » | Harmonisation des 41 occurrences reportée à CS6.1 |
| A-CS-35 | ζ ≥ 0 | Énoncés de B et du Tome I conservés (périmètre certifié, A-CS-02). L'hypothèse n'est pas présentée comme nécessaire ; la variante avec \|ζ\| est consignée comme généralisation non entreprise. Aucun texte modifié |

### 11.2 A-CS-32 — g_K

La formule exacte de E est g_K = Θκ₃λ_χ / (κ_χ√2 w), avec Θ = 1,25, κ₃ = 0,5, λ_χ = 0,2 et κ_χ = 2,5. Le calcul, d'une ligne et sans simulation, donne :

| w | g_K | arrondi |
|---|---|---|
| 0,98006 (P4) | 0,03607467 | **0,03607** |
| tanh(2,2959) = 0,97993416 (scripts historiques) | 0,03607930 | 0,03608 |

Les sites ont été examinés un à un, sans remplacement global :

| id_mod | Site | Modification |
|---|---|---|
| CS4-E-01 | E, `annexe-r2-gk` | boxed 0,03607 ; phrase de provenance (w = 0,98006, protocole de référence de F ; 0,03608 avec w = tanh(2,2959) des scripts historiques) |
| CS4-E-02 | E, caractérisations de g_K | « évaluation de la formule » : 0,03607 |
| CS4-E-03 | E, `annexe-r2-hierarchie` (tableau des quatre seuils) | 0,03607 |
| CS4-F-01 | F, `annexe-num-conventions` | 0,03607 retenue pour les résultats consolidés ; 0,03608 conservée pour les expériences historiques |
| CS4-F-02 | F, `annexe-num-hierarchie-resultats` | 0,03607 |
| CS4-II-07 | Tome II, tableau des seuils de R2 | 0,03607 |

Cohérence vérifiée :

- Les chaînes g_K < g_F < g_app < 0,30 < g_H^{R2} (E, F, Tome II) sont inchangées et restent valides, puisque l'écart ne dépasse pas 5·10⁻⁶.
- La grille P4 [1,02 g_K ; 0,16] a été calculée avec w = 0,98006 (CS5b), donc avec g_K = 0,0360747.
- Aucune expérience historique décrite dans le volume ne cite numériquement g_K. Seule la note de provenance de F conserve 0,03608.
- Les fichiers de clôture de CS5 (`CS5_resultats_numeriques.csv`, `verif_cs5.py`) ne sont pas modifiés. `verif_cs5` reste conforme (28 vérifications).

**Anomalie résiduelle (renvoyée à CS6.5).** Le registre de notations courant (`notations/canonical.yaml`, `registry.yaml`, `NOTATIONS.md`, objet `I.R2.EVENT_THRESHOLD`) porte la forme « g_K = … = 0{,}03608 ». Les contrôles de notation ne la confrontent pas au texte et restent conformes. Sa mise à jour relève de la vérification du registre courant prévue en CS6.5.

### 11.3 A-CS-33 — θ

Les usages de θ ont été examinés dans C–F, H–K et les Tomes II et III :

- **C–F et Tome II.** θ est la composante diagonale de la trace τ de R2 (τ_B = (θ, θ)), de dynamique θ̇ = α tanh x + g w − βθ dans le système forcé et relaxante hors événement dans R2. C'est une trace dynamique, dont la monotonie n'est pas affirmée.
- **H.** θ est l'« horloge ou phase lente intermédiaire », composante de X = (y, p, χ, θ, s), qui doit être éteinte (θ = 0) avant la sonde. Sa dynamique n'est pas spécifiée dans le volume.
- **I.** θ est la « phase intermédiaire » vectorielle **θ** du modèle canonique, alignée θ u₁, coordonnée de l'état lent aligné z = (p, χ, θ, s).
- **J.** θ entre dans l'état lent (θ, s) d'un constat empirique.
- **K.** θ est un élément de la hiérarchie p < χ < θ < s < γ du « spectre des horloges actives ». Une horloge y est une coordonnée dotée d'une échelle de temps caractéristique.
- **Tome III.** θ apparaît sans définition locale (l. 801), puis sous le nom d'« horloge interne » (l. 1183).

Selon la grille du mandat, θ relève dans H–K d'une variable intermédiaire porteuse d'une échelle de temps propre, éteinte au repos. Ce n'est pas une paramétrisation monotone du temps ou de l'histoire. Le volume n'établit pas son identité avec la trace de R2 ; la proximité des échelles et la notation commune ne suffisent pas.

L'identification n'étant pas établie, la distinction est explicitée :

- **CS4-III-02** (Tome III, après la liste des hypothèses dont la rupture permet la composition) : dans le Tome III comme dans H–K, θ désigne la phase intermédiaire du modèle canonique, dite aussi horloge intermédiaire. C'est une variable à échelle de temps propre, éteinte au repos, et non une paramétrisation monotone. Elle est homonyme de la composante de trace θ du Tome II et de C–F ; l'identité des deux objets n'est pas établie, et tout rapprochement reste illustratif.
- **CS4-III-03** : « horloge interne θ » devient « phase intermédiaire θ ».

Aucun renommage n'a été fait : la décision G0 (S2/D-A2) est conservée. Aucune théorie des horloges n'a été construite et le raccord Tome II / Tome III n'est pas traité.

### 11.4 Vérifications de portée (§ 3 de la validation)

- **CS4-I-02, reformulé.** La bornitude du système hybride complet relève du résultat conditionnel de B, « dont les hypothèses admettent un forçage non nul, mais dont la non-vacuité n'est établie par un témoin qu'en l'absence de forçage ». La phrase n'affirme pas que B exclut le forçage. Elle distingue le théorème conditionnel (`prop:B-bornitude-conditionnelle`, forçage majoré par B, via b et R_∞) du témoin (`prop:B-temoin-non-vacuite`, B = 0).
- **CS4-II-06, complété.** Pour le point 8, l'activité événementielle soutenue, l'existence d'un cycle si et seulement si g > g_K et le critère de stabilité linéaire du repos périodique réduit sont dits démontrés. Les localisations de g_F et g_app, l'attractivité observée et l'appropriation sont dites numériques. La synthèse du § 7 suit la même distinction.

### 11.5 Journal et contrôles de clôture

- **Corrections.** `scripts/cs4_corrections.py` contient 18 corrections et est idempotent : une correction déjà appliquée est reconnue, y compris lorsqu'elle est une insertion. Les formulations CS4-02 et CS4-09 sont dans leur état final.
- **Journal.** `JOURNAL_FR.csv` compte 18 lignes CS4 :
  - Tomes I à III : I-01 à I-03, II-01 à II-07, III-01 à III-03 ;
  - annexe E : E-01 à E-03 ;
  - annexe F : F-01, F-02.

  Les 208 lignes antérieures sont inchangées.
- **`ctrl_cs4.py` : conforme.**
  - C0 : périmètre = trois tomes, E et F ; autres annexes, EN, figures, `main.tex`, G0, CS1–CS5, notations et dépôts externes inchangés.
  - C1 : 11 formes retirées absentes.
  - C2 : 18 clés.
  - C3 : table inchangée.
  - C4 : 541 labels inchangés, aucun renvoi non résolu.
  - C5 : ajouts et retraits déclarés seulement :
    - E : +0,03607 ×3, +0,98006, +2,2959 ; −0,03608 ×2 ;
    - F : +0,03607 ; −0,03608 ;
    - Tome II : +0,12856.
  - C6 : journal.
  - C7 : `ctrl_cs5.py`, inchangé, rend le code 1 avec trois lignes C5 (E, F, Tome II). ctrl_cs4 les classe une à une : l'écart entre valeurs constatées et attendues y est exactement le différentiel CS4 déclaré. Aucun autre écart ; ctrl_cs3, ctrl_cs2, la suite G0 et verif_cs5 donnent les mêmes résultats qu'à la clôture de CS5.
- **Notations.** Conformes (`check_notations`, `render_registry --check`, `check_macros_latex`).
- **Compilation.** 334 pages, 0 erreur, 0 indéfini, 0 overfull, 14 underfull. SHA-256 du PDF de clôture : `5dd801e1b77e8e98e277d6c7b7d405a2628679ec9904b764d993204925f40fdf`.

### 11.6 Commits

- Commit CS4 : `90c20bf` (« CS4 : cohérence scientifique transversale du volume I (FR) »).
- Commit documentaire : il fixe `CIBLE = '90c20bf'` dans `journal_cs4.py`, renseigne commit_FR dans `JOURNAL_FR.csv` et adapte le contrôle C0 à l'état commité (Volume_I identique à `90c20bf`).
