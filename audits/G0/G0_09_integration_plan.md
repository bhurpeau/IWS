# G0.9-i — Plan d'intégration coordonné IWS / iws-lean (proposé, non exécuté)

**Statut :** proposition **soumise à validation explicite**. Aucune fusion, aucun tag et aucun push vers `main` ne sont exécutés avant cette validation. Chaque étape ci-dessous demande l'accord correspondant.

**Hors du plan :** la publication du tag `annex-a-certified-v4.33.1` (constat historique antérieur à G0, non traité) ; le déplacement d'un tag existant ; toute modification de Lean autre que documentaire ; tout arbitrage scientifique.

## 1. État de départ (vérifié en G0.9-h)

| Dépôt | Branche ou tag | Commit | Relation |
|---|---|---|---|
| IWS | `main` (local = `origin`) | `c74fa04` (= `g0-baseline`) | ancêtre de `harmonisation/g0` : **avance rapide possible**, sans commit de fusion |
| IWS | `harmonisation/g0` (local = `origin`) | `a914774` + commit de clôture G0.9-i | branche de travail du chantier |
| iws-lean | `main` (local = `origin`) et tag `annex-d-certified-v4.36.0` | `e9fb1a6` | ancêtre de `g0.9/documentation` : **avance rapide possible** |
| iws-lean | `g0.8-d/documentation` | `5aac567` | contenue dans `g0.9/documentation` |
| iws-lean | `g0.9/documentation` | `ed3c5bd` | branche documentaire finale (README et commentaires seulement) |

## 2. Choix proposés

1. **IWS** : intégration de `harmonisation/g0` dans `main` par **avance rapide** (`--ff-only`). L'historique du chantier est conservé tel quel, sans commit de fusion ni réécriture. Une demande de fusion GitHub peut servir de trace de revue avant l'avance rapide (option).
2. **iws-lean** : deux options.
   - **(A, proposée)** Avance rapide de `main` vers `ed3c5bd`. Les actualisations documentaires deviennent visibles sur `main`. Le tag `annex-d-certified-v4.36.0` reste sur `e9fb1a6`, qui demeure la référence de certification. Aucun fichier Lean n'est modifié en contenu formel.
   - **(B)** Laisser `main` sur `e9fb1a6` et conserver les deux branches documentaires comme références. Aucun changement de `main` d'iws-lean.
3. **Tag `iws-notations-v1.0`** (IWS uniquement) : tag **annoté** sur le commit de `main` résultant de l'avance rapide. Ce commit est identique au commit de clôture G0.9-i de `harmonisation/g0`. Message proposé :

   > iws-notations-v1.0 — corpus IWS harmonisé (volumes I et II, V5.17) et référentiel notationnel consolidé, issus du chantier G0 (g0-baseline c74fa04 → clôture G0.9). Ce tag n'est pas une certification mathématique intégrale d'IWS : la certification Lean de référence reste iws-lean e9fb1a6 (annex-d-certified-v4.36.0) ; questions ouvertes et réserves non bloquantes : audits/G0/G0_09_synthese_finale.md et RESERVES.md.

   Aucun tag n'est créé dans iws-lean.
4. **Release** (option, à décider séparément) : publication des PDF finaux et d'un fichier `SHA256SUMS` sous `iws-notations-v1.0`, sur le modèle de `g0-baseline`, avec les empreintes du manifeste final.

## 3. Préparation (sur `harmonisation/g0`, avant toute intégration)

1. **Appliquer la mise à jour validée du README** (`audits/G0/G0_09_controls/README_G09i.patch`).
2. **Adapter les deux contrôles** qui exigent aujourd'hui « `main` d'iws-lean = `e9fb1a6` » (`lean_doc_check.py --applique`, `lean_doc_check_G09e.py`), si l'option A est retenue. Nouvelle condition :
   - le tag de certification reste sur `e9fb1a6` ;
   - `main` vaut `e9fb1a6` (avant intégration) ou `ed3c5bd` (après intégration) ;
   - aucune autre valeur n'est admise.
   
   Les contrôles du contenu formel sont inchangés.
3. **Rejouer** les tests, l'ensemble des contrôles (`ctrl_all`), `manifeste_final.py --check` et les compilations.
4. **Commit de clôture G0.9-i** (synthèse, manifeste final, plan, README, contrôles adaptés, `STATUS.md`) ; push de `harmonisation/g0`.

## 4. Ordre des opérations (après validation)

| Étape | Opération | Contrôle avant | Contrôle après |
|---|---|---|---|
| 0 | Enregistrer les références de retour : IWS `main` = `c74fa04` ; iws-lean `main` = `e9fb1a6` ; têtes de branches ; tags | `git ls-remote` des deux dépôts = local ; arbres propres | — |
| 1 | iws-lean (option A) : `git switch main`, `git merge --ff-only g0.9/documentation`, `git push origin main` | `git merge-base --is-ancestor e9fb1a6 ed3c5bd` ; `lean_doc_check_G09e.py --applique` conforme | `main` local = `origin` = `ed3c5bd` ; tag inchangé sur `e9fb1a6` ; `lean_doc_check*.py` (adaptés) conformes ; aucune différence `.lean` hors commentaires entre `e9fb1a6` et `main` |
| 2 | IWS : `git switch main`, `git merge --ff-only harmonisation/g0`, `git push origin main` | `git merge-base --is-ancestor c74fa04 harmonisation/g0` ; tests et contrôles conformes sur `harmonisation/g0` | `main` local = `origin` = commit de clôture G0.9-i ; `g0-baseline` inchangé ; tests (120 ou plus) et `ctrl_all` rejoués sur `main` ; `manifeste_final.py --check` à jour |
| 3 | IWS : tag annoté `iws-notations-v1.0` sur `main`, puis `git push origin iws-notations-v1.0` | étape 2 conforme | tag local = `origin` → commit de clôture ; `g0-baseline` et `g0.1-inventaire-ref` inchangés |
| 4 | Compilations de contrôle depuis `main` (deux volumes, compagnons) | — | PDF égaux aux empreintes du manifeste final |
| 5 | (Option) Release `iws-notations-v1.0` | étape 4 conforme | empreintes des fichiers publiés = manifeste |
| 6 | Branches de travail **conservées** (`harmonisation/g0`, `g0.8-d/documentation`, `g0.9/documentation`) ; aucune suppression | — | — |

**Ordre retenu.** iws-lean d'abord : les références documentaires citées par IWS existent ainsi déjà sur la branche principale d'iws-lean au moment où IWS intègre. Avec l'option B, l'étape 1 est supprimée.

Les résultats de l'intégration (étapes 1 à 5) seront consignés après coup dans un court complément du rapport de clôture. Ce complément sera committé sur `harmonisation/g0`, puis intégré à `main` par la même avance rapide, **après le tag**, que ce complément ne modifie pas.

## 5. Conditions et procédure de retour à l'état antérieur

**Déclencheurs :**
- un contrôle « après » non conforme aux étapes 1 à 4 ;
- un écart entre local et `origin` ;
- une demande de l'auteur.

**Retour, avec accord explicite** (opérations sur des branches et tags partagés) :

| Élément | Opération de retour | Effet |
|---|---|---|
| Tag `iws-notations-v1.0` | `git tag -d iws-notations-v1.0` ; `git push origin :refs/tags/iws-notations-v1.0` | supprime le seul tag créé |
| IWS `main` | `git push --force-with-lease=main:<commit de clôture> origin c74fa04:main` ; puis `git switch main && git reset --hard c74fa04` en local | `main` revient à `g0-baseline` ; l'historique reste sur `harmonisation/g0` |
| iws-lean `main` (option A) | `git push --force-with-lease=main:ed3c5bd origin e9fb1a6:main` ; mise à jour locale équivalente | `main` revient à `e9fb1a6` ; le tag n'a jamais bougé |

- Les avances rapides n'ont créé aucun commit et les branches de travail sont conservées : le retour ne perd rien.
- `--force-with-lease` empêche d'écraser une modification intervenue entre-temps.
- Après un retour, on rejoue les contrôles de l'état de départ (§ 1) et on consigne l'incident.

## 6. Décisions demandées

1. Valider ce plan, son ordre et ses contrôles.
2. iws-lean : option A (avance rapide de `main` vers `ed3c5bd`) ou option B (aucune intégration).
3. Valider le message du tag `iws-notations-v1.0` et le principe d'une demande de fusion GitHub préalable (option).
4. Release `iws-notations-v1.0` avec PDF et empreintes : oui ou non.
5. Autoriser l'étape de préparation (§ 3) puis l'exécution (§ 4).
