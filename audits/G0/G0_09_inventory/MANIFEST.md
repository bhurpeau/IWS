# Inventaire lexical final de G0 (G0.9-g)

Inventaire de fin de G0, comparable à l'inventaire de début `audits/G0/G0_01_inventory/` (G0.1, commit `05afddd`, tag `g0.1-inventaire-ref`), conservé intact. Les deux répertoires sont les références lexicales de début et de fin du chantier.

## Corpus analysé

- IWS `aabaeae9bb3e90a69f5659852ecb28465c9671af` (`harmonisation/g0`, clôture de G0.9-f), arbre de travail propre pour `Volume_I/` et `Volume_II/`.
- Les manuscrits y sont identiques à ceux de `e40a243aa65c478664b997d0b5aa93e3a06a6b42` (lot H816, dernière modification des manuscrits).
- Périmètre : celui de G0.1 (volume I, volume II, preuves compagnons LaTeX et Markdown, exclusions de `exclusions.csv`).

## Conditions d'extraction

- Python 3.15.2 ; PyYAML 6.0.2 (environnement `.venv-g0`, `notations/requirements-g0.txt`).
- Scripts inchangés depuis G0.1 : `notations/scripts/extract_symbols.py` et `notations/scripts/check_coverage.py`.
- Déterminisme vérifié : deux extractions identiques octet pour octet.
- `check_coverage.py` lit les labels de référence de G0.0 (`audits/G0/G0_00_controls/labels_vol*.csv`). Les deux labels ajoutés au volume II en G0.7 (`sec:granularites-execution`, `sec:morphismes-dynamiques`) y figurent donc comme « absents » : ils sont présents dans la compilation finale (rapport G0.9 § 14.1).
- **Audit ρ** : la classification par plages de lignes historiques donne deux faux positifs « lecture_resolution » (livre II l. 985 : taux de réouverture R1 ; annexe C l. 1843 : valeur propre modale), dus aux décalages de lignes introduits par les lots. Les 60 ρ restants sont tous hors résolution d'observation. L'extracteur et le manuscrit ne sont pas modifiés pour ces faux positifs.

## Reproduction (racine du dépôt IWS, état `aabaeae`)

```
.venv-g0/bin/python -I notations/scripts/extract_symbols.py --out audits/G0/G0_09_inventory
.venv-g0/bin/python -I notations/scripts/check_coverage.py --inv audits/G0/G0_09_inventory
.venv-g0/bin/python -I notations/scripts/check_regression.py      # intégrité de l'inventaire historique
```

## Décomptes

| Corpus | Début (G0.1) | Fin (G0.9) |
|---|---|---|
| Volume I | 11 697 | 11 995 |
| Volume II | 3 605 | 3 668 |
| Compagnons | 1 419 | 1 419 |

## Fichiers (SHA-256)

| Fichier | Octets | SHA-256 |
|---|---|---|
| `coverage_crosscheck.csv` | 23905 | `6e3b907804bee70c0e454091919dd93b224b7fa8ce4a2455ec013c4481f9dec3` |
| `coverage_labels.csv` | 122 | `b21c7513238b0fd10d7ec7a1b4d36a0b1f86e4edd81579f65f3857159f10f27a` |
| `coverage_rho_volI.csv` | 4016 | `b0a7bafcf099d97ef890db374f1b18c2eb93c7c773951b5771fca8d7ce10c0e8` |
| `coverage_summary.json` | 12409 | `82077daf1f8b8fb7175b1154ff0ed9daa834ac2334c6565244c298ae9a5a31e6` |
| `coverage_v516.csv` | 402 | `7aaaf80114e80e5866836a1130850d5f3349c1bfabb41f41a667ed635dc990be` |
| `coverage_v516_patterns.csv` | 685 | `c70a0a36154ddc1fc9fb9de764a0608a578c85493f2846c5ff701157695e0ad0` |
| `coverage_v517_new_families.csv` | 11506 | `c3115972ce2ade011848a9f9e3aa847ebe1c04923e516ee9d49b5b5d529d30dc` |
| `exclusions.csv` | 2754 | `cfdee4f1df0c3bd15088cc11d15c3c8697fd7b25b61973b4a89cdde3ecc6868f` |
| `expressions_compagnons.csv` | 87137 | `2da8240275b9566a53b8a03471b32b960b6f18bdd24d100ba3f6fa0d63d22f0f` |
| `expressions_volI.csv` | 406188 | `7131b3c4055149c8c77b4ef63f63a2b9d283fefe68e54509892f67f90bf97008` |
| `expressions_volII.csv` | 224634 | `39be94b1126de8ceb59d1f67a84ed3ccbee0f98a428bf507bc1d0ddb24ac42b7` |
| `extraction_summary.json` | 9000 | `26786fac8297da555e8906879f2610c3aa72de7e88c583a34bf763750a6c3a33` |
| `occurrences_compagnons.csv` | 528684 | `2fc206e3472df1734e705533c325e4a3713a697792faac74d58ecdeb5641a1d9` |
| `occurrences_compagnons_markdown.csv` | 3511 | `c33ea4b4e792562403ac9bb07a9fb627756ddd232911ed9e25bed47af89263f0` |
| `occurrences_volI.csv` | 4476803 | `5f0fb890d3e7a29cda4072f2b1fdd197245c127624f8b8664f80fec897772e87` |
| `occurrences_volII.csv` | 1692919 | `281f7cd47812173bbee9ad21e98c40d42cbf88e6c3d2f51f0bfc05742d40e7f9` |
| `symbol_families.csv` | 13750 | `305f5ac4697f8bcd850a4dc13e1aa58c1ccb5e428bc6aa4ca27f2c8e0439a981` |
| `symbol_glyphs.csv` | 25756 | `d63b4e06e5ac348be14be38b5caf38e8ff21ea200400b621007648af4a9dc9cc` |

`extraction_report.md` (rédigé à la main en G0.1) n'a pas d'équivalent : ce manifeste en tient lieu.
