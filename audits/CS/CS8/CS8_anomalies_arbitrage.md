# CS8 — Anomalies et propositions soumises à arbitrage

Statut : **validé le 12 décembre 2026**. Les suites données sont dans `CS8-final/CS8F_rapport.md`. À la date de ce document, rien n'était appliqué. Pour chaque point, l'option recommandée est indiquée en premier.
Les identifiants C-xxx renvoient au rapport `CS8_rapport.md` ; S8-xx et #xx renvoient à `CS8_ecarts_bilingues.csv`.

Aucune **divergence scientifique** n'a été trouvée. Un seul point de fond concerne la traduction (AR-01) ; les autres
sont des anomalies communes, des anomalies propres au français, ou des points éditoriaux et documentaires.

## A. À trancher avant la publication

### AR-01 — « amorçage / amorce » traduit par *preconditioning* (C-015, S8-02) — divergence sémantique (terminologique)

- FR : Partie II (chapitre sur l'amorçage par une variable lente de l'interface, `def:t2-amorcage-interface`, §30.2 « Amorçage »),
  Partie III (« amorce », « histoires amorcées »), Annexes E, F, H et table des énoncés.
- EN : 34 lignes emploient *preconditioning* (E 1, F 10, H 1, II 16, III 5, TABLE 1).
- Problème : le même mot anglais rend aussi le « préconditionnement historique » de la Partie I (*history-dependent preconditioning*).
  Il voisine en outre avec *preconditioner*, qui désigne la matrice M(τ) dans 11 lignes. Le lecteur anglais peut donc confondre une notion
  d'histoire d'interface avec une notion d'analyse numérique. Le terme est absent du glossaire G-01 à G-53, et le français n'a pas
  cette collision.
- Options :
  1. **(recommandée)** *priming*, avec *interface priming* et *priming episode* ; « histoires amorcées » → *primed histories* ;
     ajout d'une entrée au glossaire ; correction EN seulement, sur environ 34 lignes ;
  2. garder *preconditioning*, mais ajouter une note de terminologie qui le distingue de *preconditioner* et de *history-dependent preconditioning* ;
  3. statu quo.

### AR-02 — Couverture française (C-045, #40)

- **(recommandée)** FR : « IWS — Inner World System », puis « Volume I », puis le sous-titre français ; actualiser la date dans les deux langues (C-005).
- Alternative : statu quo, avec un écart #40 documenté.
- Cette modification rouvre la référence FR : nouveau commit de sources, nouveau manifeste et nouveau tag.

### AR-03 — Libellés sans accents des figures FR du Tome III (C-038, #46, AN-CS7c-04)

- **(recommandée)** Retracer les trois PNG FR par `cs7c_figures_III.py`, avec un dictionnaire FR accentué : mêmes données archivées,
  aucune simulation. Corriger ensuite la légende (« histoires réelles »). Contrôle : seules les zones de texte diffèrent.
- Alternative : statu quo, documenté comme limite historique.
- Cette correction rouvre la référence FR.

## B. Anomalies communes ou propres au français (non bloquantes)

| id | nature | proposition | effet |
|---|---|---|---|
| AR-04 (C-026, #50) | anomalie commune : en G l. 975, « profondeur de séparation » désigne ℓ (eq. `annexe-G-longueur-separation`), appelée partout ailleurs « profondeur de séparabilité ». L'arbitrage A-CS-54 a conservé *separation depth* côté EN en considérant les notions comme distinctes ; CS8 constate que l'équation citée est la même | harmoniser en « profondeur de séparabilité » / *separability depth* dans les deux langues, ou confirmer A-CS-54 | rouvre FR et EN |
| AR-05 (C-019) | coquille FR « puit positif » (Annexe D l. 42) | « puits » | rouvre FR |
| AR-06 (C-040) | « partie I » en minuscule (FR) | `\partname` = « Partie » | rouvre FR |
| AR-07 (C-039) | numéros collés au titre dans la table des matières (37.10–37.14, FR et EN) | élargir la boîte de numéro | rouvre FR et EN |
| AR-08 (C-041, C-043) | en-têtes sur les pages blanches et sur les pages de planches (FR et EN) | styles `empty` / `plain` | rouvre FR et EN |
| AR-09 (C-042) | métadonnées PDF vides (FR et EN) | `\hypersetup{pdftitle, pdfauthor, pdflang}` | rouvre FR et EN |

## C. Points linguistiques anglais (non bloquants, EN seulement)

| id | lieu | proposition |
|---|---|---|
| AR-10 (C-029, S8-03) | I l. 568 : *the inertia of ssc* | *the inertness of ssc*, comme ailleurs |
| AR-11 (C-032, S8-04) | K l. 330 : *A control pair* ; K l. 463 : *a control for* | *A witness pair* (cohérent avec K l. 273) ; *a witness of* |
| AR-12 (C-034, S8-05) | L, section « Arbre de séparabilité » : *Separation tree* | *Separability tree* |
| AR-13 (C-003, S8-06) | titre de l'Annexe L : *Ultrametric and separability* | *Ultrametrics and separability* |
| AR-14 (C-001, S8-01) | `\backmatter` en EN, sans effet | supprimer |

## D. Documentation et dépôt (sans effet sur les PDF)

| id | proposition |
|---|---|
| AR-15 (C-009) | rectifier l'écart #52 dans le rapport de clôture ; ne pas réécrire CS7c |
| AR-16 (C-011) | mettre à jour `etat_EN` (JOURNAL_FR) et `etat_integration` (JOURNAL_EN) dans un commit documentaire de clôture ; documenter le nouveau sha de JOURNAL_FR, qui figure au manifeste FR |
| AR-17 (C-010) | manifeste de publication avec des noms de PDF relatifs |
| AR-18 (C-007, C-013) | actualiser l'état IWS-Lean dans `README.md` (`e9fb1a6` → `19ce946`) |
| AR-19 (C-008) | supprimer `.git/refs/.DS_Store`, fichier hors objets, qui déclenche `badRefName` dans fsck |

## E. Décision de cadrage

Les sections A et B touchent les sources, donc les empreintes des PDF publiés. Deux voies sont possibles :
- **voie 1 (recommandée)** : publier v1.0 sur les références actuelles (`iws-volI-fr-cs6`, `iws-volI-en-cs7c`), qui sont scientifiquement
  concordantes, et regrouper AR-01 à AR-14 dans une v1.1 avec un cycle FR+EN complet ;
- **voie 2** : appliquer d'abord AR-01, AR-02 et AR-03, et éventuellement AR-04 à AR-14 ; recompiler, régénérer les manifestes
  et faire une courte relecture de contrôle ; puis publier v1.0.

AR-01 est le seul point qui pourrait gêner un lecteur anglais sur le fond. Si la publication anglaise est prioritaire, la voie 2 limitée à AR-01 est raisonnable.
