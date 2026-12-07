# CS0 — Programme prévisionnel CS1 à CS8

Statut : **validé** (validation de CS0, 8 décembre 2026 ; arbitrages : `CS0_conception.md`, § 9). Chaque jalon s'ouvre sur autorisation explicite, se
termine par un rapport (`audits/CS/CSn/CSn_rapport.md`), une compilation LaTeX de contrôle
(pdflatex, séquence de G0.0 : 0 référence ni citation indéfinie) et la mise à jour de
`JOURNAL_FR.csv`. Branche : `consolidation/cs` (dépôt IWS, créée depuis `a129eb6`). Aucun module Lean ni tag
n'est modifié par CS.

## Jalons

| Jalon | Objet | Entrées | Préalables | Livrables | Contrôles de sortie |
|---|---|---|---|---|---|
| **CS1** | Corrections mathématiques nécessaires et statuts | CN (15) ; PR CS0-026, CS0-124 (statuts) ; CS0-095 (statut seulement) ; précisions strictement nécessaires à la validité d'une correction (justifiées, journalisées) | A-CS-01 à 05, A-CS-08 | lots S1, B, H–K, L, statuts ; table révisée | textes cibles des dossiers appliqués à l'identique ou avec écart justifié ; aucun énoncé faux restant (liste CN close) ; grep des formes fautives (« r_JC », « quotient de Nerode lorsque », « Équivalemment »…) |
| **CS2** | Précisions définitionnelles et rédactionnelles ; déclaration des limites | PD (12), PR (28), O (8), OI (4), HP (4) ; voir § Réconciliation | CS1 (définitions corrigées) ; A-CS-07, A-CS-11 | lots par annexe, propagation aux livres | chaque PD/PR appliquée ou écartée avec motif ; `[OUVERT]` explicites |
| **CS3** | Enrichissements retenus | E retenus (A-CS-10) | CS1, CS2 (notations, domaines) ; A-CS-06, A-CS-08 | ajouts en annexes et, si retenu, dans le livre II ; table complétée | hypothèses exactes recopiées des déclarations Lean ; limites citées |
| **CS4** | Cohérence scientifique transversale | lecture intégrale des trois livres et de l'introduction ; SIG ; R (vérification qu'aucun texte n'excède les réserves) | CS1–CS3 | rapport de cohérence ; corrections de renvois, conclusions, articulations | renvois résolus ; conclusions des livres (I l. 1388, II l. 1757, III l. 2397) alignées sur les statuts |
| **CS5** | Articulation avec le numérique | `CS0_numerique.md` (cat. F, V) ; annexe F | CS2, CS3 (vocabulaire R2) | annexe F reformulée ; vérifications sur données existantes | aucune valeur modifiée sans recalcul tracé ; aucune simulation nouvelle sans autorisation |
| **CS6** | Consolidation éditoriale, stabilisation française | style, typographie, bibliographie (Lean 4, Mathlib, LeanForControl, IWS-Lean si A-CS-08), figures (R-G0-04/05), compilation | CS1–CS5 | version française stabilisée, tag proposé (`iws-volI-fr-cs6`) | compilation propre ; contrôles G0 (`forbidden_patterns`, `ctrl_all`) rejoués ; registre de notations à jour |
| **CS7.0** | Réconciliation historique FR/EN | dérive entre l'instantané anglais et `g0-baseline` (couche 1) | CS6 ; référence anglaise versionnée (A-CS-09) | rapport de réconciliation | différences structurelles et scientifiques inventoriées |
| **CS7a** | Rattrapage notationnel G0 | 755 sites G0 (`CS0_ecarts_EN_sites.csv`), dont A-G02-14, -15, -16 (couche 2) | CS7.0 | `_EN_` aligné sur `iws-notations-v1.0` | contrôles § 6.4 de la conception ; aucun remplacement aveugle ; parité des labels |
| **CS7b** | Intégration scientifique de CS | `JOURNAL_FR.csv` de CS1–CS6 (couche 3) | CS7a | `_EN_` aligné sur la version française stabilisée | chaque ligne du journal reportée et vérifiée |
| **CS7c** | Harmonisation terminologique et linguistique | terminologie, style | CS7b | `_EN_` final | glossaire bilingue |
| **CS8** | Validation bilingue et publication | correspondance bilingue par label | CS7 | table de correspondance bilingue ; tags ; PDF et empreintes | identité des objets, hypothèses, énoncés, notations, limites |

## Dépendances entre jalons (ordre effectif validé)

```
CS0 ─> CS1 ─> CS2 ─> CS3 ─> CS5 ─> CS4 ─> CS6 ─> CS7.0 ─> CS7a ─> CS7b ─> CS7c ─> CS8
```

- CS2 dépend de CS1 (définitions et notation de l'équivalence ancrée).
- CS3 dépend de CS2 (domaines et vocabulaire de E, D, G).
- CS5 suit CS3 (vocabulaire R2 et enrichissements de E en place).
- CS4 est le contrôle transversal de l'état scientifique **complet**, après le traitement
  numérique CS5.
- CS7 ne commence qu'après la stabilisation française (CS6), seule référence scientifique et
  notationnelle.

## Réconciliation des décomptes PD et PR (inventaire ↔ plan)

| Classe | Entrées | CS1 | CS2 | CS4 | CS6 | Retirées / conservées |
|---|---|---|---|---|---|---|
| PD | 13 | 0 | 12 (dont CS0-021 et CS0-029 : vérifications, actions seulement si nécessaire) | 0 | 0 | 1 retirée : CS0-031 (PD-E-g, énoncé exact ; trace) |
| PR | 33 | 2 (CS0-026 statut de la branche résistante ; CS0-124 table, complétée en CS3) | 28 | 1 (CS0-028, forçage sur la trace : vérification transversale) | 1 (CS0-125, note de certification et bibliographie, décidées par A-CS-08) | 1 conservée sans modification : CS0-074 (D4) |

Les « 12 PD » et « 32 PR » de la version proposée comptaient les entrées non retirées, sans
distinguer CS1, CS4 et CS6 ; les 28 PR de CS2 en sont la part effective. Une précision de CS2 peut
être anticipée en CS1 **seulement** si elle est strictement nécessaire à la validité d'une
correction ou de sa démonstration (par exemple PD-B-C dans la formule corrigée de `(Z_R^♯)`,
PR-B-franch pour que la démonstration établisse l'énoncé corrigé) ; elle est alors justifiée et
journalisée, et l'entrée est marquée « anticipée en CS1 ».

## Arbitrages

A-CS-01 à A-CS-11 : **tranchés** (`CS0_conception.md`, § 9). Les arbitrages ultérieurs seront
ouverts jalon par jalon.

## Estimation de volume (indicative)

| Jalon | Lots | Sites manuscrits estimés |
|---|---|---|
| CS1 | 6 | ≈ 40 |
| CS2 | 9 | ≈ 90 |
| CS3 | selon arbitrage | 15 à 30 ajouts |
| CS7 | — | 755 sites G0 + journal CS1–CS6 |
