# CS8.4 — Projet de procédure de publication et de clôture du volume I

Statut : **projet validé dans son principe le 12 décembre 2026 (voie 2) et remplacé par `CS8-final/CS8F_procedure_publication.md`**. À la date de ce document, aucune étape n'était exécutée : pas de commit, de fusion, de tag, de push ni de publication.
Chaque étape marquée ⚑ demande l'accord explicite de l'utilisateur au moment de l'exécuter.

## 0. État constaté (10 décembre 2026)

- `consolidation/cs` = `5382363`, 19 commits d'avance sur `main` = `origin/main` = `a129eb6` (références locales).
  `main` est ancêtre de `consolidation/cs` : **fusion en avance rapide possible**, sans commit de fusion.
- `harmonisation/g0` est déjà contenue dans `main`.
- La branche `consolidation/cs` et les tags CS n'apparaissent pas dans les références de suivi locales. **Leur présence sur `origin`
  n'a pas été vérifiée.**
- Tags à préserver, sans les déplacer ni les supprimer : `g0-baseline`, `g0.1-inventaire-ref`, `iws-notations-v1.0`,
  `iws-volI-fr-cs6`, `iws-volI-en-cs7a`, `iws-volI-en-cs7b`, `iws-volI-en-cs7c`.
- Arbre de travail : seul `audits/CS/CS8/` est nouveau (non suivi). `iws-lean` garde son diff local de `lakefile.toml`, qui n'est pas concerné.

## 1. Décision préalable : voie 1 ou voie 2 (`CS8_anomalies_arbitrage.md` §E)

- **Voie 1 (recommandée)** : publier v1.0 sur les sources de référence actuelles (FR `461e28e`, EN `84dd55a`). Les PDF publiés sont alors exactement
  `5dbeff54…` (FR) et `3b396f00…` (EN). Les arbitrages AR-01 à AR-14 sont reportés à v1.1.
- **Voie 2** : appliquer d'abord les arbitrages retenus dans un cycle CS8-corrections (FR puis EN), recompiler, régénérer
  le manifeste bilingue et faire une relecture de contrôle des seuls passages touchés ; on reprend ensuite au §2.

## 2. Commit documentaire de clôture CS8 ⚑

Sur `consolidation/cs` :
1. ajouter `audits/CS/CS8/` dans l'état validé (rapports, CSV, manifeste bilingue, scripts) ;
2. si AR-15 à AR-18 sont acceptés, dans le même commit ou dans un commit documentaire distinct :
   - rectifier l'écart #52 dans le rapport CS8 (déjà fait), sans modifier CS7c ;
   - mettre à jour `JOURNAL_FR.csv` (`etat_EN`) et `JOURNAL_EN.csv` (`etat_integration`) ; JOURNAL_FR figure au manifeste FR, donc
     noter dans le manifeste bilingue que son sha a changé après la référence, ce qui est attendu, comme pour `f8f3739` ;
   - `README.md` : mentionner la version anglaise (`Volume_I/_EN_/`), le tag de publication et l'état IWS-Lean (`19ce946`) ;
3. message proposé : `CS8 : relecture critique indépendante, manifeste bilingue et préparation de la clôture du volume I`.

Je propose de supprimer `.git/refs/.DS_Store` (AR-19) à la main, en dehors de tout commit.

## 3. Fusion dans `main` ⚑

```
git switch main
git merge --ff-only consolidation/cs
git log --oneline -1          # doit être le commit documentaire CS8
```
Pas de `--no-ff`, de rebase, de force-push ni de suppression de branche. `consolidation/cs` est conservée.

## 4. Tag de publication ⚑

- Nom proposé : **`iws-volI-v1.0`**, annoté, posé sur le commit documentaire CS8 (devenu tête de `main`).
- Message proposé :
  ```
  IWS — volume I, version 1.0 (français et anglais)
  sources FR 461e28e (iws-volI-fr-cs6) ; sources EN 84dd55a (iws-volI-en-cs7c)
  PDF FR sha256 5dbeff5470f4de594088e24a165c301b7184dfe26e80c4301abc157cb7387efd
  PDF EN sha256 3b396f0060c5844c96f7d884cad29829d95ccc8c25acfaf6a406466ab621cdd1
  manifeste : audits/CS/CS8/CS8_MANIFESTE_BILINGUE.txt ; relecture : audits/CS/CS8/CS8_rapport.md
  ```
- En voie 2, les sources et les empreintes du message sont celles du cycle de corrections.
- Alternative : deux tags `iws-volI-fr-v1.0` et `iws-volI-en-v1.0` sur le même commit, si l'on veut des cycles de version séparés par langue.

## 5. Artefacts PDF

- Recompiler une dernière fois depuis le tag avec `scripts/cs8_compile.sh` (FR : `Volume_I` ; EN : `Volume_I/_EN_`) et vérifier les deux
  sha256 contre le manifeste bilingue.
- Noms proposés : `IWS_volI_v1.0_FR.pdf`, `IWS_volI_v1.0_EN.pdf`, avec un fichier `SHA256SUMS` à **chemins relatifs** (AR-17).
- Ne pas versionner les PDF dans le dépôt, conformément à l'usage actuel : les joindre à une release.

## 6. Push et publication ⚑ (action externe, irréversible en pratique)

1. Vérifier d'abord l'état distant : `git ls-remote origin` (branches et tags).
2. `git push origin main`, puis `git push origin consolidation/cs`, puis `git push origin <tags CS et iws-volI-v1.0>`, un par un et sans `--force`.
3. Release GitHub `iws-volI-v1.0` : joindre les deux PDF et `SHA256SUMS`, avec les notes de version du §7.

## 7. Notes de version (projet)

> **IWS — Volume I, version 1.0 (français et anglais)**
>
> Le volume construit un spécimen de système hybride à mémoire (noyau hybride, Tome I), l'ouvre à un extérieur
> (résistance, appropriation, interface dynamique, Tome II), puis formalise les histoires, leur compression, la plasticité et la
> géométrie de séparabilité (Tome III). Les annexes A à L contiennent les démonstrations, et la table des énoncés donne le statut de chaque résultat
> (53 PROP, 7 PROP-COND, 4 DEF, 2 PROP-NUM, 1 OUVERT).
>
> Cette version consolide la campagne CS : corrections mathématiques et statuts (CS1), précisions définitionnelles (CS2),
> enrichissements (CS3), cohérence transversale (CS4), articulation analytique et numérique (CS5), édition française (CS6), traduction
> anglaise et figures anglaises (CS7a à c), relecture critique indépendante (CS8).
>
> Les deux PDF sont reproductibles octet pour octet (TeX Live 2026, `SOURCE_DATE_EPOCH` documenté).
>
> Limites déclarées : l'identité des exécutions de l'Annexe K est une obligation ouverte, et les résultats qui en dépendent sont conditionnels.
> L'instanciation des cadres G à K dans le modèle canonique reste à faire. Les six questions de l'Annexe E sont ouvertes. Les seuils g_F,
> g_app^R2 et g_H^R2 ainsi que leur ordre sont numériques.

## 8. Bilan des obligations ouvertes (inchangées par CS8)

| id | objet | statut | lieu |
|---|---|---|---|
| O-1 | identité des exécutions des deux présentations état–loi (K.1) | [OUVERT] ; dont dépendent K.2, K.3 (ii), K.5 et L (cas K) [PROP-COND] | Annexe K, TABLE l. 86–90, 97 |
| O-2 | identification canonique des états des deux présentations (homéomorphisme pour les frontières ambiantes) | obligation ouverte | Annexe K l. 178–181, 399–404 |
| O-3 | instanciation H : (E1), (E3), exactitude de l'extinction, carte d'écriture dans le modèle canonique | obligation d'instanciation ouverte | Annexe H l. 889–892 |
| O-4 | extinction approchée : bornes de stabilité (QO-74) | [PROP-COND], non utilisée comme théorème | Annexe H l. 773–792 |
| O-5 | instanciation I : (A3) complète, invariance des transitions par alignement, raccord exact avec H | obligations ouvertes | Annexe I l. 565–571 |
| O-6 | instanciation J : κ, cellules, D_r, g_C, factorisation, accessibilité | obligation d'instanciation ouverte | Annexe J l. 509–514 |
| O-7 | instanciation G : (O1)–(O4), Exec, attracteur de référence, convention pré/post-saut ; instanciation hybride complète | non entreprise dans le volume | Annexe G l. 1275–1280 |
| O-8 | jonction des Tomes II et III : instanciation hybride des cadres G–L sur le réseau du Tome I | non entreprise | Annexe G l. 1279–1280 ; Partie III |
| O-9 à O-14 | Annexe E : unicité du cycle (g>g_K) ; attractivité ; stabilité non linéaire du repos périodique ; franchissement spectral (g_F) ; monotonie du rayon spectral ; ordre analytique des quatre seuils | [OUVERT] (6) | Annexe E §Questions ouvertes ; Annexe F §Questions ouvertes |
| O-15 | Annexe F : bords des bandes ; habituation scalaire ; g_H^R2 exact ; mémoire du partenaire | questions ouvertes numériques | Annexe F l. 1489–1520 |
| O-16 | Annexe K : plasticités non réalisables ; spectre minimal invariant des horloges actives | question ouverte | Annexe K l. 537–538 |
| O-17 | bornitude : aucun résultat pour λ=2 ni B>0 ; (S) suffisante non nécessaire | [PROP-COND] et limite déclarée | Annexe B ; TABLE l. 24, 41 |

CS8 n'a résolu, généralisé ni reformulé aucune de ces obligations.

## 9. Bilan de la campagne CS (synthèse)

| étape | objet | commit(s) |
|---|---|---|
| CS0 | conception, inventaire, référence anglaise historique | `5e6d93d`, `e6d9c77` |
| CS1 | corrections mathématiques nécessaires et statuts | `3580b46` (+ `67b69bf`) |
| CS2 | précisions définitionnelles et rédactionnelles | `c744e80` (+ `f197838`) |
| CS3 | enrichissements retenus | `6edb895` (+ `96cbbaf`) |
| CS5 | articulation analytique/numérique, provenance R2 | `9464bff` (+ `f362582`) |
| CS4 | cohérence scientifique transversale | `90c20bf` (+ `ae032a1`) |
| CS6 | édition française ; **référence FR** | `461e28e` (+ `f8f3739`, tag `iws-volI-fr-cs6`) |
| CS7.0–CS7c | inventaire, notation G0, report CS1–CS6, consolidation anglaise, figures ; **référence EN** | `84cd2a1`, `2f094d0`, `1d781d2`, `84dd55a` (+ `5382363`, tag `iws-volI-en-cs7c`) |
| CS8 | relecture critique indépendante, reproductibilité, manifeste bilingue, procédure | non commité (ce dossier) |

Bilan de CS8 : les références sont intègres et reproductibles. La concordance sémantique FR/EN a été vérifiée sur la totalité des sources du volume,
sans aucune divergence scientifique. Une divergence terminologique est à arbitrer (AR-01), les autres points sont mineurs, éditoriaux
ou documentaires. Limites : une seule relecture, et le corps des PDF n'a pas été relu page à page à l'écran (`CS8_rapport.md` §5).
