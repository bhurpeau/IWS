# Reproduction des contrôles CS et de la compilation du volume I (français)

État de référence : branche `consolidation/cs`, états CS6 (voir `reference_CS7/MANIFESTE_FR.txt`).

## 1. Environnement

Deux interpréteurs interviennent ; ils sont distincts et doivent être documentés séparément.

| Rôle | Interpréteur | Version vérifiée | Paquets |
|---|---|---|---|
| Contrôles CS (`audits/CS/*/scripts/*.py`), `check_macros_latex.py` | `python3` du système, invoqué par `python3 -I` | CPython 3.15.2 (Homebrew, `/opt/homebrew/bin/python3`) | bibliothèque standard seule ; PyYAML **absent** |
| Outils notationnels (`check_notations.py`, `render_registry.py`, `registry_io.py`), suite G0, scripts appelés par les contrôles CS au moyen de `.venv-g0/bin/python` | `.venv-g0/bin/python` | CPython 3.15.2 (`/opt/homebrew/opt/python@3.15/bin/python3.15`, voir `.venv-g0/pyvenv.cfg`) ; pip 26.2.2 | PyYAML 6.0.2, implémentation Python pure (`yaml.__with_libyaml__` = False) |
| Compilation | TeX Live 2026 : pdfTeX 1.40.29, BibTeX 0.99e | — | style local `Volume_I/iws-unsrt-doi.bst` |

La compatibilité de PyYAML 6.0.2 avec un autre interpréteur n'est pas supposée : seule la combinaison
CPython 3.15.2 + PyYAML 6.0.2 a été vérifiée. Le `python3` du système ne dispose pas de PyYAML ; les contrôles CS
n'en ont pas besoin, mais ils appellent `.venv-g0/bin/python` pour les outils notationnels et la suite G0, et se
rabattent sur `python3` (qui échoue alors sur `import yaml`) si `.venv-g0` est absent. L'environnement
`.venv-g0` est donc une condition des contrôles. `python-yq` n'est requis par aucun outil.

Création de l'environnement (une fois ; `.venv-g0` n'est pas versionné, voir `.gitignore`) :

```bash
/opt/homebrew/opt/python@3.15/bin/python3.15 -m venv .venv-g0 && .venv-g0/bin/pip install -r audits/CS/requirements-cs.txt
```

**Reconstruction vérifiée (CS6, clôture).** Un environnement temporaire propre a été créé hors du dépôt avec
l'interpréteur ci-dessus, puis `pip install -r audits/CS/requirements-cs.txt` : installation de PyYAML 6.0.2 seul
(`pip freeze` : `PyYAML==6.0.2`, identique à `.venv-g0`). Avec cet environnement, `check_notations.py` est conforme
et `render_registry.py --check` régénère à l'identique les fichiers du référentiel.

## 2. Compilation du volume

```bash
audits/CS/CS6/scripts/manifeste_cs6.sh /chemin/vers/un/dossier/de/compilation
```

Le script copie `Volume_I/` hors `_EN_`, enchaîne `pdflatex`, `bibtex`, `pdflatex` ×2, et écrit
`audits/CS/CS6/reference_CS7/MANIFESTE_FR.txt`. Il fixe `SOURCE_DATE_EPOCH` à la date du commit `ae032a1` et pose
`FORCE_SOURCE_DATE=1`, si bien que l'empreinte du PDF ne dépend que des sources et de la chaîne TeX. Deux compilations
successives ont donné la même empreinte. Sans ces variables, le PDF porte la date de compilation et son empreinte
varie.

## 3. Contrôles (racine du dépôt, séquentiellement)

Les contrôles partagent l'arbre de travail : la suite G0 réécrit puis restaure des fichiers de `audits/G0`
(`git checkout`), et les compilations de contrôle des notations écrivent des fichiers temporaires. Il ne faut
**jamais** les lancer en parallèle, ni pendant une édition du volume.

```bash
.venv-g0/bin/python -I notations/scripts/check_notations.py
```

```bash
.venv-g0/bin/python -I notations/scripts/render_registry.py --check
```

```bash
python3 -I notations/scripts/check_macros_latex.py
```

```bash
python3 -I audits/CS/CS6/scripts/ctrl_cs6.py
```

`ctrl_cs6.py` exécute `ctrl_cs4.py`, qui exécute `ctrl_cs5.py`, lequel enchaîne `ctrl_cs3.py`, `ctrl_cs2.py`, la
suite G0 et `ctrl_cs1.py`. Les outils de journal et de correspondance :

```bash
python3 -I audits/CS/CS6/scripts/journal_cs6.py
```

```bash
python3 -I audits/CS/CS6/scripts/correspondance_cs6.py preCS_e6d9c77=AUX … CS6=AUX audits/CS/CS6/CS6_correspondance_numeros.csv
```

(les `main.aux` des états historiques s'obtiennent par `git archive <commit> Volume_I` puis la même chaîne de
compilation).

## 4. Reproductibilité historique et conformité actuelle

Les deux notions sont distinctes.

* **Conformité actuelle** : `ctrl_cs6.py` vérifie l'état présent par rapport à l'état CS4 et classe
  explicitement les écarts que les contrôles antérieurs, inchangés, signalent.
* **Reproductibilité historique** : chaque contrôle antérieur (`ctrl_cs1` à `ctrl_cs5`, `ctrl_cs4`) décrit l'état
  qu'il a certifié. Exécuté sur l'état courant, il signale des écarts attendus, qui sont classés par le contrôle
  suivant sans être corrigés. Pour reproduire exactement la conclusion d'un contrôle antérieur, il faut l'exécuter
  sur une copie de travail au commit correspondant (`git worktree add … <commit>`), avec le même environnement.
* Les états historiques de la compilation (pré-CS `e6d9c77`, fin de CS1 `67b69bf`, CS2 `f197838`, CS3 `96cbbaf`, CS5
  `f362582`, CS4 `ae032a1`) ont été recompilés en CS6 sans erreur : 309, 312, 319, 330, 332 et 334 pages.
* Les dépôts de calcul historiques (IWS_1, IWS_2, IWS_minimality_package) et IWS-Lean ne sont pas exécutés par ces
  contrôles ; seuls leurs commits et l'état de leur arbre de travail sont vérifiés.

## 5. Écarts attendus des contrôles G0 (CS6)

Le registre courant diffère de l'archive G0 `reference_305` pour l'objet `I.R2.EVENT_THRESHOLD` (A-CS-39 : forme
canonique symbolique de g_K). Deux tests de la suite G0 échouent pour cette raison, de façon attendue :
`test_G09.ConsolidationG09.test_historique_conserve` et `test_construction_conforme_et_decomptes`. `ctrl_cs6.py`
(C6) vérifie que l'ensemble des échecs est exactement celui-ci, augmenté des dix échecs antérieurs classés par
les contrôles CS1 à CS5.

## 6. Compilations de contrôle de la référence

```bash
audits/CS/CS6/scripts/manifeste_cs6.sh <commit de référence> /chemin/vers/un/dossier
```

Deux compilations à partir des sources extraites du commit (`git archive`) ; les PDF doivent être identiques.
