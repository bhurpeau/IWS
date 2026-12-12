# IWS — Inner World Systems

## Présentation

IWS (*Inner World Systems*) est un programme de recherche consacré à l'étude de systèmes dynamiques hybrides dont l'histoire peut modifier les restructurations futures.

Il explore notamment les relations entre dynamique continue, mémoire interne, événements discrets (Kairos), organisation structurelle, historicité, observation et accessibilité.

La démarche est non téléologique : les mécanismes d'évolution ne sont pas définis par la poursuite d'un objectif prédéterminé.

Ce dépôt constitue le point d'entrée scientifique du projet. Il rassemble les manuscrits de référence, les documents compagnons et les conventions mathématiques communes aux différents travaux.

## 1. Organisation du programme de recherche

### Volume I — Construction et analyse du noyau

Le premier volume construit un spécimen particulier d'IWS, étudie sa dynamique et introduit les premières constructions relatives à son observation.

Il est organisé en trois livres, complétés par les annexes mathématiques A à L.

- [Sources LaTeX du volume I](Volume_I/)
- [Document maître](Volume_I/main.tex)
- [Annexes mathématiques](Volume_I/Annexes/)
- [Table des énoncés](Volume_I/TABLE_ENONCES.tex)
- [Version anglaise : sources LaTeX](Volume_I/_EN_/) et [document maître](Volume_I/_EN_/main.tex)

**Version 1.0 (décembre 2026), en français et en anglais, identifiée par le tag `iws-volI-v1.0`.**

| Version | Sources | Statut |
|---|---|---|
| Française | `Volume_I/` (hors `_EN_/`) | Référence scientifique, version 1.0 |
| Anglaise | `Volume_I/_EN_/` | Traduction alignée sur le français, version 1.0 |

Les deux versions ont les mêmes énoncés, les mêmes statuts et la même numérotation. Elles ont fait l'objet d'une lecture comparative interne, qui n'est pas une expertise scientifique externe. Le volume contient des résultats démontrés, conditionnels, numériques et des questions ouvertes ; leurs statuts figurent dans la table des énoncés.

- [Bilan de la campagne de consolidation CS](audits/CS/CS8/CS8-final/CS8F_bilan_campagne.md)
- [Obligations et questions ouvertes](audits/CS/CS8/CS8-final/CS8F_obligations_ouvertes.md)
- [Manifeste bilingue de la version 1.0](audits/CS/CS8/CS8-final/CS8F_MANIFESTE_BILINGUE.txt)

### Volume II — Classe, présentations et transformations

Le deuxième volume cherche à passer du spécimen particulier à une classe de systèmes présentés.

Il développe notamment les notions de lecture déclarée, d'histoires admissibles, de structure lisible, d'opacité, de transformations et de partitions à profondeur finie.

Il distingue les propriétés établies des hypothèses constitutives et des directions de recherche encore ouvertes, notamment celles relatives à la géométrie et à la tameness.

**Version de référence actuelle : V5.17.**

- [Sources LaTeX du volume II](Volume_II/)
- [Source canonique V5.17](Volume_II/IWS_volume_II_classe_objets_transformations_v5_17.tex)
- [Notes de consolidation V5.17](Volume_II/NOTES_V5_17.md)
- [Preuves compagnons](Volume_II/preuves_compagnons/)


## 2. Écosystème des dépôts IWS

Les différents dépôts du projet répondent à des responsabilités distinctes.

| Dépôt | Responsabilité |
|---|---|
| [IWS](https://github.com/bhurpeau/IWS) | Manuscrits scientifiques et référentiel notationnel |
| [iws-lean](https://github.com/bhurpeau/iws-lean) | Formalisation mathématique en Lean 4 |
| [IWS_minimality_package](https://github.com/bhurpeau/IWS_minimality_package) | Travaux expérimentaux, notes et certifications numériques du volume II |
| [IWS_1](https://github.com/bhurpeau/IWS_1) | Implémentation et expérimentations associées à l'article minimal sur le noyau IWS |

Le présent dépôt constitue la référence documentaire et scientifique commune.

### Formalisation mathématique

Le dépôt `iws-lean` formalise les résultats analytiques d'IWS à l'aide de Lean 4, Mathlib et LeanForControl.

Référence documentaire : commit `19ce946` d'`iws-lean` (Lean et Mathlib `v4.36.0`). Les périmètres, les tags et les hypothèses de chaque certification sont détaillés dans le README de ce dépôt.

| Annexe | Nature de la certification | Statut |
|---|---|---|
| A, B, C, D | Système concret | Certifiée |
| E | Interfaces réduites R1 et R2 | Certifiée ; questions ouvertes préservées |
| F | Protocoles numériques | Hors périmètre de la certification Lean |
| G | Cadre abstrait, et instanciation scalaire sur le système de D | Certifiée |
| H, I, J, K | Couche abstraite | Certifiée |
| L | Couche abstraite | Certifiée |

Une certification *abstraite* porte sur une couche abstraite, sous hypothèses déclarées ; elle ne vérifie pas le modèle canonique. L'audit global compte 2337 théorèmes selon le critère défini dans `iws-lean`. Les dépendances axiomatiques sont limitées à `propext`, `Classical.choice` et `Quot.sound`, sans `sorryAx`.

Au moment du chantier G0 (novembre 2026), le périmètre certifié se limitait aux annexes A, C et D (commit `e9fb1a6`, tag `annex-d-certified-v4.36.0`). Le raccord entre manuscrit et formalisation établi par G0 est documenté dans [`notations/lean_crosswalk.csv`](notations/lean_crosswalk.csv) (36 correspondances).

La formalisation analytique ne constitue pas une certification systématique des résultats numériques, des conjectures ou des questions ouvertes du manuscrit.

Les hypothèses supplémentaires, corrections et limites de la formalisation sont documentées dans le README du dépôt Lean.

### Travaux expérimentaux

Le dépôt `IWS_minimality_package` contient notamment :

- les implémentations expérimentales du noyau ;
- les expériences de minimalité et de séparation ;
- les explorations des fibres d'opacité ;
- les partitions et leur raffinement récursif ;
- les études d'accessibilité ;
- les travaux sur les murs actifs ;
- les études de régularité et de transmission à profondeur finie ;
- les scripts de génération de figures ;
- les certificats numériques et les sorties de vérification ;
- les notes mathématiques intermédiaires.

Certains scripts historiques nécessitent encore des adaptations de chemins ou la régénération de données intermédiaires avant leur réexécution.

## 3. Conventions notationnelles

### Principe de primauté du volume II

Les conventions notationnelles stabilisées du volume II constituent le référentiel canonique du projet IWS.

Le volume I doit être harmonisé avec ce référentiel, dans le respect de l'identité, du type, des hypothèses et des propriétés des objets mathématiques qu'il introduit.

Cette primauté est notationnelle et non mathématique : une généralisation introduite dans le volume II ne doit pas conduire à modifier rétroactivement la définition d'un objet particulier du volume I.

Toute dérogation doit être explicitement motivée et documentée.

### Audits disponibles

- [Audit des occurrences de ρ dans le volume I](audits/diag_rho_volI.md) (historique, antérieur à G0)
- [Audit notation–rôle du volume II V5.16](audits/IWS_VolII_audit_notations_v5_16.md) (historique, antérieur à G0)
- [Synthèse finale du chantier G0](audits/G0/G0_09_synthese_finale.md)

### Chantier G0 — Harmonisation intervolumes

Le chantier G0 vise à construire un référentiel notationnel et sémantique commun aux deux volumes et à leur formalisation Lean.

Il comprend :

1. L'inventaire lexical des sources.
2. L'identification des objets mathématiques et de leurs rôles.
3. La construction de la table de correspondance intervolumes.
4. Le diagnostic et l'arbitrage des collisions notationnelles.
5. La constitution d'un registre canonique versionné.
6. L'application des conventions aux sources LaTeX.
7. Le raccord documentaire avec la formalisation Lean.
8. L'audit final de cohérence.

La formalisation de l'annexe G et des annexes qui en découlent doit s'appuyer sur les conventions stabilisées par G0.

- [Programme de travail G0](audits/G0/PLAN_G0.md)
- [État d'avancement](audits/G0/STATUS.md)
- [Manifeste des sources (G0.0)](audits/G0/G0_00_manifest.md) et [manifeste final (G0.9)](audits/G0/G0_09_final_manifest.md)
- [Synthèse finale](audits/G0/G0_09_synthese_finale.md) et [rapport de clôture](audits/G0/G0_09_closure_report.md)
- [Réserves et état final des anomalies](audits/G0/RESERVES.md)
- [Référentiel notationnel](notations/) : [table des notations](notations/NOTATIONS.md), [référentiel canonique](notations/canonical.yaml), [registre sémantique](notations/registry.yaml), [catalogue des collisions](notations/collisions.yaml), [macros sémantiques](notations/latex/iws-notations.sty)

**Statut : chantier notationnel G0 achevé.** Son état final est identifié par le tag `iws-notations-v1.0` (release avec les PDF compilés et leurs empreintes). Trois périmètres sont à distinguer :

- le **corpus harmonisé** : manuscrits des volumes I et II ;
- le **référentiel notationnel** consolidé : `notations/` ;
- le **périmètre certifié par Lean à la date de G0** : annexes A, C et D, commit `e9fb1a6` d'`iws-lean`.

Ce tag ne constitue pas une certification mathématique intégrale d'IWS, et G0 n'est pas l'achèvement scientifique du programme. Les questions de recherche ouvertes et les réserves non bloquantes sont recensées dans la synthèse finale et dans `RESERVES.md`.

## 4. Statut scientifique des résultats

Le projet distingue explicitement :

- les définitions et choix de modélisation ;
- les résultats analytiques démontrés ;
- les résultats conditionnels ;
- les résultats numériques (`[PROP-NUM]`) ;
- les candidats à une caractérisation ;
- les conjectures et questions ouvertes.

La présence d'un résultat dans un manuscrit, une note expérimentale ou un script ne lui confère pas automatiquement un statut de théorème démontré.

De même, une certification numérique assistée par ordinateur ne doit pas être assimilée à une preuve formelle vérifiée par Lean.

Les statuts propres à chaque résultat sont précisés dans les documents concernés.

## 5. Compilation des manuscrits

Les manuscrits sont rédigés en LaTeX.

Depuis la racine du dépôt, les commandes de compilation proposées sont les suivantes.

Volume I :

```bash
cd Volume_I
latexmk -pdf main.tex
```

Volume I, version anglaise :

```bash
cd Volume_I/_EN_
latexmk -pdf main.tex
```

Volume II :

```bash
cd Volume_II
latexmk -pdf IWS_volume_II_classe_objets_transformations_v5_17.tex
```

Les compilations doivent être effectuées depuis les répertoires respectifs des volumes afin de préserver la résolution des chemins relatifs vers les figures et les fichiers inclus.

Le volume I utilise `natbib` et BibTeX (style `unsrt`). Les paquets `appendix`, `tcolorbox`, `xurl`, `enumitem` et les polices `rsfs` (paquet `mathrsfs`) sont requis ; ils sont absents d'une installation BasicTeX minimale.

Les compilations de référence du chantier G0 (27 novembre 2026, pdfTeX, TeX Live 2026) ont été obtenues sans `latexmk`, par la séquence suivante :

```bash
cd Volume_I && pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

```bash
cd Volume_II && for i in 1 2 3; do pdflatex IWS_volume_II_classe_objets_transformations_v5_17.tex; done
```

Elles aboutissent sans erreur ni référence non définie ; détails dans le [manifeste G0.0](audits/G0/G0_00_manifest.md).

Depuis le chantier G0, le volume I charge les macros sémantiques du référentiel par `Volume_I/iws-notations.sty`, copie contrôlée de `notations/latex/iws-notations.sty` (ne pas l'éditer à la main ; elle est régénérée par `notations/scripts/render_registry.py`). Les compilations finales (même séquence, `SOURCE_DATE_EPOCH` fixé) donnent 309 pages pour le volume I et 42 pour le volume II, sans erreur ni référence non définie ; empreintes dans le [manifeste final](audits/G0/G0_09_final_manifest.md).

La version 1.0 du volume I compte 337 pages dans chaque langue. La chaîne, les paramètres et les empreintes qui permettent de reproduire les deux PDF octet pour octet figurent dans le [manifeste bilingue](audits/CS/CS8/CS8-final/CS8F_MANIFESTE_BILINGUE.txt).

## 6. Organisation du dépôt

```text
IWS/
├── README.md
├── Volume_I/
│   ├── main.tex
│   ├── IWS_PART_I.tex
│   ├── IWS_PART_II.tex
│   ├── IWS_PART_III.tex
│   ├── IWS_TOME_I_II_REFERENCES.bib
│   ├── TABLE_ENONCES.tex
│   ├── iws-notations.sty      (copie contrôlée du référentiel)
│   ├── Annexes/
│   ├── fig/
│   └── _EN_/                  (version anglaise, même organisation)
├── Volume_II/
│   ├── IWS_volume_II_classe_objets_transformations_v5_17.tex
│   ├── NOTES_V5_17.md
│   ├── preuves_compagnons/
│   └── fig/
├── audits/
│   ├── diag_rho_volI.md
│   ├── IWS_VolII_audit_notations_v5_16.md
│   ├── CS/                    (campagne de consolidation du volume I : CS0 à CS8, journaux, manifestes)
│   └── G0/                    (chantier G0 : plans, rapports, contrôles, inventaires de début et de fin)
│       ├── PLAN_G0.md
│       ├── STATUS.md
│       ├── RESERVES.md
│       ├── G0_00_manifest.md
│       ├── G0_09_final_manifest.md
│       ├── G0_09_synthese_finale.md
│       ├── G0_01_inventory/   (inventaire lexical de début)
│       └── G0_09_inventory/   (inventaire lexical de fin)
└── notations/                 (référentiel notationnel)
    ├── NOTATIONS.md
    ├── canonical.yaml, registry.yaml, collisions.yaml, decisions_G05.yaml
    ├── crosswalk.csv, lean_crosswalk.csv
    ├── latex/iws-notations.sty
    └── scripts/               (générateurs et contrôles, avec leurs tests)
```

Les PDF des volumes ne sont pas versionnés ; ils sont à produire depuis les sources. Le répertoire `notations/` contient le référentiel canonique intervolumes constitué par le chantier G0. Ses fichiers générés ne s'éditent pas à la main : ils sont produits par les scripts de `notations/scripts/`, dont les modes `--check` vérifient la reproductibilité.

## 7. Principes de développement

Le projet suit une démarche de construction progressive :

- ne pas introduire de structure mathématique sans nécessité identifiée ;
- distinguer les propriétés du spécimen des propriétés constitutives de la classe ;
- privilégier la réutilisation des résultats mathématiques existants ;
- préserver les résultats validés lors des évolutions éditoriales ;
- documenter les hypothèses, les limites et les divergences ;
- maintenir une distinction explicite entre démonstration, expérimentation et conjecture.

La formalisation mathématique constitue à la fois un instrument de certification et un instrument d'investigation.

## 8. Auteur

Benoit Hurpeau

Programme de recherche IWS — Inner World Systems.