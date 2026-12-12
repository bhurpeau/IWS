# Campagne CS — Bilan définitif

Objet : consolider le volume I après le chantier notationnel G0 et en produire une version 1.0 en français et en anglais.

| étape | objet | commits |
|---|---|---|
| CS0 | conception, inventaire, référence anglaise historique | `5e6d93d`, `e6d9c77` |
| CS1 | corrections mathématiques nécessaires et statuts | `3580b46`, `67b69bf` |
| CS2 | précisions définitionnelles et rédactionnelles | `c744e80`, `f197838` |
| CS3 | enrichissements retenus | `6edb895`, `96cbbaf` |
| CS5 | articulation analytique et numérique, provenance de R2 | `9464bff`, `f362582` |
| CS4 | cohérence scientifique transversale | `90c20bf`, `ae032a1` |
| CS6 | édition française ; référence `iws-volI-fr-cs6` | `461e28e`, `f8f3739` |
| CS7.0 à CS7c | inventaire, notation, report des corrections, consolidation anglaise, figures ; référence `iws-volI-en-cs7c` | `84cd2a1`, `2f094d0`, `1d781d2`, `84dd55a`, `5382363` |
| CS8 | relecture comparative interne FR/EN, reproductibilité | `audits/CS/CS8/` |
| CS8-final | 19 arbitrages appliqués ; sources de la version 1.0 | `2761422`, puis le commit documentaire désigné par le tag `iws-volI-v1.0` |

## État final
- Deux versions de 337 pages, reproductibles octet pour octet avec la chaîne TeX documentée.
- 541 labels, mêmes numéros dans les deux langues ; 67 statuts, 17 références citées et 13 DOI identiques.
- Aucune divergence scientifique détectée dans le périmètre de la lecture comparative.
- Journaux : 259 modifications françaises et 1019 lignes anglaises de CS1 à CS7, toutes traitées ou sans objet ; 63 corrections CS8-final ajoutées.

## Portée et limites
- Une seule relecture comparative, interne, faite sur les sources. Ce n'est pas une expertise scientifique externe.
- Démonstrations non revérifiées par CS8 ; certifications Lean non rejouées.
- Figures du Tome II : ni script ni données archivés ; seule la couche de texte a été contrôlée et traduite.
- Reproductibilité établie pour TeX Live 2026 uniquement.
- Les obligations et questions ouvertes sont listées dans `CS8F_obligations_ouvertes.md`.

La campagne de consolidation du volume I se termine avec CS8-final. Le volume II et les réserves de recherche n'ont pas été abordés.
