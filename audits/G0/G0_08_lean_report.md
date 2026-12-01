# G0.8 — Rapport de raccord documentaire avec Lean

**Phase G0.8-a : inventaire (01/12/2026, lecture seule) — validée et clôturée (§ 9).** G0.8-b : § 10 et dossier A-G02-15 séparé. G0.8-c et d ne sont pas engagées.

| Référence | Identifiant complet |
|---|---|
| IWS (corpus harmonisé) | `23acd16f00b3d86b1ad1973e7720682a12fbb1d6` |
| iws-lean (tag `annex-d-certified-v4.36.0`) | `e9fb1a6728e458ab14aee37560633c27c5dbea03` |

`iws-lean` a été lu uniquement par `git grep` et `git show` au commit gelé. Il n'a été ni modifié ni recompilé, et son arbre de travail est propre avant comme après. Aucun manuscrit, aucune figure, aucune preuve compagnon ni aucun dépôt connexe n'est modifié.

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
