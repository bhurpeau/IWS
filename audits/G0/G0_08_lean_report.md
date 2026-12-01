# G0.8 — Rapport de raccord documentaire avec Lean

**Phase G0.8-a : inventaire (01/12/2026, lecture seule) — validée et clôturée (§ 9).** G0.8-b : § 10 (clôturée) et dossier A-G02-15 séparé. G0.8-c : § 11 (clôturée). Lot A15 : §§ 12–13 (clôturé, `3bb8103` ; A-G02-15 corrigée, manuscrit modifié par ce seul lot). G0.8-d : §§ 14–15 (clôturée ; commit documentaire iws-lean `5aac567`, branche `g0.8-d/documentation`). **G0.8 clôturée** : synthèse § 16, validée (§ 16.1).

| Référence | Identifiant complet |
|---|---|
| IWS (corpus harmonisé) | `23acd16f00b3d86b1ad1973e7720682a12fbb1d6` |
| iws-lean (tag `annex-d-certified-v4.36.0`) | `e9fb1a6728e458ab14aee37560633c27c5dbea03` |

`iws-lean` a été lu uniquement par `git grep` et `git show` au commit gelé. Il n'a été ni modifié ni recompilé, et son arbre de travail est propre avant comme après. Hors du lot scientifique A15, aucun manuscrit n'est modifié ; aucune figure, aucune preuve compagnon ni aucun dépôt connexe n'est modifié.

## 1. Livrables

| Fichier | Rôle |
|---|---|
| `notations/lean_crosswalk_source.yaml` | source rédigée : 36 correspondances (objet du registre, notation harmonisée, référence au manuscrit, décisions, identifiants Lean, statut, écart, certification antérieure, justification) |
| `notations/scripts/build_lean_crosswalk.py` | générateur : lit chaque déclaration au commit gelé et en extrait le fichier, la ligne, l'espace de noms, le nom qualifié, la nature, la signature et les hypothèses nommées ; vérifie le tag, les objets du registre, les décisions et les dimensions. Modes écriture et `--check` |
| `notations/lean_crosswalk.csv` | tableau généré : 59 lignes (une par couple objet / élément Lean ; une ligne vide côté Lean pour les objets non formalisés) |
| `notations/scripts/tests/test_G08.py` | tableau à jour au commit gelé ; `iws-lean` non modifié |

**Colonnes du CSV :**
- objet et manuscrit : `id`, `objet`, `notation`, `manuscrit`, `decisions` ;
- élément Lean : `lean_nom_qualifie`, `lean_nature`, `lean_fichier`, `lean_ligne`, `lean_signature`, `lean_hypotheses` ;
- références : `commit_lean`, `commit_iws` ;
- classement : `statut`, `ecart` ;
- traçabilité : `certification_anterieure`, `verification_G08`, `justification`.

**Deux origines distinguées :**
- `certification_anterieure` reprend le statut du README de `iws-lean` (D, P, N, `[PROP-NUM]`) ; il n'est pas refait.
- `verification_G08` indique ce qui a été vérifié ici : une déclaration unique retrouvée au commit gelé, la signature lue, aucune preuve recompilée.

## 2. Vue d'ensemble [CTRL]

**36 correspondances**, 51 éléments Lean distincts. Plusieurs correspondants sont admis dans les deux sens : `jumpStep` sert à LX-01 et LX-02 ; `IsAppropriated` à l'annexe D et au livre II.

| Statut \ écart | aucun | notation seule | différence de portée | divergence scientifique potentielle | total |
|---|---|---|---|---|---|
| établie | 12 | 6 | 7 | 1 | 26 |
| conditionnelle | — | 2 | 1 | — | 3 |
| indéterminée | — | — | 1 | — | 1 |
| non formalisée | 6 | — | — | — | 6 |

**Nature des éléments Lean :** 31 théorèmes, 18 fonctions (`def` à valeur non propositionnelle), 4 définitions-prédicats (`… : Prop`), soit **53 lignes** à élément Lean.

**Réconciliation des décomptes [CTRL]** — deux unités de comptage différentes :
- **53** compte les lignes du tableau qui portent un élément Lean, c'est-à-dire les **couples (correspondance, élément)** : 59 lignes moins les 6 objets non formalisés ;
- **51** compte les **éléments Lean distincts**.

La différence de 2 vient de deux éléments rattachés chacun à deux correspondances :
- `IWS.jumpStep` : LX-01 (sélection et déclenchement) et LX-02 (loi de réinitialisation) ;
- `IWS.AnnexD.IsAppropriated` : LX-26 (annexe D) et LX-27 (livre II).

Les deux éléments partagés sont une fonction (`jumpStep`) et une définition-prédicat (`IsAppropriated`). Retirer les doublons donne donc 17 fonctions et 3 prédicats : les 51 éléments distincts se répartissent en **31 théorèmes, 17 fonctions, 3 définitions-prédicats**. Aucun lemme ni structure n'est rattaché à ce stade : `ScalarParams` et `PlanarParams` interviennent seulement dans les signatures.

**Une définition formalisée n'est pas une démonstration.** `IsAppropriated`, `minExposure`, `FlowAdmissible`, `IsCaratheodoryExecution` et `hybridDomain` sont des définitions ; aucune propriété n'en est déduite par le seul fait qu'elles existent.

## 3. Correspondances et écarts principaux

### 3.1 Correspondances conditionnelles et indéterminées

| Id | Objet | Lean | Condition ou motif |
|---|---|---|---|
| LX-01 | opérateur de Kairos \mathcal K | `IWS.jumpNode`, `IWS.jumpStep`, `IWS.fullJumpStep` | `jumpNode` exige `hne : ∃ i, z.P i = Θ` : sélection à l'égalité. Le livre I écrit P_i ≥ Θ. Les deux coïncident sur C (`FlowAdmissible`). Aucune définition nodale (D-A5) |
| LX-02 | reset r_P (**loi de réinitialisation seule**) | `IWS.jumpStep (z) (Θ rP)` | Lean écrit `rP * Θ`, c'est-à-dire la spécialisation au seuil (S7, L5). La ligne porte exclusivement sur la loi de réinitialisation : statut **conditionnel**, écart **notation seule**. La sélection et le domaine de déclenchement relèvent de LX-01 (différence de portée). R2 (R-G0-16) non formalisé |
| LX-27 | appropriation, livre II (\mathcal A_1) | `IWS.AnnexD.IsAppropriated` | par l'annexe D : équivalence conditionnelle (R001, E6, D-C-COMPL) |
| LX-03 | cascade K^* (volume II) | `IWS.cascadeState`, `thresholdSet_cascadeState_eq_empty_of_le_N` (hypothèses `0 < Θ`, `rP < 1`, `N ≤ k`) | **indéterminée** : cascade du noyau du volume I côté Lean ; application de cascade du volume II à granularité G_1 ; X008 candidate |

**Restriction sous laquelle P_i = Θ et P_i ≥ Θ coïncident (LX-01, LX-02) [CTRL] :**
- sur les états de C, `ContinuousState.FlowAdmissible Θ`, c'est-à-dire 0 ≤ P_i ≤ Θ ;
- le théorème final de l'annexe A suppose cette condition initiale et montre que l'exécution reste dans C ;
- la pression, continue pendant le flot, atteint alors le seuil par **égalité** (premier saut : t_1 = inf{t : max_i P_i(t) = Θ}, atteint par continuité) ;
- donc, au saut, P_i ≥ Θ ⇔ P_i = Θ, et r_P P_i⁻ = r_P Θ.

Hors de C (P_i > Θ), les gardes et les resets diffèrent, et ce cas n'est pas formalisé (README l. 127–131).

### 3.2 Différences de notation sans différence mathématique

- ϑ (Lean) correspond à plusieurs objets du manuscrit (C9, D-A2), **fichier par fichier** :
  - θ_D, diagonale : `ιD`, `field6_ιD` (LX-10) ;
  - θ_D dans la réduction scalaire (LX-11) ;
  - θ en dimension un (LX-12) ;
  - θ_1^* aux points d'axe (LX-13) ;
  - θ du système forcé de l'annexe D (LX-20).
  
  Le même nom ϑ ne vaut pas identité d'objets.
- `LambdaQ lam k q x`, appelé avec α/β (dérogation k, D-B2) ; `rP` ↔ r_P.
- `charCoeffs…` : jeu de Routh–Hurwitz (a₂, a₁, a₀), identique au manuscrit (D-B4).

### 3.3 Différences de portée (signatures lues)

| Id | Élément | Portée Lean |
|---|---|---|
| LX-05 | `exists_unique_caratheodoryExecution` | exécutions de Carathéodory, domaine hybride valide (`hybridDomain`) ; hypothèse `FlowHyp …` |
| LX-09 | `inDelta_of_caratheodorySolutionOn` | entrée uniforme, mesurable et bornée (`hu`, `hu_umax`), `0 ≤ lam` |
| LX-12, LX-13 | `locallyExponentiallyStable_equilibrium_of_routhHurwitz`, `unstable_axisPt_of_transverse` | `hϑ : 0 < ϑ` dans la signature (variante `…_of_neg` pour ϑ < 0, selon le README) |
| LX-17 | `isHurwitz_frozenBlock_of_lt_tauIgn` | trace gelée à r fixé ; `1 < ζ(1+λ)`, `ζ < 1` |
| LX-18 | `tendsto_zero_of_lam_zero_of_zeta_lt_one` | λ = 0, ζ < 1 |
| LX-21 | `xRes` | fonction définie sous `0 ≤ λ`, `1 < ζ(1+λ)`, `ζ < 1`, `α, β, w > 0` : le développement n'a de sens formel que dans ce domaine, qui contient les paramètres de référence (ζ = 0,8, λ = 2) |
| LX-23 | `transcritical_bifurcation` | structure locale des équilibres et échange de stabilité ; sans variété centrale |
| LX-25 | `hopf_spectral_condition` | condition spectrale seule (`a₂a₁ = a₀`, `0 < a₁`) ; g_H et ω_H `[PROP-NUM]` |
| LX-29 | `coupledField_aligned`, `isTrajectoryOn_aligned` | `p.u = 0` ; modèle à deux copies défini dans Lean |

### 3.4 Objets non formalisés (absence constatée au commit gelé)

- non-commutativité des Kairos (livre I) ;
- g_ign ;
- prédicteur T*_lin ;
- cycle événementiel R2 ;
- fonction de Lyapunov \mathcal L, \widehat R, R_∞ (livre I, annexe B) ;
- application globale de réponse \mathcal R^{𝔅,𝔯} (annexes G, K).

## 4. A-G02-15 : comparaison avec `quad_cancel` (pour arbitrage scientifique distinct)

**Textes comparés :**
- manuscrit, annexe D § « Développement au second ordre » (l. 648–811), livre II l. 482–492, annexe F l. 333–340 ;
- Lean, `IWS/AnnexD/QuadraticTerm.lean` au commit gelé : `quad_cancel` l. 62, `c2` l. 69, `c2_eq_closed` l. 72, `c2_pos`, `hasDerivAt_deriv_xRes`, `isBigO_xRes`.

| Point | Manuscrit (état harmonisé) | Lean | Bilan [CTRL] |
|---|---|---|---|
| Conventions | A = √2α/β, B = √2w/β (l. 455) ; m_1 = m'(r_c), m_2 = m''(r_c), r_c = τ_ign (l. 446–452) ; δ = g − g_c | `A := √2 * α / β`, `B := √2 * w / β`, `m₂ := mparDeriv2 lam (tauIgn lam ζ)` ; `GxCrit = m'(τ_ign)·√2α/β` | **identiques** |
| Coefficients | a_g = m_1B, a_x = m_1A, a_{xx} = m_2A²/2 + ζ/3, a_{xg} = m_2AB, a_{gg} = m_2B²/2 | mêmes expressions ; le commentaire écrit `a₂` pour a_x | identiques ; écart de **notation** seulement (a₂ ↔ a_x, D-B4) |
| Ordre un | a_g + a_x c_1 = 0, c_1 = −B/A = −w/α | `hasDerivAt_xRes` : x_res'(g_c) = −w/α | identique |
| Ordre deux | c_2 = −(a_{xx}c_1² + a_{xg}c_1 + a_{gg})/a_x | `c2_eq_closed` : la même expression vaut `c2 = −ζc₁²/(3·GxCrit)` | **même formule** ; Lean en donne la forme close |
| Annulation | « Les trois contributions au numérateur valent approximativement 27,40, −52,31, 26,15. Elles s'annulent presque » ; « compensation entre trois contributions distinctes » (annexe D) ; « quasi-annulation … L'origine générale de cette compensation n'est pas encore établie » (livre II) ; « compensation de ses différentes contributions » (annexe F) | `quad_cancel` : si A c₁ + B = 0, alors (m₂A²/2 + ζ/3)c₁² + m₂ABc₁ + m₂B²/2 = ζc₁²/3. Les termes en m₂ forment (m₂/2)(Ac₁ + B)², nul **exactement** à l'ordre un. Seule l'hypothèse `h : A * c₁ + B = 0` est requise | **divergence d'énoncé** : identité algébrique exacte contre « presque » et « origine non établie ». Le numérateur vaut exactement ζc₁²/3 |
| Valeur | c_2 ≃ 0,3220 « à la précision retenue » | `c2_pos` (c₂ > 0 sous ζ > 0, w ≠ 0, α > 0, GxCrit < 0) ; 0,3220 `[PROP-NUM]` | [CTRL] recalcul D2 : ζc₁²/3 = 1,264879, m_1A = −3,92873, c₂ = 0,321955 → 0,3220 |
| Mécanisme | — | `hasDerivAt_deriv_xRes` : x_res''(g_c) = 2c₂ ; la norme de trace a une dérivée nulle en g_c le long de la branche, r'(g_c) = (√2/β)(αc₁ + w) = 0, ce qui élimine m'' | explication de l'annulation exacte |
| Reste et domaine | O((g − g_c)³) | `isBigO_xRes` : O(δ³), sous les hypothèses de `xRes` (0 ≤ λ, 1 < ζ(1+λ), ζ < 1, α, β, w > 0) | même ordre ; domaine explicite côté Lean |

**Conclusion à soumettre (aucune modification) :**
- La formule et la valeur de c₂ du manuscrit sont **justes**, et Lean les démontre.
- L'écart est d'**interprétation** :
  - les contributions en m₂ s'annulent **exactement**, en vertu de la relation d'ordre un A c₁ + B = 0 ;
  - le numérateur n'est pas une « quasi-annulation » de trois termes, c'est exactement ζc₁²/3 ;
  - la petitesse relative de c₂ vient du rapport ζc₁²/(3|m_1A|).
- Les énoncés qualitatifs à arbitrer sont : annexe D l. 793 et 819 ; livre II l. 488–490 (« origine générale … pas encore établie ») ; annexe F l. 337–340 ; les approximations 27,40 et −52,31 (recalcul 27,41 et −52,29).
- A-G02-15 reste **ouverte**. Une correction relèverait d'un arbitrage scientifique distinct.

## 5. Documentation Lean : écarts recensés (constats ; propositions séparées du code)

| Écart | Constat [CTRL] | Fonction examinée | Proposition (non appliquée, à valider séparément) |
|---|---|---|---|
| Copies `tex/` (annexes A–L) | Ajoutées au commit `4bebae9` (23/09/2026) ; aucun de leurs contenus n'apparaît dans l'historique du dépôt IWS, qui commence le 27/11/2026 : antérieures à `g0-baseline`, dont elles diffèrent (par exemple 530, 824 et 896 lignes pour A, C, D) | **Version de référence de la formalisation** : le README (l. 4, 176, 222) déclare suivre « pas à pas la dérivation des sources `.tex` (`tex/`) » et renvoie à leurs sections | **ne pas écraser ni synchroniser** : une synchronisation romprait la traçabilité de la certification. Ajouter une note datée dans le README : instantané de référence, sans équivalent versionné dans IWS ; correspondance avec le corpus harmonisé par `lean_crosswalk.csv` (commit IWS indiqué) |
| README, seuil de compétition (l. 239, 242–244) | Décrit le manuscrit comme écrivant `min_{x>0}`. Depuis L5 (A-G02-16), le manuscrit emploie ζ_inf(k) et l'énoncé d'existence de Lean | historique de la correction | conserver la mention comme historique et ajouter « corrigé dans le manuscrit (G0.7, L5, commit `02edfd9`) » |
| Commentaire `QuadraticTerm.lean` l. 10–11 | `a₂ = m₁ A` désigne le coefficient noté a_x au manuscrit depuis L3 ; il est homonyme du a₂ de Routh–Hurwitz (`ForcedBranch.lean`) | docstring de module, sans effet sur les preuves | ajouter une précision (« a₂ du développement, noté a_x dans le manuscrit harmonisé ; distinct du a₂ de Routh–Hurwitz ») ; **aucun renommage** d'identifiant |

Aucune modification de preuve ni d'identifiant n'est proposée. Ces propositions relèvent de G0.8-d, après validation distincte.

## 6. Annexe G : constructions structurantes et couverture Lean [CTRL]

| Construction (annexe G) | Couverture | Élément Lean éventuel | Remarque |
|---|---|---|---|
| Monoïde des histoires \mathfrak M, concaténation | non formalisée | — | `HybridConcatenation` (`HybridContinuation.lean` l. 362) concatène des **segments d'exécution**, pas des histoires |
| Classe admissible 𝔅, continuations \mathcal H_0^{-1}𝔅 | non formalisée | — | — |
| Protocole, histoire de sonde | partiellement couverte | `IWS.AnnexD.Protocol := ℝ → ℝ`, `abruptProtocol` | protocole d'intensité de l'annexe D seulement |
| Exécution Exec_{\mathcal H}(X) | partiellement couverte | `HybridExecution`, `IsCaratheodoryExecution` | exécutions du noyau ; pas d'exécution indexée par une histoire générale |
| Résolution 𝔯, espace \mathcal Y_𝔯 | non formalisée | — | le type de sortie `Y` de `ContinuousSystem` (LeanForControl) est un paramètre générique, non une lecture |
| Lectures terminale τ_𝔯 et de chemin ω_𝔯, conditions O1–O4 | non formalisées | — | — |
| Lecture binaire « repos ou appropriation » | partiellement couverte | `HasAutonomousOmega`, `IsAppropriated` (ω-limites de Mathlib) | verdict d'appropriation formalisé comme définition ; pas comme résolution au sens de G |
| Réponse \mathcal R_X^𝔯(\mathcal H), application globale \mathcal R^{𝔅,𝔯} | non formalisées | — | (LX-36) |
| Équivalence ∼_{𝔅,𝔯}, quotient, congruence de Nerode, transport par préfixe | non formalisés | — | — |

**Aucune certification** des constructions observationnelles n'est déduite de celle du noyau dynamique. Aucune formalisation n'est engagée.

## 7. Contrôles [CTRL]

| Contrôle | Résultat |
|---|---|
| Références Git | vérifiées automatiquement à chaque exécution du générateur (`verifier_references`) : identifiants complets de 40 caractères, existence des deux commits, tag `annex-d-certified-v4.36.0` → `e9fb1a6728e4…`, commit IWS `23acd16f00b3…` ancêtre de la tête courante ; test avec deux références erronées refusées |
| Existence des identifiants | 51 noms, chacun déclaré **une seule fois** au commit gelé (`git grep`), fichier et ligne relevés |
| Objets et décisions | 36 objets présents dans le registre ; décisions présentes dans le journal G0.5 (anomalies A-G02 admises comme références) |
| Dimensions | statut et écart pris dans les listes validées ; « non formalisée » si et seulement si aucun élément Lean |
| Reproductibilité | `build_lean_crosswalk.py --check` : à jour ; test |
| Non-modification | `iws-lean` : HEAD `e9fb1a6`, `git status` vide ; corpus IWS inchangé (aucun manuscrit modifié) |
| Tests | 103 tests passent |

**Limites :**
- les signatures sont extraites jusqu'au premier `:=`, `where` ou `by` ; certaines sont tronquées à un `let` (par exemple `charCoeffs_jac_equilibrium`), le fichier et la ligne permettant la lecture complète ;
- les hypothèses listées sont les lieurs nommés `(h… : …)` et les classes d'instances ; les hypothèses implicites, structures de paramètres comprises, se lisent dans la signature.

## 8. Points soumis à validation avant G0.8-b

1. Le classement des 36 correspondances, en particulier :
   - LX-03 **indéterminée** (cascade K^*) ;
   - LX-22 « établie / divergence scientifique potentielle » (A-G02-15) ;
   - LX-02 « conditionnelle / notation seule ».
2. La conclusion du § 4 sur A-G02-15, à transmettre à un arbitrage scientifique distinct.
3. Les trois propositions documentaires du § 5, à traiter en G0.8-d sur validation distincte.
4. La couverture de l'annexe G (§ 6), base de G0.8-c.

## 9. Validation et clôture de G0.8-a (01/12/2026)

- **Inventaire validé :**
  - 36 correspondances, 59 lignes, 51 éléments Lean distincts (53 couples à élément Lean, § 2) ;
  - séparation entre certification antérieure et contrôles de G0.8 ;
  - références complètes, désormais vérifiées automatiquement.
- **Classements :**
  - LX-03 indéterminée : `cascadeState` n'est pas promu en identité avec K^* ;
  - LX-22 établie, avec divergence scientifique potentielle ;
  - LX-02 conditionnelle. [CTRL] Portée vérifiée : la ligne porte **exclusivement** sur la loi de réinitialisation, et « notation seule » est conservé ; la sélection et le domaine de déclenchement restent dans LX-01 (différence de portée), avec la restriction à C documentée ;
  - autres classements inchangés.
- **A-G02-15 :** conclusions validées pour transmission à un arbitrage scientifique distinct ; dossier préparé en G0.8-b (`G0_08_dossier_A-G02-15.md`) ; anomalie ouverte ; aucun manuscrit modifié.
- **Documentation Lean :**
  - les trois propositions sont validées pour préparation en G0.8-d ;
  - les copies `tex/` sont conservées intégralement, comme instantané de référence de la formalisation ;
  - aucun renommage, aucune modification de définition ni de preuve.
- **Annexe G :** périmètre de couverture validé ; couverture partielle des constructions sous-jacentes distinguée de la formalisation directe des objets observationnels ; aucune certification déduite ; aucune formalisation engagée.

## 10. G0.8-b — classement détaillé des écarts (01/12/2026 ; validé et clôturé, § 10.7)

Classement établi à partir de `lean_crosswalk.csv` (commit Lean `e9fb1a6728e4…`) et des constats documentaires. **Aucune intervention corrective** n'est engagée. G0.8-d n'est pas engagée.

### 10.1 Différences notationnelles (même objet, écritures différentes)

| Id | Correspondances | Manuscrit harmonisé | Lean | Traitement |
|---|---|---|---|---|
| EC-N1 | LX-10, LX-11, LX-12, LX-13, LX-20 | θ_D (diagonale, réduction scalaire), θ (dimension un ; annexe D), θ_1^* (points d'axe) | ϑ dans chacun de ces fichiers | documenté fichier par fichier (C9, D-A2) ; même nom ≠ même objet ; aucun renommage |
| EC-N2 | LX-15 | Λ_q(x;k), k = α/β | `LambdaQ lam k q x` | dérogation k conservée (D-B2) |
| EC-N3 | LX-02 | r_P P⁻ (général), r_P Θ (au seuil) | `rP * Θ` dans `jumpStep` | coïncidence sous P⁻ = Θ, acquise sur C ; statut conditionnel |
| EC-N4 | LX-22 | a_x (coefficient du développement) | commentaire `a₂ = m₁ A` (`QuadraticTerm.lean`) ; `GxCrit` | précision du commentaire en G0.8-d (EC-D3) |
| EC-N5 | LX-27 | \mathcal A_1 (livre II, depuis L2) | `IsAppropriated … (A₀ A₁)` | écriture alignée ; équivalence conditionnelle (R001, E6) |

### 10.2 Restrictions de portée (Lean démontre sous des conditions explicites ou un énoncé plus étroit)

| Id | Correspondance | Restriction |
|---|---|---|
| EC-P1 | LX-01 | garde par égalité P_i = Θ ; coïncidence avec P_i ≥ Θ sur C seulement (§ 3.1) |
| EC-P2 | LX-03 | cascade du noyau (`cascadeState`) contre application de cascade du volume II à granularité G_1 : correspondance **indéterminée** (X008 candidate) |
| EC-P3 | LX-05 | unicité pour les exécutions de Carathéodory, sur le domaine hybride valide |
| EC-P4 | LX-09 | invariance de Δ sous entrée uniforme, mesurable, bornée |
| EC-P5 | LX-12, LX-13 | hypothèse ϑ > 0 (variante ϑ < 0 séparée) ; restriction ϑ* > 0 avec forçage |
| EC-P6 | LX-17 | blocs à trace gelée (r fixé), pas une bifurcation du système complet |
| EC-P7 | LX-18 | extinction globale pour λ = 0 et ζ < 1 |
| EC-P8 | LX-21, LX-22 | branche résistante définie sous 0 ≤ λ, 1 < ζ(1+λ), ζ < 1, α, β, w > 0 ; décimales `[PROP-NUM]` |
| EC-P9 | LX-23 | « transcritique » au sens de la structure locale et de l'échange de stabilité, sans variété centrale |
| EC-P10 | LX-25 | condition spectrale de Hopf seule ; g_H, ω_H, transversalité et coefficient de Lyapunov non formalisés |
| EC-P11 | LX-29 | couplage mutuel avec p.u = 0, modèle à deux copies défini dans Lean |

Ces restrictions sont **déjà déclarées** dans le README de `iws-lean` ou visibles dans les signatures. Le manuscrit énonce les mêmes résultats sous ses propres hypothèses. Aucune extension du périmètre certifié n'est proposée.

### 10.3 Écarts documentaires (documentation, sans effet sur les énoncés)

| Id | Lieu | Constat | Traitement |
|---|---|---|---|
| EC-D1 | `iws-lean/tex/` | instantané de référence de la formalisation (commit `4bebae9`, 23/09/2026), antérieur à l'historique d'IWS et différent de `g0-baseline` | **conservé intégralement** ; note datée reliant l'instantané au manuscrit harmonisé, en G0.8-d |
| EC-D2 | README `iws-lean` l. 239, 242–244 | décrit le manuscrit comme écrivant `min_{x>0}` ; corrigé en L5 (A-G02-16) | actualisation documentaire en G0.8-d, en gardant l'historique |
| EC-D3 | `QuadraticTerm.lean` l. 10–11 (docstring) | `a₂` pour a_x, homonyme du a₂ de Routh–Hurwitz | précision du commentaire en G0.8-d ; aucun renommage, aucune preuve touchée |
| EC-D4 | README `iws-lean` (tableaux A, C, D) | renvois aux sections des copies `tex/`, et non au manuscrit harmonisé | couvert par la note EC-D1 ; le tableau `lean_crosswalk.csv` donne les sites harmonisés |
| EC-D5 | manuscrit, annexe D l. 2017–2019 | c₂ classé « complété numériquement », alors qu'il a une forme close démontrée (Lean) | relève du dossier A-G02-15 (§ 6) ; non modifié |

### 10.4 Divergences scientifiques

| Id | Correspondance | Objet | État |
|---|---|---|---|
| EC-S1 | LX-22 | A-G02-15 : annulation exacte des termes en m₂ (`quad_cancel`) contre « s'annulent presque », « origine non établie » ; décimales 27,40 et −52,31 | **ouverte** ; dossier `G0_08_dossier_A-G02-15.md` pour arbitrage distinct ; formule et valeur de c₂ exactes des deux côtés |
| EC-S2 | LX-30 | A-G02-16 : ζ_min défini par un minimum contre infimum `zetaInf` | **résolue en G0.7** (L5) : le manuscrit suit Lean ; ne subsiste que l'écart documentaire EC-D2 |

### 10.5 Non formalisé (sans écart, absence constatée)

- 6 objets : LX-31 à LX-36 ;
- les constructions observationnelles de l'annexe G (§ 6).

Pas d'écart à corriger : la formalisation éventuelle relève de travaux ultérieurs, hors G0.

### 10.6 Bilan G0.8-b

| Catégorie | Nombre | Correctif envisagé |
|---|---|---|
| Notationnelles | 5 | aucun (documentées) ; EC-N4 par la précision EC-D3 |
| Restrictions de portée | 11 | aucun (déclarées) |
| Documentaires | 5 | EC-D1 à EC-D3 en G0.8-d (validation distincte) ; EC-D4 couvert ; EC-D5 dans le dossier A-G02-15 |
| Scientifiques | 2 | EC-S1 : arbitrage distinct ; EC-S2 : résolue |

**Points soumis à validation :**
1. le classement des § 10.1 à 10.4 ;
2. le dossier A-G02-15, pour arbitrage scientifique distinct ;
3. l'engagement de G0.8-c (objets de l'annexe G) et la préparation de G0.8-d (EC-D1 à EC-D3), chacune après validation.

### 10.7 Validation et clôture de G0.8-b (01/12/2026)

- **Classement validé :** 23 écarts (5 notationnels, 11 de portée, 5 documentaires, 2 scientifiques).
  - Une **restriction du périmètre certifié** (Lean démontre moins ou sous des hypothèses explicites) est distinguée d'une **insuffisance éventuelle** d'un résultat du manuscrit. Les 11 écarts de portée relèvent de la première catégorie et ne mettent en cause aucun énoncé du manuscrit.
- **Ajustements de clôture de G0.8-a validés :** contrôles Git, conventions de décompte (53 couples et 51 éléments), séparation de LX-01 et LX-02.
- **LX-03** reste indéterminée.
- **A-G02-15 :** option **A15-2** retenue, consignée dans le journal et le dossier (§ 8). Statut « arbitrée, à appliquer » ; fiche d'application préparée en lot scientifique distinct (§ 11).

## 11. G0.8-c — constructions structurantes de l'annexe G (01/12/2026, lecture seule ; validé et clôturé, § 11.1)

**Périmètre :**
- les 18 objets `I.G.*` du registre ;
- les quatre résultats de l'annexe G (`lem:G-transport-prefixe`, `prop:G-congruence-nerode`, `prop:G-c-independance-quotient`, `prop:G-monotonie-observabilite`) ;
- l'application globale de réponse (S4, introduite dans l'annexe G en L5).

Sources Lean lues au commit `e9fb1a6728e4…`. Aucune formalisation n'est engagée, et ce recensement n'est pas un programme de certification.

**Trois niveaux de couverture :**
- **formalisation directe** : l'objet de l'annexe G lui-même ;
- **couverture partielle** par une construction sous-jacente, qui porte sur un cas particulier, un autre type ou un autre objet ;
- **absence**.

[CTRL] **Aucune formalisation directe** n'existe au commit gelé : `git grep` ne trouve ni histoire, ni monoïde d'épisodes, ni lecture, ni équivalence, ni quotient dans `IWS/` hors `Vendor`. Le type de sortie `Y` de `ContinuousSystem` (LeanForControl) est un paramètre générique, jamais instancié comme lecture.

| Objet ou résultat (annexe G) | Couverture | Construction Lean sous-jacente | Dépendance et limite |
|---|---|---|---|
| I.G.REALIZATION_SPACE (𝔛) | partielle | `ContinuousState N d` (noyau), `ℝ³` (systèmes réduits), `ℝ³ × ℝ³` (couplage) | types d'états de systèmes particuliers ; 𝔛 est un domaine déclaré de réalisations (S1), non formalisé |
| I.G.HISTORY_MONOID (\mathfrak M) | absente | — | `AnnexD.Protocol := ℝ → ℝ` est une intensité temporelle, non un mot d'épisodes : autre objet |
| I.G.ADMISSIBLE_CLASS, I.G.CLOSURE_LEVELS | absentes | — | — |
| I.G.COMPOSITION_CONVENTION (Φ_{H_1·H_2} = Φ_{H_2} ∘ Φ_{H_1}) | partielle | unicité des solutions (`eqOn_of_caratheodorySolutionOn_finite_horizon`, `exists_unique_caratheodoryExecution`) : propriété de flot du noyau | composition d'exécutions d'un système fixé ; pas d'action d'un monoïde d'histoires |
| I.G.EXECUTION_CONCATENATION (⌢) | partielle | section `HybridConcatenation` (`HybridContinuation.lean` l. 362–505), `IsCaratheodoryExecution`, `hybridDomain` | concaténation de **segments d'exécution hybride** du noyau ; l'axiome de G porte sur des exécutions indexées par des histoires |
| I.G.RESOLUTION, I.G.OBS_SPACE | absentes | — | — |
| I.G.TERMINAL_READING (τ_𝔯) | partielle (cas binaire de l'annexe D) | `HasAutonomousOmega`, `IsAppropriated` (ω-limites de Mathlib) | verdict d'appropriation défini, pas une résolution terminale au sens de G ; ancré sur l'état de référence (D-A1-COMPL, P3) |
| I.G.PATH_READING (ω_𝔯), I.G.OBSERVATION_CONDITIONS (O1–O4), I.G.RESOLUTION_REFINEMENT | absentes | — | — |
| réponse \mathcal R_X^𝔯(\mathcal H), application globale \mathcal R^{𝔅,𝔯} (S4) | absentes | — | LX-36 |
| I.G.OBS_EQUIVALENCE, I.G.QUOTIENT_SYSTEM (quotient d'observation, quotient de Nerode, système inverse) | absents | — | — |
| I.G.SUFFIX_TRANSPORT, `lem:G-transport-prefixe` | absents | — | — |
| `prop:G-congruence-nerode` | absente | — | — |
| I.G.COMPLEXITY_BUDGETS, `prop:G-c-independance-quotient`, `prop:G-monotonie-observabilite` | absents | `minExposure` (durée minimale, annexe D) | `minExposure` est une durée d'exposition minimale, sans lien établi avec les budgets d'histoires |
| I.G.SUFFICIENT_SUMMARY, I.G.OBSERVATIONAL_RELATIVITY | absents | — | — |

**Bilan :**
- 0 objet formalisé directement ;
- 4 objets partiellement couverts par des constructions sous-jacentes du noyau ou de l'annexe D (réalisations, composition, concaténation, lecture terminale binaire) ;
- les autres sont absents.

**Aucune certification** des constructions observationnelles n'est déduite de celle du noyau dynamique. Les théorèmes du noyau (existence, unicité, absence de Zénon) sont des **prérequis possibles** d'une formalisation future de \operatorname{Exec}_{\mathcal H}(X) pour le cas du noyau, sans en tenir lieu.

**Conventions de nommage observées** (pour mémoire, aucune proposition d'identifiant) :
- espaces de noms par annexe (`IWS.AnnexC`, `IWS.AnnexD`), et `IWS` pour le noyau ;
- prédicats en `Is…` et `Has…` ;
- théorèmes nommés selon l'usage de Mathlib (`exists_…`, `tendsto_…`, `…_iff`).

### 11.1 Validation et clôture de G0.8-c (01/12/2026)

- Recensement validé intégralement : 0 formalisation directe, 4 couvertures partielles, le reste absent.
- La distinction entre formalisation directe et couverture partielle par des constructions sous-jacentes est conservée.
- Aucune certification des objets observationnels n'est déduite des résultats sur le noyau.
- L'inventaire n'est pas élargi ; aucune formalisation n'est engagée.
- G0.8-c clôturée. G0.8-d non engagée.

## 12. Fiche d'application A-G02-15 (lot scientifique A15) — rédactions validées (§ 12.1)

**Fiche :**
- `notations/G08/lot_A15_redactionnel.yaml`, générée vers `notations/G08/lot_A15.yaml` par `apply_G07.py --lot A15 --fiche`. Le lot est isolé : série distincte de L1–L6, répertoire `notations/G08`, aucune application.
- Base : `29e1daa` (manuscrits identiques à `23acd16`).
- **7 sites pour les 6 passages** : le résumé des statuts de l'annexe D porte deux emplacements (A15-E06, E07).
- Chaque site documente : texte historique, texte cible, résultat Lean, hypothèses et domaine, conséquences, contrôles.

| Site | Passage | Résultat Lean | Contrôle |
|---|---|---|---|
| A15-E01 | annexe D l. 783–791 : table des contributions, rattachées à a_{xx}c_1², a_{xg}c_1, a_{gg} ; 27,40 → 27,41 ; −52,31 → −52,29 | aucun (valeurs numériques) | recalcul D2 : 27,412303 ; −52,294847 ; 26,147424 |
| A15-E02 | annexe D l. 793–801 : « Elles s'annulent presque » → identité A c₁ + B = 0, carré nul des termes en m₂, numérateur ζc₁²/3, forme close encadrée c₂ = −ζc₁²/(3m₁A) ; table présentée comme illustration ; évaluation c₂ ≃ 0,3220 ; limite explicite (ni ordres supérieurs, ni jacobien) | `quad_cancel`, `c2`, `c2_eq_closed`, `c2_pos`, `hasDerivAt_xRes` | identité développée symboliquement ; A c₁ + B = 0,0 ; parts en m₂ de somme nulle ; m₁A = −3,928740 ; c₂ = 0,321955 |
| A15-E03 | annexe D l. 819–821 : « compensation entre trois contributions » → c₂ modéré aux paramètres de référence parce que ζc₁²/(3\|m₁A\|) l'est ; valeur dépendant des paramètres | `c2_eq_closed`, `c2_pos` | aucune affirmation générale de petitesse |
| A15-E04 | livre II l. 490–492 : « quasi-annulation … origine non établie » → annulation exacte des contributions de m''(r_c), en vertu de la relation d'ordre un ; forme close établie à la section D.9 | `quad_cancel`, `c2_eq_closed` | renvoi résolu |
| A15-E05 | annexe F l. 337–340 : « compensation de ses différentes contributions » → valeur modérée aux paramètres de référence ; forme close (section D.9), contributions de m''(r_c) annulées exactement | `c2_eq_closed` | renvoi résolu ; table de l'annexe F inchangée |
| A15-E06 | annexe D, résumé des statuts (analytique) : « formule du terme quadratique » → « …, annulation exacte de ses contributions en m₂ et forme close » | `quad_cancel`, `c2_eq_closed` | — |
| A15-E07 | annexe D, résumé des statuts (numérique) : « coefficient quadratique 0,3220 » → « évaluation numérique du coefficient quadratique (forme close ci-dessus) c₂ ≃ 0,3220 » | `c2` (valeur `[PROP-NUM]`) | — |

**Hypothèses et domaine** (communs, § 5 du dossier) :
- identité : A c₁ + B = 0 seulement ;
- forme close : α, β > 0, m₁A ≠ 0 ;
- branche : 0 ≤ λ, 1 < ζ(1+λ), ζ < 1, α, β, w > 0 ; les paramètres de référence sont dans ce domaine.

**Contrôles de l'essai (copie hors dépôt, manuscrits non modifiés) :**
- fiche construite : textes « avant » uniques, variations de lignes conformes ; rétro-substitution exacte ;
- contrôle positif :
  - « s'annulent presque », « quasi-annulation », 27,40 et −52,31 : 0 ;
  - forme close encadrée : 1 ;
- compilation du volume I : codes 0 0 0 0, 308 pages, 0 erreur, 0 renvoi non résolu, overfull / underfull 2 / 8 (inchangés) ; 525 labels aux numéros identiques, 4 changent de page.

**Non engagé :** application aux manuscrits, en attente de validation des rédactions.

### 12.1 Validation des rédactions (01/12/2026)

- Sites E01 à E07 validés.
- **E01 [CTRL]** : la table donne les contributions **complètes** (a_{xx}c₁² ≃ 27,41 comprend le terme résiduel ζc₁²/3) ; E02 sépare explicitement les **parts en m₂** (26,15 ; −52,29 ; 26,15), de somme exactement nulle, et le **reste** ζc₁²/3 ≃ 1,2649. Réconciliation : 27,412303 = 26,147424 + 1,264879 ; −52,294847 = a_{xg}c₁ (entièrement en m₂) ; 26,147424 = a_{gg} (entièrement en m₂) ; somme des trois = 1,264879 = ζc₁²/3. Aucune somme comprenant le terme résiduel n'est présentée comme nulle : rédaction conservée.
- **Seul ajustement** (E02, +1 ligne) : la déduction A c₁ + B = 0 à partir de m₁(Ac₁ + B) = 0 explicite la condition a_x = m₁A ≠ 0, sous laquelle c₂ est défini (hypothèse `GxCrit ≠ 0` de `c2_eq_closed`). Ce n'est pas une hypothèse nouvelle : le manuscrit divise déjà par a_x.
- Contrôles positifs ajoutés : « compensation entre trois contributions » (annexe D), « compensation de ses différentes » (annexe F), « pas encore établie » (livre II) à 0 ; condition `m_1A\neq0` à 1.
- Validés : regroupement (m₂/2)(Ac₁ + B)² = 0 ; c₂ « modéré aux paramètres de référence », sans petitesse générale ; renvois à la section D.9 ; forme close parmi les résultats analytiques, évaluation parmi les résultats numériques ; restrictions (ordres supérieurs, jacobien) maintenues.

## 13. Application du lot A15 (01/12/2026 ; validée, § 13.1)

**Périmètre :**
- 7 sites appliqués par `apply_G07.py --lot A15 --appliquer` dans 3 fichiers du volume I : annexe D (5 sites), annexe F (1), livre II (1) ; 60 lignes ajoutées, 18 retirées ;
- lot scientifique indépendant de G0.7 et des propositions documentaires Lean (G0.8-d) ;
- aucune modification de Lean, des figures, des preuves compagnons, du volume II ni des dépôts connexes.

**Contrôles du lot** (`apply_G07.py --lot A15 --controler`, état contrôlé : arbre de travail) — conforme :
- application identique à la fiche, sans modification hors sites ; rétro-substitution exacte ;
- 20 motifs historiques à 0 ;
- formulations historiques à 0 : « s'annulent presque », « compensation entre trois contributions », 27{,}40, −52{,}31 (annexe D) ; « quasi-annulation », « pas encore établie » (livre II) ; « compensation de ses différentes » (annexe F) ;
- forme close encadrée et condition `m_1A\neq0` : 1 chacune.

**Contrôle scientifique** (`audits/G0/G0_08_controls/a15_check.py`, Python standard ; sortie de référence `a15_check_output.txt`, rejouée à l'identique par `test_G08.LotA15`) — 45 / 45 conformes :
- *calculs rejoués* (fonctions du recalcul D2) : a_{xx}c₁² = 27,412303 = 26,147424 (part en m₂) + 1,264879 (ζc₁²/3) ; a_{xg}c₁ = −52,294847 ; a_{gg} = 26,147424 ; parts en m₂ de somme nulle ; somme des trois = ζc₁²/3 ; m₁A = −3,928740 ; c₂ = 0,321955 ; formule complète = forme close ; chaque arrondi du texte (27,41 ; −52,29 ; 26,15 ; 1,2649 ; −3,9287 ; 0,3220) retrouvé dans l'annexe D ;
- *identités exactes* (arithmétique rationnelle, 200 points) : regroupement (m₂/2)(Ac₁ + B)² ; N = ζc₁²/3 sous Ac₁ + B = 0 ; −N/(m₁A) = −ζc₁²/(3m₁A) ;
- *Lean* (`QuadraticTerm.lean` lu au commit `e9fb1a6728e4…`, sans `sorry`) : énoncés de `quad_cancel`, `c2`, `c2_eq_closed` (α > 0, β > 0, GxCrit ≠ 0) et `c2_pos` (ζ > 0, w ≠ 0, α > 0, GxCrit < 0) conformes aux expressions du texte ;
- *domaines* : paramètres de référence dans le domaine de `xRes`, de `c2_eq_closed` et de `c2_pos` (m₁A < 0, donc c₂ > 0). Le texte n'invoque `c2_pos` hors de ce domaine nulle part : il n'affirme pas le signe de c₂ en général ;
- *texte* : aucune affirmation d'indépendance vis-à-vis de m₂ ni de petitesse générale ; restriction (ordres supérieurs, jacobien) présente.

**Compilation intégrale** (pdflatex, `SOURCE_DATE_EPOCH` fixé ; état avant = `8c7ac39`, état après = arbre de travail, copies hors dépôt) :

| | Volume I avant | Volume I après | Volume II |
|---|---|---|---|
| Codes de retour | 0 0 0 0 | 0 0 0 0 | 0 0 0 (avant et après) |
| Pages | 308 | **309** | inchangé ; PDF et `.aux` identiques octet pour octet |
| Erreurs ; renvois ou citations non définis ; labels multiples | 0 ; 0 ; 0 | 0 ; 0 ; 0 | 0 |
| Overfull / Underfull | 2 / 8 | 2 / 8 | 0 |
| Labels | 525 | 525, numéros identiques | 19 identiques |

- **Pagination :** 255 labels avancent d'une page, de la section D.10 (`annexe-resistance-marginalite`, p. 189 → 190) à `annexe-L-notations` (p. 296 → 297) ; décalage uniforme de +1. La section corrigée (D.9) déborde d'une page. Aucune compensation de mise en page.
- L'essai préalable (§ 12, sans la ligne m₁A ≠ 0) restait à 308 pages : la ligne ajoutée en E02 fait franchir le saut de page.
- **Rendu vérifié** (extraction du PDF) : renvois « à la section D.9 » résolus dans le livre II et l'annexe F ; forme close encadrée ; résumé des statuts (forme close parmi les résultats analytiques, c₂ ≃ 0,3220 parmi les résultats numériques).

**Non-régression :**
- 103 tests unitaires passent ; `lean_crosswalk.csv` à jour ; `etat_G07` à jour (29 / 29) ; `audit_G07.py` et `zeta_inf_check.py` conformes ; 0 fichier de figure modifié ;
- lots L1–L6 conformes sur leurs états de clôture respectifs (`c163919`, `ee610fc`, `86589f0`, `e9cd7a7`, `02edfd9`, `23acd16`) ; fiches L1–L6 régénérées à l'identique ;
- **correctif d'outil** : L6, dernier lot de sa série, était contrôlé sur l'arbre de travail et signalait les fichiers d'A15 comme « hors fiche ». Son état de clôture est désormais déclaré explicitement (`cloture` = `23acd16`, clôture de G0.7), et exclu de l'instantané de configuration des fiches : les fiches et états de clôture de G0.7 ne sont pas réécrits ;
- iws-lean propre à `e9fb1a6`.

**Statut (avant validation) :** A-G02-15 restait « arbitrée, à appliquer » jusqu'à validation des contrôles d'application.

**Passage à « corrigée » préparé** (à consigner après validation, dans `RESERVES.md`, le journal et le dossier) : « **corrigée en G0.8 (lot A15, <commit>)** : six passages réécrits (7 sites ; annexe D, annexe F, livre II) ; identité A c₁ + B = 0, annulation exacte des termes en m₂, forme close c₂ = −ζc₁²/(3m₁A) (Lean : `quad_cancel`, `c2_eq_closed`) ; table conservée comme illustration (27,41 ; −52,29 ; 26,15) ; aucune extrapolation (ordres supérieurs, jacobien, petitesse générale) ; `a15_check.py` conforme ».

### 13.1 Validation et clôture du lot A15 (01/12/2026)

- Sept sites appliqués et contrôles du § 13 validés intégralement ; explicitation de a_x = m₁A ≠ 0 validée ; réconciliation des contributions et distinction entre annulation exacte et terme résiduel validées ; restrictions (ordres supérieurs, jacobien, domaine de `c2_pos`) maintenues.
- Variation de pagination du volume I acceptée sans compensation. Correctif du contrôle de L6 (état de clôture `23acd16`) validé ; références historiques et fiches de G0.7 inchangées.
- Commit scientifique indépendant : `3bb8103`. **A-G02-15 : corrigée** (`RESERVES.md`, journal `A-G02-15-ARB`, champ `application`).
- **LX-22** : le diagnostic historique (« établie / divergence scientifique potentielle », à l'état IWS `23acd16`) est conservé dans les dimensions du tableau ; la nouvelle colonne `resolution` de `lean_crosswalk.csv` indique sa résolution dans le manuscrit courant (écart scientifique courant : aucun ; reste la notation a₂ ↔ a_x, EC-N4 et EC-D3). EC-S1 (§ 10.4) est de même résolu par A15, le constat restant inchangé ci-dessus.

## 14. G0.8-d — actualisations documentaires iws-lean (01/12/2026 ; différentiel validé, complété par la précision sur `c2_pos`, § 15)

**Cadre :**
- actualisations validées en G0.8-a (§ 5, § 9) et G0.8-b (EC-D1 à EC-D3), complétées par la mention de l'intégration d'A15 ;
- différentiel rédigé sur une copie exportée du commit gelé (`git archive`) ; `iws-lean` n'est pas modifié (arbre propre à `e9fb1a6`) ;
- le commit `e9fb1a6` et le tag `annex-d-certified-v4.36.0` restent la référence de la certification historique ; une application future serait un commit documentaire distinct, postérieur, sans déplacement du tag ;
- les actualisations sont documentaires : elles ne changent pas le périmètre des résultats certifiés.

**Différentiel proposé :** `audits/G0/G0_08_lean_doc/iws-lean_G08d.patch` (2 fichiers, ajouts seulement).

| Point | Fichier | Contenu |
|---|---|---|
| Note datée sur les copies `tex/` (EC-D1, EC-D4) | `README.md`, nouvelle section après l'introduction | instantané de référence (commit `4bebae9`, 23/09/2026), conservé et non synchronisé ; sans équivalent versionné dans IWS, différent de `g0-baseline` |
| Référence de certification | même section | `e9fb1a6` / tag inchangés ; la note ne modifie aucun énoncé ni le périmètre certifié |
| Raccord historique ↔ harmonisé | même section | renvoi à `notations/lean_crosswalk.csv` (état IWS `23acd16` contre `e9fb1a6`, colonne `resolution`) plutôt qu'aux lignes des copies `tex/` |
| ζ_min / ζ_inf (EC-D2) | `README.md`, « Écarts et corrections signalés » | constat historique conservé ; ajout : corrigé dans le manuscrit harmonisé (G0.7, L5, `02edfd9`) |
| a₂ / a_x (EC-D3, EC-N4) | `QuadraticTerm.lean`, docstring de module | a₂ = m₁A = `GxCrit`, noté a_x dans le manuscrit harmonisé ; distinct du a₂ de Routh–Hurwitz ; aucun renommage |
| Intégration d'A15 | `README.md`, « Écarts et corrections signalés » | la copie `tex/` présente l'annulation comme approchée (« They almost cancel ») ; `quad_cancel` / `c2_eq_closed` ; intégration au manuscrit harmonisé (G0.8, A15, `3bb8103`) ; 0.3220 reste `[PROP-NUM]` |

**Contrôle d'invariance formelle** (`audits/G0/G0_08_controls/lean_doc_check.py` ; sortie `lean_doc_check_output.txt` ; tests `test_G08.DocumentationLeanG08d`) — conforme :
- références : HEAD = `e9fb1a6`, tag correct, arbre propre ;
- périmètre : `README.md` et `IWS/AnnexD/QuadraticTerm.lean` seulement ; rien dans `tex/` ; aucune création ni suppression ; application au commit gelé sans décalage ;
- ajout pur : aucun contenu retiré (le seul paragraphe modifié du README est prolongé, non réécrit) ;
- `QuadraticTerm.lean` : lexèmes hors commentaires identiques ; 14 déclarations identiques (nature, nom, ordre) ; aucun délimiteur de commentaire ajouté ;
- les détecteurs sont eux-mêmes testés (un changement de code est détecté, un changement de commentaire ne l'est pas).
- **À rejouer lors de l'application effective** (non fait ici, `iws-lean` n'étant pas modifié) : `lake build` et bilan des axiomes (905 théorèmes, 3 axiomes standard, sans `sorryAx`), inchangés attendus.

**Constats soumis à décision (non inclus dans le différentiel) :**
- La docstring de `QuadraticTerm.lean` (« Elle est strictement positive (`c2_pos`) ») et la ligne D10 du README (« c₂ = −ζc₁²/(3m₁A) > 0 ») n'indiquent pas les hypothèses de `c2_pos` (ζ > 0, w ≠ 0, α > 0, `GxCrit` < 0). Une précision documentaire du même type est possible ; elle n'entre pas dans les actualisations validées et n'est donc pas proposée d'office.
- Les commits IWS cités (`02edfd9`, `3bb8103`, `23acd16`) appartiennent à la branche `harmonisation/g0`, non fusionnée dans `main` ; la note l'indique.

**Non engagé :** application à `iws-lean` (en attente de validation), G0.9.

## 15. G0.8-d — validation, précision sur `c2_pos` et application (01/12/2026 ; validée et clôturée, § 15.1)

**Validation :** différentiel du § 14 validé ; copies `tex/` (provenance, fonction d'instantané) préservées ; `e9fb1a6` et le tag `annex-d-certified-v4.36.0` maintenus comme références de certification ; raccords ζ_inf, a_x et A15 validés ; 0.3220 reste `[PROP-NUM]`, distinct du résultat analytique.

**Correction documentaire supplémentaire : hypothèses de `c2_pos`.** Signature lue au commit gelé (`QuadraticTerm.lean` l. 88) : `c2_pos (hζ : 0 < ζ) (hw : w ≠ 0) (hα : 0 < α) (hGx : GxCrit lam α β ζ < 0)`. Trois mentions documentaires étaient incomplètes ou inconditionnelles :

| Lieu (commit gelé) | Texte historique | Texte actualisé |
|---|---|---|
| README l. 230 (D10) | « forme close `c₂ = -ζc₁²/(3m₁A) > 0` » | `quad_cancel` (identité sous la seule hypothèse `A c₁ + B = 0`) ; `c2_eq_closed` (sous `α > 0`, `β > 0`, `GxCrit ≠ 0`) ; `c₂ > 0` sous `ζ > 0`, `w ≠ 0`, `α > 0`, `GxCrit < 0` (`c2_pos`) |
| `QuadraticTerm.lean` l. 15–17 (docstring de module) | « Elle est strictement positive (`c2_pos`) » | trois puces distinctes : portées de `quad_cancel`, `c2_eq_closed`, `c2_pos`, avec leurs hypothèses exactes |
| `QuadraticTerm.lean` l. 87 (docstring de `c2_pos`) | « (pour `ζ > 0`, `w ≠ 0` et `∂ₓG < 0`) » : `α > 0` omis | « sous `ζ > 0`, `w ≠ 0`, `α > 0` et `GxCrit < 0` (`∂ₓG < 0` au point critique) » |

C'est une correction **documentaire** : les hypothèses du théorème ne sont ni modifiées ni affaiblies, et le code Lean ne présente aucune nouvelle divergence scientifique (le théorème a toujours porté ses quatre hypothèses ; seule la documentation était incomplète).

**Différentiel appliqué** (`audits/G0/G0_08_lean_doc/iws-lean_G08d.patch`) :
- branche dédiée `g0.8-d/documentation` d'iws-lean, créée depuis `e9fb1a6` ; **non committée** ; `main` et le tag inchangés (tag → `e9fb1a6`) ;
- 2 fichiers, 45 lignes ajoutées, 6 retirées : `README.md` (note datée, ζ_inf, A15, ligne D10) ; `IWS/AnnexD/QuadraticTerm.lean` (docstring de module et docstring de `c2_pos` uniquement) ;
- les 6 lignes retirées sont exactement les remplacements déclarés dans `lean_doc_check.py` (README : ligne D10, fin de la puce ζ_min prolongée ; Lean : 3 lignes de docstring de module, docstring de `c2_pos`).

**Contrôles exécutés en G0.8-d** [CTRL] (nouvellement exécutés) :

| Contrôle | Résultat |
|---|---|
| `lean_doc_check.py` sur copie isolée (avant application) | conforme |
| `lean_doc_check.py --applique` (état de la branche ; sortie `lean_doc_check_output.txt`) | conforme, 29 / 29 : fichiers modifiés = différentiel ; contenu = résultat exact du patch ; lexèmes hors commentaires, 14 déclarations et signatures de `QuadraticTerm.lean` identiques ; hypothèses de `c2_pos` transcrites conformément à la signature ; aucune affirmation inconditionnelle subsistante ; tag inchangé |
| Intégrité de `tex/` | arbre git `tex/` identique au commit gelé (empreinte), aucun fichier modifié ni ajouté |
| Compilation `lake build` (Lean v4.36.0, mathlib v4.36.0, environnement de référence de la certification) | réussie, 6650 tâches ; seuls `IWS.AnnexD.QuadraticTerm` et `IWS` recompilés ; messages de `QuadraticTerm.lean` identiques à ceux de l'état gelé (hors positions), 0 avertissement ; 604 avertissements rejoués des autres modules (imports hors système de modules, nom déprécié), non touchés (`build_G08d.txt`) |
| Audit des axiomes, `scripts/AuditAxioms.lean` (même script et même périmètre que la certification) | **905 théorèmes IWS audités ; axiomes {Quot.sound, Classical.choice, propext} ; aucun `sorryAx`** ; ligne identique à `audits/AuditAxioms-lean-4.36.0.txt` (`audit_axiomes_G08d.txt`) |
| Audit ciblé (`AuditCible.lean`) | `quad_cancel`, `c2_eq_closed`, `c2_pos`, `isBigO_xRes`, `hasDerivAt_deriv_xRes` : trois axiomes standard |
| Recherche textuelle `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `@[extern]` dans `IWS/` | 0 |
| Tableau de correspondance (`build_lean_crosswalk.py --check`) | à jour (lecture au commit gelé ; indépendant de la branche) |
| Non-régression IWS | 106 tests ; lots L1–L6 et A15 conformes sur leurs références ; `etat_G07` 29 / 29 ; `audit_G07.py` ; `a15_check.py` identique à sa sortie de référence |

**Résultats historiques reportés, non réexécutés :** certifications des annexes A et C (tags `annex-a-certified-v4.33.1`, `annex-c-certified-v4.36.0`) ; audit ciblé historique de l'extinction et des théorèmes principaux de l'annexe D (`audits/AuditAxioms-lean-4.36.0.txt`, au-delà des cinq théorèmes ci-dessus) ; audit LeanForControl (`AuditLeanForControl-lean-4.36.0.txt`).

**Réconciliation des décomptes (R-G0-08)** [CTRL] — ventilation par module (`Ventilation.lean`, même filtre que l'audit ; `ventilation_G08d.txt`) :

| Famille (README) | README | Recompté | Modules |
|---|---|---|---|
| Annexe A | 438 | 438 | `IWS.Core.*` (400) + `IWS.Vendor.*` (38) |
| Interopérabilité | 14 | 14 | `IWS.Interop.LeanForControl` |
| Analyse spectrale | 35 | 35 | `BlockDiagonalization` 9, `Companion2` 5, `RouthHurwitz` 12, `RouthHurwitzConverse` 9 |
| Linéarisation et Chetaev locaux | 12 | 12 | `LocalLinearization` 8, `LocalChetaev` 4 |
| Unicité et troncature génériques + Annexe C (`tanh` compris) | 2 + 276 = 278 | 278 | `IWS.AnnexC.*` 266, `Tanh` 9, `ODEUniqueness` 1, `SymmetricSpectrum` 2 (répartition interne des 3 derniers non déterminable depuis le README) |
| Annexe D (`tanhc`, Hopf, Taylor compris) | **124** | **128** | `IWS.AnnexD.*` 112, `Tanhc` 12, `HopfSpectral` 3, `TaylorBigO` 1 |
| **Total** | 901 (somme) / 905 (annoncé) | **905** | |

**Cause** [CONSTAT] : le commit `e9fb1a6` a ajouté 4 théorèmes (`isBigO_tanhc`, `isBigO_pow_succ_of_hasDerivAt`, `marginality_expansion`, `isBigO_xRes`) et porté le total de 901 à 905, sans relever la part de l'annexe D (124 au lieu de 128). Le total certifié (905) est exact et reproduit ; seule la ventilation documentaire est en retard de 4. **Aucune correction n'est faite** (hors des actualisations validées) : proposition de report (README : 124 → 128), soumise à décision.

**Non engagé :** fusion dans `main` (exclue), déplacement du tag (exclu), G0.9.

### 15.1 Validation, versionnement et clôture de G0.8-d (01/12/2026)

- Différentiel documentaire, explicitation des hypothèses de `quad_cancel`, `c2_eq_closed` et `c2_pos`, contrôles documentaires (29 / 29 sur l'arbre de travail), compilation et bilan des axiomes **validés**. Il est pris acte de 905 théorèmes audités, des trois axiomes standard et de l'absence de `sorryAx`. Les contrôles rejoués et les certifications historiques reportées restent distingués (ci-dessus). Les avertissements des modules non modifiés ne sont pas traités.
- **Commit documentaire iws-lean : `5aac567b173f3f8cc7ce870b3553f19775cb4446`** (branche `g0.8-d/documentation`, poussée sur `origin`) ; parent unique `e9fb1a6` ; 2 fichiers (`README.md`, `IWS/AnnexD/QuadraticTerm.lean`). `main` (local et distant) et le tag `annex-d-certified-v4.36.0` (local et distant) désignent toujours `e9fb1a6`, qui reste la référence historique de certification. Aucun nouveau tag créé. Arbre de travail d'iws-lean propre.
- `lean_doc_check.py --applique` rejoué sur le commit documentaire (lu par `git show`, indépendamment de l'arbre de travail) : **conforme, 30 / 30** (parent unique, tête de branche locale et distante, `main` inchangé, fichiers et contenus exacts, `tex/` identique ; sortie `lean_doc_check_output.txt`).
- **R-G0-08** : explication validée ; le sous-total de l'annexe D doit passer de 124 à 128 ; correction documentaire reportée à G0.9 ; statut **« cause identifiée, correction à appliquer »** ; clôture après correction et contrôle des décomptes.
- G0.8-d clôturée.

## 16. Synthèse de clôture de G0.8 (validée, § 16.1)

**Livrables :** plan (`G0_08_lean_plan.md`) ; inventaire et tableau de correspondance (`lean_crosswalk_source.yaml`, `lean_crosswalk.csv`, 36 correspondances, 59 lignes, colonne `resolution`) ; ce rapport ; dossier A-G02-15 ; lot A15 (`notations/G08/`) ; contrôles (`a15_check.py`, `lean_doc_check.py`) ; différentiel iws-lean et résultats (`G0_08_lean_doc/`).

| Sous-phase | Résultat | Référence |
|---|---|---|
| G0.8-a | inventaire en lecture seule ; références Git vérifiées automatiquement | `88cfb75` |
| G0.8-b | 23 écarts classés (5 notationnels, 11 de portée, 5 documentaires, 2 scientifiques) ; A-G02-15 arbitrée (A15-2) | `29e1daa` |
| G0.8-c | annexe G : 0 formalisation directe, 4 couvertures partielles, le reste absent ; aucune certification déduite | `8c7ac39` |
| Lot A15 | A-G02-15 corrigée (7 sites) ; LX-22 résolue, diagnostic historique conservé | `3bb8103`, `8f6d8d0` |
| G0.8-d | actualisations documentaires iws-lean (5 points + `c2_pos`) ; compilation et audit des axiomes reproduits (905, 3 axiomes standard) | iws-lean `5aac567` (branche `g0.8-d/documentation`) ; IWS : commit de clôture de G0.8 |

**État du raccord Lean :** la certification historique (`e9fb1a6`, tag) est inchangée ; aucun énoncé, définition, signature ni preuve modifiés ; périmètre certifié non étendu. Divergences scientifiques : 2 constatées, 2 résolues dans le manuscrit courant (EC-S1 / A-G02-15 par A15 ; EC-S2 / A-G02-16 en G0.7), constats historiques conservés ; LX-03 reste indéterminée (`cascadeState` non promu en identité avec K^\*). Restrictions de portée (11) documentées, sans insuffisance du manuscrit. Annexe G non formalisée (hors périmètre de G0).

**Reports proposés vers G0.9** (à valider ; G0.9 non ouverte) :
1. audit final prévu par le plan (§ 13 de `PLAN_G0.md`) : couverture, motifs interdits, références, intervolumes, compilation et figures sur les sources finales ;
2. contrôle éditorial de l'annexe H l. 816 (report de G0.7) ;
3. R-G0-08 : ventilation du README Lean (124 → 128), correction documentaire validée dans son principe, à appliquer (iws-lean) puis à contrôler ;
4. raccord Lean : référencer l'état final du manuscrit (après G0.9) dans `lean_crosswalk.csv` et, au début de G, la version `iws-notations-v1.0` dans Lean ;
5. réserves maintenues à classer (bloquantes / non bloquantes / hors périmètre) : R-G0-04 à 07, R-G0-14 à 24, LX-03 ;
6. sort de la branche `g0.8-d/documentation` d'iws-lean et des branches `harmonisation/g0` (aucune fusion sans décision explicite).

### 16.1 Validation de la clôture de G0.8 (01/12/2026)

- Synthèse validée, références effectives intégrées : IWS `88cfb75`, `29e1daa`, `8c7ac39`, `3bb8103`, `8f6d8d0` et commit de clôture de G0.8 ; iws-lean `5aac567b173f3f8cc7ce870b3553f19775cb4446`.
- Tableau de correspondance historique conservé (état IWS `23acd16` contre `e9fb1a6`), avec ses informations de résolution (colonne `resolution`).
- Restrictions de portée (11) maintenues ; objets non formalisés et correspondances indéterminées (LX-03) dans leurs statuts ; périmètre certifié non étendu.
- **G0.8 clôturée.** Les six reports ci-dessus sont repris dans le plan de G0.9 (`G0_09_plan.md`, soumis à validation). G0.9 n'est pas ouverte.

