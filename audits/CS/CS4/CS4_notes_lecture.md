# CS4 — notes de lecture (document de travail)

Base : `f362582` (fin de CS5, commit documentaire). Lecture intégrale, dans l'ordre du volume.

## main.tex — avant-propos, positionnement, conclusion générale

- M-01 (avant-propos) : statuts déclarés (définition, choix de modélisation, démontré, conditionnel, numérique, conjecture, interprétation) — à confronter aux marques effectivement utilisées.
- M-02 (positionnement, Nerode) : « sur le monoïde complet des continuations, l'équivalence en réponse est stable par préfixage » — vérifier la convention de composition des histoires dans G (stabilité par extension/continuation).
- M-03 (conclusion) : « La dépendance à l'histoire ne suffit pas, à elle seule, à démontrer une absence de finalité » — sens à vérifier contre le livre I (proposition sur la finalité ?) et le positionnement (« n'établit à elle seule ni apprentissage ni finalité »).
- M-04 (conclusion) : « mémoire directionnelle … singularité d'un partenaire » : cohérent avec F (mémoire vectorielle = direction projetée).

## TABLE_ENONCES

- T-01 : chapeau « rassemble les énoncés numérotés du corps et des annexes » ; livre I l.37 : « La table des énoncés applique cette taxonomie aux énoncés numérotés des annexes » — le corps y figure aussi (12 énoncés) : formulation du livre I incomplète (mineur).
- T-02 : prop:t2-rupture-hopf, objet « Perte de stabilité de la branche à g_H » [PROP-NUM] — à confronter au statut CS5 (P-AN4 : g_H point de balayage ; condition spectrale seule démontrée ; Hopf non établie).

## Livre I (lecture intégrale, l. 1–1468)

- I-01 (l. 851–866, `t1-cas-sans-preconditionnement-historique`) : « Une fonction d'énergie … permet d'obtenir une estimation de type ISS. Les états restent bornés. » — pour le système hybride avec entrée bornée, non établi dans le volume : Annexe B, témoin seulement à λ = 0, **sans forçage** ; « Rien n'est conclu … pour un forçage B > 0 ». La même section du livre I signale plus bas (l. 958) que 𝓛 peut augmenter aux sauts. **Anomalie nouvelle (portée)** : la phrase vaut pour le flot ; la bornitude hybride requiert (Z_R^♯) même à λ = 0. Correction proposée : restreindre au flot et renvoyer à la condition de fenêtre.
- I-02 (l. 1397–1414, `t1-ce-que-ce-noyau-permet-daffirmer`) : « cinq points sont établis » n'inclut pas l'absence de Zénon (prop:t1-absence-zenon) ni l'unicité de l'exécution hybride (prop:A-execution-hybride-unique), établies plus haut. Synthèse incomplète (mineur).
- I-03 (l. 641 vs E) : r_V ∈ [0,1) dans le livre I ; E admet 0 ≤ r_V ≤ 1. Déjà relevé en CS5a ; cohérent (E plus large). Sans action.
- I-04 (l. 1391–1395) : non-téléologie non démontrée ; cohérent avec M-03 (conclusion générale) et le positionnement. M-03 : cohérent, sans action.
- I-05 (l. 944) : « pour ζ ≥ 0, de sorte que B = |ζ|√d + u_max = ζ√d + u_max majore le forçage » : l'hypothèse ζ ≥ 0 n'est pas nécessaire à la majoration (|ζ| suffit) ; elle est requise par l'Annexe B ailleurs ? — à vérifier dans B (rôle de ζ ≥ 0).
- Vérifiés sans anomalie : Sherman–Morrison (M, m_∥, m_0) ; borne de trace (τ inchangée aux sauts) ; P ≥ 0 ; cascade ≤ N sauts ; Grönwall ; Zénon ; non-commutativité ; invariance de Δ (Ã stochastique par lignes, cascade complète).
  → I-05 vérifié : B (l. 55) suppose ζ ≥ 0 pour écrire B = ζ√d + u_max ; la majoration vaut avec |ζ|. Hypothèse superflue de prop:t1-bornitude-conditionnelle et prop:B-bornitude-conditionnelle (pas d'autre usage repéré à ce stade). Modification d'énoncé hors mandat CS4 : signalée pour arbitrage, sans action.

## Livre II (lecture intégrale, l. 1–1890)

- II-01 (l. 164–168, 1233 ; F P-AN3) : w = 0,98006 déclaré, adopté par P4 (A-CS-28) ; g_K = 0,03608 (tableau, E, F) correspond à w = tanh(2,2959) ; avec w = 0,98006 : 0,03607. Coexistence documentée dans F (P-AN3) seulement. **Incohérence résiduelle de paramétrage (5ᵉ décimale)**, devenue plus visible depuis l'adoption de P4 : valeur publiée non modifiable sans arbitrage → signalée (proposition P-CS4-1).
- II-02 (l. 505–513, 599–603) : « La branche résistante est stable sur l'intervalle numérique g_c < g < g_H, g_H = 0,1285 » et « g_H = 0,1285 est le seuil auquel la branche perd sa stabilité » : selon F (P-AN4, CS5a), 0,1285 est le point du balayage historique ; la racine de la condition spectrale est 0,12856 (max Re < 0 en 0,1285). Le livre II n'en dit rien. **Intégration CS5 incomplète** → renvoi court au livre II (sans changer la valeur).
- II-03 (l. 844–845) : « Le couplage aligné stabilise donc les états actifs communs dans ce sous-espace » : le calcul porte sur la frontière d'existence ζ_inf (0,3986 → 0,3772) et la profondeur du puits ; aucune stabilité n'est calculée. **Généralisation** (existence → stabilité) → reformulation.
- II-04 (l. 1182–1183) : « Les valeurs prédites et mesurées concordent à environ 10⁻⁴ sur les quatre intensités testées » ; F (annexe-num-cycle-r2) : accord 10⁻⁴ sur les **trois dernières**, premier écart 5·10⁻⁴ (0,1293/0,1288) ; vérifié en CS5 (A-06). **Discordance livre II / F** → correction.
- II-05 (l. 1705–1719) : « inhibition pour une exposition opposée » repose sur 1/12 contre 2/12 (une cellule) ; la réduction du gain est, elle, directe par la règle (F). Nuance utile, non une erreur → précision courte.
- II-06 (l. 1787–1820, « Ce que le Tome II établit ») : la liste mêle résultats démontrés, définitions et constats numériques sous « établit » ; seule la rupture de Hopf est qualifiée. **Distinction des statuts** → phrase de statut après la liste.
- II-07 (l. 1102) : « 271 Kairos » à g = 0,10 : expérience historique, protocole (r_V) non documenté ; non assimilée à P4 (cohérent avec la clôture CS5). Sans action.
- II-08 (l. 1863) : renvois au Tome III (t3-sondes-lectures-separabilite, t3-terrain-frontieres-reponse) — à vérifier à la lecture du livre III.
- Vérifiés sans anomalie : τ_ign = 0,3780 ; g_c = 0,03273/0,0327 ; m = ζ tanh x/x, développement en ζ − ζx²/3 ; pente −w/α ; ρ/(ηw) = 0,0510 ; g_c^{R1} = 0,0913 ; 2π/ω = 14,63 ; c_s s = 0,076 (7,6 %) ; tables d'amorçage cohérentes entre elles ; T* R0 du tableau R1 = valeurs mesurées ; intégration CS5 (g_F ≃ 0,0753, chaîne inter-protocoles, 1 %) correcte.

## Livre III (lecture intégrale, l. 1–2413)

- III-01 (l. 801, 1183 ; H l. 56–63 ; I ; K l. 443–457) : θ du livre III et des annexes H–K = « horloge ou phase lente intermédiaire » ; homonymie avec la composante de trace θ (livre II, C–F) **déclarée** en G0 (collisions.yaml, S2/D-A2), mais l'identité éventuelle « n'est pas instruite ». Or la hiérarchie temporelle p < χ < θ < s (< γ) coïncide avec les taux R2 + mémoire lente : κ₃ = 0,5 (p), λ_χ = 0,2 (χ), β = 0,12 (trace θ), ε_s = 0,005 (s) ; et le livre III présente les transitoires de R2 (« la charge p, l'écriture transitoire χ ») juste avant « l'horloge interne θ ». **Articulation livre II / livre III non explicitée** : soit θ (III) est la trace de R2, et le mot « horloge » égare ; soit c'en est une autre variable, et rien ne la définit dans le corps. Première occurrence (l. 801) non qualifiée. Décision de notation G0 : pas de renommage. → anomalie soumise à arbitrage (P-CS4-2), sans modification.
- III-02 (annexes G–L) : 45 occurrences de « Appendice G…L » (H, I, J, K, L) alors que le volume, les titres de chapitre et les renvois du corps emploient « Annexe ». Incohérence terminologique non recensée (CS0–CS3, notations). Correction mécanique possible → proposée (P-CS4-3), non appliquée.
- M-02 (positionnement) : convention vérifiée dans le livre III : 𝓗₁·𝓗₂ = 𝓗₁ puis 𝓗₂, Φ_{𝓗₁·𝓗₂} = Φ_{𝓗₂}∘Φ_{𝓗₁} ; « transport par préfixe » (G). À confronter au lemme G (lecture de G).
- III-03 (l. 726) : compression structurelle énoncée « à toute sonde » sans la restriction de lecture de prop:H-compression-structurelle (terminale ; chemin compatible au suffixe, lecture ancrée) → corrigé (CS4-III-01).
- II-09 (Tome II, t2-reduction-scalaire) : exactitude de la réduction affirmée sans renvoi à l'Annexe C, section annexe-reduction-scalaire-tome-ii, qui lui est consacrée → corrigé (CS4-II-01).
- M-02 : vérifié (G l. 750–765) ; « stable par préfixage » = transport par préfixe, lecture terminale ; sans action.
- T-02 : cohérent avec CS5 ; sans action.
- Vérifiés sans anomalie : prop:t3-compression-sous-critique (preuve, rattachement H) ; formule de récence ; conditionnalité, chevauchement, délais ; accessibilité et profils ; frontières (déplacement, déformation, organisation, graphe, pli, couture ↔ J) ; prudence observationnelle ; plasticité (K conditionnelle, lemme ouvert signalé) ; profondeur de séparabilité (L) ; III l. 339 (raccord formel Tome II non établi, déclaré).
- Compte III-02 précisé : 38 « Appendice » (H 4, I 11, J 6, K 10, L 7) + 3 « appendice » ; aucun en A–G.
