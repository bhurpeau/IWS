# CS0 — Résultats numériques et effet des corrections

Statut : **validé** (validation de CS0, 8 décembre 2026 ; arbitrages : `CS0_conception.md`, § 9). **Aucune simulation n'est lancée en CS0.** Aucune observation numérique n'est
promue au rang de théorème. Sources : annexe F, livres I–II, annexes B–E, README IWS-Lean § 7.3.

## 1. Classement

Catégories : **I** inchangé ; **A** désormais appuyé (en partie) par une démonstration analytique ;
**F** nouvelle formulation nécessaire ; **V** reproductibilité à vérifier ; **X** nouvelle
expérimentation éventuellement nécessaire (non engagée).

| Résultat | Site | Cat. | Motif |
|---|---|---|---|
| Déficits de `(S)` (5,5·10³ ; 2,2·10³ ; 1,027 ; 1,12) ; « quelques pourcents » | B `annexe-energie-limites` ; livre I l. 1187–1189 | I, V | Inchangés par CN-B-ZR (qui porte sur `(Z_R^♯)`) ; la localisation « quelques pourcents » n'a pas de protocole cité dans F |
| Simulations bornées (régime `λ = 2`) | B ; livre I | I | La question ouverte demeure |
| Paysage autonome de C (racines, spectres) | C ; livre I l. 1437–1459 | I | Les théorèmes prennent les signes en hypothèse |
| Branche résistante : existence, signe, pente `−w/α` | livre II l. 405–460 ; F l. 228–310 | **A** | D5b, D6 : la continuation numérique devient un contrôle ; reformulation du statut (A-CS-05) |
| `c₁ = −2,1779`, `c₂ = 0,3220`, développement à 3`g_c` | livre II l. 482–494 ; D ; F l. 311–342 | I (déjà corrigés) | Forme close `c₂` intégrée (A15) ; valeur reste `[PROP-NUM]` |
| `g_H = 0,1285`, `ω_H ≃ 0,334`, transversalité, nature de Hopf | livre II l. 496–530 ; F | I, F | Seule la condition spectrale est démontrée ; harmoniser « signature spectrale » |
| `g_ign ≃ 0,0556`, hiérarchie `g_c < g_ign < g_H` | livre II l. 531–620 ; fig:t2-trois-seuils | I | Déjà présentés comme numériques et dépendants du protocole |
| `ζ_min = 0,3986`, `0,3772`, `g_comp = 0,3757` | livre II l. 777–877 ; D | I (déjà vérifiés, G0.7) | Écrits en `ζ_inf` |
| `T*`, prédicteur `T*_lin`, fig:t2-duree-appropriation | livre II l. 669–776 ; D ; F l. 343–400 | I, F | Définitions certifiées (D9, `T* ∈ ℝ≥0∞`) ; préciser que `A` n'est pas qualifié d'attracteur (C10–C12) |
| `g_K = 0,03608` | livre II l. 1203, 1217 ; E | **A** (sens), I (valeur) | Trois caractérisations démontrées ; la valeur reste numérique |
| Existence du cycle R2 pour `g > g_K` | livre II l. 1096–1099 ; F l. 401–419 | **A** | E-E-cyc ; l'**attractivité** reste `[NUM]` |
| Période `Δ(g)` : « la solution positive » | F l. 407–419 | **F**, V | Unicité non démontrée (PD-E-𝓜) : préciser « une solution, celle retenue par le solveur » ; vérifier l'unicité numérique sur la plage explorée |
| `θ̄` : accord prédit / mesuré à `10⁻⁴` | livre II l. 1146–1157 ; F l. 420–445 | I, A | Formule analytique certifiée (`prop:E-trace-moyenne-R2`, E-E-bilan) ; mesures inchangées |
| `g_F = 0,0763` ; `μ_max(g_F) = 1` | livre II l. 1167 ; F l. 447–520 | **F**, V | PR-E-stab (repos périodique, non le cycle) ; PR-E-gF (un seul franchissement **observé**) ; contrôle possible par `det 𝓜 = r_V exp(−γ₀Δ − cγ₁κ_Qχ⁻/β)` et le critère de Jury `|tr 𝓜| < 1 + det 𝓜` (CS5, sur données existantes) |
| `g_F^{qs} = 0,0760` ; écart 0,4 % | livre II l. 1170–1185 ; F | F | Distinguer l'identité exacte `θ_ign = τ_ign/√2` de l'approximation quasi-statique (entrée 22) |
| `g_app^{R2} = 0,1632` ; `g_H^{R2} > 0,30` ; chaîne des seuils | livre II l. 1187–1241 ; F l. 1212–1262 | F | Marquer la chaîne `[NUM]` (PR-E-hier) ; ordre analytique ouvert |
| `0,0913` / `0,0863` (excès intégré) | E | I | Formule certifiée (E-E-int), valeurs numériques |
| Bandes de phase, amorçage, mémoire directionnelle, contrôles `[CTRL]` | livre II l. 1243–1756 ; F l. 521–1210 | I, V | Non affectés par les corrections ; reproductibilité à vérifier si des figures sont régénérées (R-G0-04/05) |
| Figures `figure_frontiere_reponse`, `figure_raccord_frontiere`, `figure_separabilite_budgets` | livre III | I (données), F (légendes) | Légendes : PD-J-switch, CN-L-arbre |
| Questions ouvertes de F (bords des bandes, rupture de la résistance pulsée…) | F l. 1308–1357 | F | Harmoniser avec les `[OUVERT]` de E (O-E-*) |

## 2. Synthèse

- **Appuyés par l'analyse** (cat. A) : branche résistante (qualitatif), existence du cycle R2,
  interprétation de `g_K`, formule de `θ̄`. Le texte doit séparer ce qui est démontré (qualitatif,
  existence) de ce qui reste mesuré (valeurs, attractivité).
- **À reformuler** (cat. F) : R2 (cycle / repos périodique, unicité, franchissement, chaîne des
  seuils), Hopf (spectral), appropriation (attracteur non qualifié).
- **À vérifier** (cat. V) : unicité numérique de `Δ(g)` ; cohérence des multiplicateurs avec la
  forme exacte du déterminant ; provenance des calculs « quelques pourcents ». Vérifications sur
  les fichiers de calcul existants (dépôts `IWS_1`, `IWS_minimality_package`) en CS5.
- **Nouvelle expérimentation** (cat. X) : aucune n'est nécessaire à la cohérence du manuscrit.
  Une exploration éventuelle de l'unicité du cycle ou de la monotonie de `ρ_sp` relèverait d'une
  réserve de recherche, hors CS.
