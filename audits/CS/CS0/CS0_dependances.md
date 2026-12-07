# CS0 — Cartographie des dépendances entre modifications

Statut : **validé** (validation de CS0, 8 décembre 2026 ; arbitrages : `CS0_conception.md`, § 9). Les identifiants renvoient à `CS0_inventaire.csv`.
Les sites sont désignés par label (qui fait foi) et, à titre de repère, par ligne à `a129eb6`.

## 1. Principe

Une modification **A précède B** lorsque B emploie une définition, une notation ou un énoncé
introduit ou corrigé par A, ou lorsque B reformule dans un livre ce que A corrige dans une annexe.
Les annexes sont corrigées d'abord ; les livres, la table et l'introduction sont propagés ensuite,
dans le même lot, pour qu'aucun état intermédiaire ne contienne deux versions contradictoires.

## 2. Graphe des dépendances (lots de propagation)

```
LOT S1 (G → L → livres → table → intro)
  N3 (déf. équivalence ancrée) ─┬─> N2 (clause de transport) ─> N1 (énoncé Nerode)
  A-CS-03 (notation)  ──────────┘                                │
                                                                 ├─> N4 (vocabulaire, portée, conclusion G)
                                                                 ├─> N5 (L l. 404-406)
                                                                 ├─> CS0-064 (main.tex l. 173)
                                                                 ├─> TABLE (ligne Nerode)
                                                                 └─> E1-E6 (option CS3), D2 (I, J), livre III l. 424 (option)

LOT B (B → livre I → table)
  CN-B-ζ (A-CS-02) ─┐
  CN-B-ZR ──────────┼─> PR-B-A ─> prop:B-bornitude-conditionnelle ─> prop:t1-bornitude-conditionnelle
  PD-B-ν ───────────┤                                                └─> TABLE (2 lignes)
  PD-B-C ───────────┘   PR-B-franch, PR-B-trace (démonstration)       └─> livre I l. 1183-1200, 1388-1436
                        E-B-S, E-B-nonvac (CS3) ─> livre I « région explicite »

LOT H–K (annexes → table → livre III)
  CN-H2 ─> cor:H-localisation-bascules ; TABLE
  CN-I6a ; CN-I-act ─> PD-I2 ; livre III l. 1646-1656
  CN-J4 ─> CD-J2 ─> PD-J2 ; CD-J6 ─> PD-J1, PD-J-switch, PD-J-mixte ─> fig:t3-raccord-frontiere ; livre III l. 2171
  K3/R-G0-17 (A-CS-01) ─> PR-K1, PR-K-comp, PR-K-exp, PR-K6, PD-K7 ─> TABLE (K) ; livre III l. 2275
                         └─> PR-L-K (L) ─> annexe-L-conclusion

LOT L
  CN-L-arbre ─> légende fig:t3-separabilite-budgets ; main.tex l. 177
  PR-L-mon ─ PR-L-c ─ PR-L-can (A : terme conservé) ─> main.tex l. 177-179, livre III l. 2388
  PD-L-ex (A-CS-07)

LOT D / statuts du livre II
  PR-D-transc (CS0-025) ─> statut prop:t2-branche-resistante (A-CS-05) ─> TABLE ; livre II l. 1771
  PR-D-hopf (CS0-027) ─> livre II l. 496-530, l. 1771 ; F l. 228-310
  D9 / C10-C12 / D3 (attracteur, verdict) ─> def:D-appropriation, def:t2-appropriation, H, I
  B1-B5 G11b (CS3) ─> annexe D

LOT E (E → livre II → F)
  PD-E-Δ ─> PD-E-𝓜 ─> PR-E-stab ─> livre II l. 1159-1185, table l. 1203 ; F l. 447-520
          └─> O-E-unic (déclaration)            └─> PR-E-gF ─> O-E-franch, O-E-mono
  PD-E-χ ─> E-E-seq (CS3) ─> table livre II « activité soutenue »
  E-E-cyc (A-CS-06) ─> livre II l. 1096-1099, F l. 401-419 ; O-E-attr (déclaration)
  PR-E-qs, E-E-R1dyn ─> livre II l. 933-995 ; PR-E-hyst ─> livre II l. 1012
  PR-E-hier ─> O-E-ordre ─> livre II l. 1187-1241 ; F l. 1212
  E-E-det, E-E-det-exact, E-E-decay (CS3) ─> F (contrôles de reproductibilité, CS5)

LOT TRANSVERSAL
  A-CS-08 (renvoi à Lean) ─> toute « mention synthétique avec renvoi à Lean » (CS3), bibliographie
  TABLE_ENONCES : point de convergence de tous les lots (une révision en fin de CS1, une en CS3)
```

## 3. Corrections nécessitant une propagation multi-parties

| Correction | Annexe | Livre I | Livre II | Livre III | Intro (`main.tex`) | Table | Figures | Annexe F |
|---|---|---|---|---|---|---|---|---|
| N1–N4 (S1) | G | | | l. 424 (option) | **l. 173** | oui | | |
| N5 | L | | | | | | | |
| CN-B-ZR, CN-B-ζ | B | **l. 1035–1200** | | | | oui (2) | | |
| PD-B-C | B | l. 1153, 1165 | | | | | | |
| CN-H2 | H | | | à vérifier | | oui | | |
| CN-I6a, CN-I-act | I | | | l. 1646–1656 (à vérifier) | | oui | | |
| CN-J4, CD-J2, CD-J6 | J | | | l. 2045–2175 | | oui | fig:t3-raccord-frontiere | |
| CN-L-arbre | L | | | l. 2380–2393 | l. 177 | | fig:t3-separabilite-budgets | |
| K3 / R-G0-17 (statut) | K, L | | | **l. 2275** | | oui | | |
| PR-E-stab, PD-E-𝓜 | E | | **l. 1159–1203** | | | | | **l. 447–520** |
| E-E-cyc (si retenu) | E | | l. 1096–1099, 1779 | | | ajout | | l. 401–419 |
| Statut branche résistante | D | | l. 456, 1771 | | | oui | fig:t2-trois-seuils (vérif.) | |

## 4. Points de convergence et risques

- **TABLE_ENONCES** est touchée par cinq lots : la réviser **une fois**, en fin de CS1 (statuts
  corrigés), puis en CS3 (ajouts éventuels), pour éviter des états incohérents.
- **Livre II l. 1159–1241** combine PD-E-𝓜, PR-E-stab, PR-E-gF, PR-E-hier, E-E-cyc et
  HP-E-22 : à réécrire en une seule passe (CS2, après décision A-CS-06).
- **Lot K** dépend d'un arbitrage (A-CS-01) qui ne doit pas résoudre l'obligation ouverte.
- **Notations nouvelles** (équivalence ancrée) : à inscrire au registre `notations/registry.yaml`
  et, si une macro est créée, dans `policy_G06.yaml` (source de `iws-notations.sty`), pour rester
  dans le cadre de `iws-notations-v1.0`.
- **Version anglaise** : chaque lot produit des lignes de `JOURNAL_FR.csv` ; aucun lot ne touche
  `_EN_`.
