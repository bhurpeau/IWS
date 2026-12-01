# Dossier A-G02-15 — annulation des termes en m₂ dans le coefficient quadratique de la branche résistante

**Statut :** préparé en G0.8-b (01/12/2026) ; **arbitré le 01/12/2026 : option A15-2** (§ 8). A-G02-15 : **arbitrée, à appliquer** (ouverte jusqu'à application). Aucun manuscrit, aucun fichier Lean n'est modifié.

| Référence | Identifiant |
|---|---|
| Manuscrit harmonisé | IWS `88cfb75` (corpus de G0.7, état `23acd16f00b3d86b1ad1973e7720682a12fbb1d6` pour les manuscrits) |
| Formalisation | iws-lean `e9fb1a6728e458ab14aee37560633c27c5dbea03`, `IWS/AnnexD/QuadraticTerm.lean` |
| Recalculs | `audits/G0/G0_03_crosswalk/D2_resistant_branch_check.py` (sortie de référence reproduite à l'identique en L5) ; calcul ci-dessous en Python standard |

## 1. Cadre et conventions (identiques dans le manuscrit et dans Lean) [CTRL]

Annexe D, l. 440–455 et § « Développement au second ordre » (`annexe-resistance-second-ordre`, l. 651) :
- r_c = τ_ign ; m_1 = m'(r_c), m_2 = m''(r_c) ;
- A = √2α/β, B = √2w/β ; δ = g − g_c ;
- G(x, g) = a_g δ + a_x x + a_{xx} x² + a_{xg} xδ + a_{gg} δ² + O((|x| + |δ|)³) ;
- a_g = m_1B, a_x = m_1A, a_{xx} = m_2A²/2 + ζ/3, a_{xg} = m_2AB, a_{gg} = m_2B²/2.

Lean (`QuadraticTerm.lean`) : `A := √2 * α / β`, `B := √2 * w / β`, `m₂ := mparDeriv2 lam (tauIgn lam ζ)` ; `GxCrit = m'(τ_ign)·√2α/β` = a_x. Le commentaire de module écrit `a₂` pour a_x (écart de notation, EC-D3 du rapport).

## 2. Identité d'ordre un : A c₁ + B = 0

- Manuscrit : à l'ordre un, a_g + a_x c_1 = 0, donc m_1(B + A c_1) = 0, et c_1 = −B/A = −w/α (m_1 ≠ 0).
- Lean : `hasDerivAt_xRes` donne x_res'(g_c) = −w/α. Dans `c2_eq_closed`, l'égalité A c₁ + B = 0 est obtenue par calcul (`field_simp; ring`) à partir des définitions de A, B et c₁.
- [CTRL] Aux paramètres de référence : A c₁ + B = 0 à l'arrondi machine (0,0).

**Portée :** l'identité découle de la seule définition c₁ = −B/A. Elle vaut dès que A ≠ 0, quelles que soient les valeurs de m_1, m_2 et ζ. Elle traduit le fait que la norme de trace r = (√2/β)(α tanh x + g w) a une dérivée nulle en g_c le long de la branche : r'(g_c) = (√2/β)(αc₁ + w) = 0 (commentaire de `QuadraticTerm.lean`).

## 3. Annulation exacte des contributions en m₂ à l'ordre deux

Le numérateur de c_2 est N = a_{xx}c_1² + a_{xg}c_1 + a_{gg}. En séparant les termes en m_2 :

N = (m_2/2)(A²c_1² + 2ABc_1 + B²) + (ζ/3)c_1² = (m_2/2)(A c_1 + B)² + (ζ/3)c_1² = (ζ/3)c_1².

- **Lean :** `quad_cancel (m₂ A B ζ c₁) (h : A * c₁ + B = 0) : (m₂ * A ^ 2 / 2 + ζ / 3) * c₁ ^ 2 + m₂ * A * B * c₁ + m₂ * B ^ 2 / 2 = ζ * c₁ ^ 2 / 3`. Démontré pour tous réels, sous la seule hypothèse `h`.
- **[CTRL] Valeurs de référence** (ζ = 0,8, λ = 2, α = 0,45, β = 0,12, w = 0,98006) : r_c = 0,377964, m_1 = −0,740810, m_2 = 0,392000.

  | Terme | Valeur | dont m_2 | dont ζ/3 |
  |---|---|---|---|
  | a_{xx}c_1² | 27,412303 | 26,147424 | 1,264879 |
  | a_{xg}c_1 | −52,294847 | −52,294847 | 0 |
  | a_{gg} | 26,147424 | 26,147424 | 0 |
  | **N** | **1,264879** | **0** (exactement) | **1,264879** = ζc_1²/3 |

**Ce que l'annulation n'établit pas** (pas d'extrapolation) :
- elle porte sur la **combinaison** des termes en m_2 dans le **coefficient d'ordre deux le long de la branche** en g_c, et non sur une indépendance générale vis-à-vis de m_2 ;
- G et ses coefficients a_{xx}, a_{xg}, a_{gg} dépendent de m_2 ; les ordres supérieurs (c_3, reste O(δ³)), le jacobien le long de la branche et toute autre quantité ne sont pas couverts ;
- rien n'est affirmé hors du domaine de `xRes` (§ 5).

## 4. Forme close de c₂

c_2 = −N / a_x = −(ζ c_1²/3) / (m_1 A) = −ζ c_1² / (3 m_1 A).
- **Lean :**
  - `c2 lam α β ζ w := -(ζ * (-w / α) ^ 2) / (3 * GxCrit lam α β ζ)` ;
  - `c2_eq_closed` (hypothèses α > 0, β > 0, GxCrit ≠ 0) : la formule du manuscrit égale `c2` ;
  - `c2_pos` (ζ > 0, w ≠ 0, α > 0, GxCrit < 0) : c₂ > 0 ;
  - `hasDerivAt_deriv_xRes` : x_res''(g_c) = 2c₂.
- **[CTRL]** m_1A = −3,928740 ; c_2 = 1,264879 / 3,928740 = **0,321955**, soit 0,3220 au manuscrit. La valeur 0,3220 reste `[PROP-NUM]` côté Lean.
- **Lecture :** la petitesse relative de c_2 vient du rapport ζc_1²/(3|m_1A|), et non d'une quasi-compensation numérique.

## 5. Hypothèses et domaine de validité

| Énoncé | Hypothèses |
|---|---|
| `quad_cancel` | aucune autre que A c₁ + B = 0 (identité algébrique sur ℝ) |
| `c2_eq_closed` | α > 0, β > 0, GxCrit ≠ 0 |
| `c2_pos` | ζ > 0, w ≠ 0, α > 0, GxCrit < 0 |
| `xRes`, `hasDerivAt_xRes`, `hasDerivAt_deriv_xRes`, `isBigO_xRes` | 0 ≤ λ, 1 < ζ(1+λ), ζ < 1, α > 0, β > 0, w > 0 ; reste O(δ³) au voisinage de g_c |
| Manuscrit | paramètres de référence (ζ = 0,8, λ = 2 : 1 < 2,4 et ζ < 1) ; développement local en δ |

Les paramètres de référence sont dans le domaine de `xRes`.

## 6. Passages concernés (manuscrit harmonisé, lignes de l'état courant)

| Lieu | Texte | Nature |
|---|---|---|
| annexe D l. 784–791 | « Les trois contributions au numérateur valent approximativement 27,40, −52,31, 26,15. » | valeurs approchées : recalcul 27,4123, −52,2948, 26,1474 |
| annexe D l. 793 | « Elles s'annulent presque. » | énoncé qualitatif inexact : les termes en m_2 s'annulent exactement, et la somme vaut ζc_1²/3 |
| annexe D l. 818–821 | « La quasi-linéarité de la branche ne vient donc pas d'un oubli du terme quadratique. Elle vient d'une compensation entre trois contributions distinctes. » | interprétation à arbitrer |
| livre II l. 490–492 | « La faible valeur du coefficient quadratique résulte d'une quasi-annulation entre trois contributions du développement. L'origine générale de cette compensation n'est pas encore établie. » | énoncé inexact : l'origine est l'identité A c₁ + B = 0 |
| annexe F l. 337–340 | « …de la faible valeur du terme quadratique après compensation de ses différentes contributions. » | interprétation à arbitrer |
| annexe D l. 2017–2019 (résumé des statuts) | « Résultats analytiques complétés numériquement : coefficient quadratique 0,3220 » | statut : c_2 a une forme close démontrée (Lean) ; seule la décimale est numérique |

**Corrections numériques associées** (non appliquées) :
- 27,40 → **27,41** ;
- −52,31 → **−52,29** ;
- 26,15 inchangé ;
- c_2 = 0,3220 inchangé.

Les valeurs a_{xx} = 5,77917, a_{xg} = 24,01147 et a_{gg} = 26,14742 (l. 768–780) sont confirmées.

## 7. Options pour l'arbitrage (indicatives, aucune n'est retenue)

| Option | Contenu | Nature |
|---|---|---|
| A15-1 | Réécrire les passages du § 6 : identité A c₁ + B = 0, annulation exacte des termes en m_2, numérateur ζc_1²/3, forme close c_2 = −ζc_1²/(3m_1A) ; corriger 27,40 et −52,31 ; renvoyer à la démonstration (Lean, `quad_cancel`, `c2_eq_closed`) | correction scientifique d'énoncé, sans hypothèse nouvelle |
| A15-2 | A15-1, en conservant la table numérique des trois contributions, présentée comme illustration de l'identité (26,15 − 52,29 + 26,15 = 0 pour les termes en m_2) | idem, avec présentation pédagogique |
| A15-3 | Corriger seulement les deux décimales et la phrase du livre II sur l'« origine non établie » | correction minimale ; laisse l'interprétation « quasi-annulation » |

Dans tous les cas, l'anomalie est indépendante de G0.7 (A-G02-15 exclue de L5) et relève d'un lot de correction scientifique à part. Lean n'est pas concerné, puisqu'il démontre déjà l'identité.

## 8. Décision (01/12/2026) : option A15-2

Consignée dans le journal (`notations/decisions_G05.yaml`, entrée `A-G02-15-ARB`) et dans `RESERVES.md`.

- **Réécriture complète** des six passages du § 6, avec **conservation de la table des contributions** comme illustration d'une identité démontrée, non d'une compensation numérique approximative.
- **Contenu à présenter :**
  - l'identité d'ordre un A c₁ + B = 0 ;
  - l'annulation algébrique exacte des contributions en m₂ au coefficient quadratique ;
  - la forme close démontrée c₂ = −ζc₁²/(3m₁A) ;
  - les expressions exactes, distinguées de leurs évaluations numériques.
- **Interdits :**
  - aucune indépendance générale de la branche résistante vis-à-vis de m₂ ;
  - aucune extrapolation aux ordres supérieurs ni au jacobien ;
  - aucune affirmation selon laquelle c₂ serait généralement petit.
- **Formulations à actualiser :** l'origine du phénomène et le statut de c₂, dans le périmètre démontré dans Lean.
- **Corrections numériques** 27,40 → 27,41 et −52,31 → −52,29 validées dans leur principe, après réconciliation : 27,41230 = a_{xx}c₁² ; −52,29485 = a_{xg}c₁.
- **Application :** lot scientifique distinct, rédactions présentées avant application ; aucun manuscrit modifié à ce stade.

## 9. Fiche d'application (préparée, non appliquée)

Lot scientifique distinct **A15** : `notations/G08/lot_A15_redactionnel.yaml` (7 sites pour les 6 passages ; texte historique, texte cible, résultat Lean, hypothèses et domaine, conséquences, contrôles), fiche générée `notations/G08/lot_A15.yaml`. Présentation détaillée : `G0_08_lean_report.md` § 12. Essai de compilation sur copie hors dépôt conforme ; manuscrits non modifiés ; A-G02-15 « arbitrée, à appliquer ».

**Rédactions validées le 01/12/2026** (rapport § 12.1). Seul ajustement : en A15-E02, la condition a_x = m₁A ≠ 0 (hypothèse `GxCrit ≠ 0` de `c2_eq_closed`) est explicitée dans la déduction de A c₁ + B = 0.

## 10. Application (01/12/2026 ; validée)

Lot A15 appliqué dans l'arbre de travail (7 sites, 3 fichiers du volume I) ; contrôles du lot et `audits/G0/G0_08_controls/a15_check.py` conformes ; compilation intégrale sans erreur (volume I : 309 pages, décalage uniforme d'une page après D.9 ; volume II identique). Détail : rapport § 13. A-G02-15 reste « arbitrée, à appliquer » jusqu'à validation ; le libellé « corrigée » est préparé (rapport § 13).
