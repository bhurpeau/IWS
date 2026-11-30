# G0.6 — Référentiel canonique et macros sémantiques

**Statut : validée et clôturée le 30/11/2026 (§ 8).** Aucun manuscrit n'est modifié.

G0.6 transforme le registre consolidé (G0.5e) en un référentiel exploitable. Aucun arbitrage scientifique n'est rouvert. Les identifiants sémantiques du registre sont conservés tels quels.

## 1. Architecture et génération

**Une seule source rédigée :** `notations/policy_G06.yaml`. Elle contient 16 macros, 12 conventions, 20 motifs de contrôle et 10 contrôles manuels, chacun rattaché à ses décisions du journal.

**Tout le reste est généré.** `notations/scripts/render_registry.py` lit la politique, le registre consolidé, la table et le catalogue, et produit :

| Fichier généré | Contenu |
|---|---|
| `notations/canonical.yaml` | référentiel canonique : un enregistrement par objet du registre (305) |
| `notations/conventions.yaml` | conventions, règles des macros, réservations V5.16 |
| `notations/forbidden_patterns.yaml` | motifs de contrôle des notations remplacées et contrôles manuels |
| `notations/latex/iws-notations.sty` | macros sémantiques |
| `notations/latex/test_iws_notations.tex` | document de test isolé |
| `notations/NOTATIONS.md` | documentation lisible |

- Chaque fichier porte un en-tête « généré, ne pas éditer ».
- `render_registry.py --check` régénère tout en mémoire et compare aux fichiers présents : c'est le contrôle de reproductibilité.
- Les trois états restent séparés :
  - **historique** : champs du registre, inchangés ;
  - **cible arbitrée** : bloc `consolidation_G05` du registre, repris dans `canonical.yaml` ;
  - **appliqué** : G0.7, rien à ce jour.

**Point soumis à validation.** Le champ `notation_canonique` du registre reste vide. C'est `canonical.yaml` qui porte le référentiel canonique, généré à partir du registre. Recopier les notations dans le registre dédoublerait l'information sans rien ajouter. Si tu préfères cette recopie, elle peut être générée de la même façon, mais la règle de validation de G0.2 (`link_registry.py`) devra alors être adaptée.

## 2. Référentiel canonique

| Statut | Objets | Sens |
|---|---|---|
| `cible_arbitree` | 42 | au moins une notation remplacée par une décision ; à appliquer en G0.7 (61 alias historiques) |
| `conservee_arbitree` | 135 | objet examiné par une décision ; notation conservée |
| `conservee_sans_arbitrage` | 128 (volume I 83, volume II 41, compagnons 4) | aucune décision ; notation historique, **non présentée comme arbitrée** |

**Les six distinctions demandées sont présentes :**

| Distinction | Où elle figure | Décompte |
|---|---|---|
| Objets structurants avec macro dédiée | `categorie: objet_structurant` | 9 objets |
| Familles paramétrées | `famille_parametree` | 7 objets |
| Symboles de famille | `symbole_de_famille` : \mathcal Q, \mathcal F, indices ajoutés à l'emploi | 5 objets |
| Notations locales, sans macro | `notation_locale` | 284 objets |
| Alias historiques | `alias_historiques` (historique, cible, décisions, application G0.7) | 61 |
| Dérogations motivées | `derogations` : Φ-1, k, r | 3 |
| Correspondances Lean | `lean` | 9 |

**Autres informations reprises :**
- 14 désignations de référence ;
- 5 objets du volume II portent un drapeau « provisoire » (B0) : quatre ont un statut scientifique provisoire, et \mathcal P_k(Σ) une notation provisoire.

## 3. Macros sémantiques

Règles de la politique : macro réservée aux objets structurants, récurrents et arbitrés ; préfixe `\IWS` ; aucune redéfinition des macros existantes (`\IWS`, `\Hyb`, `\X`, `\Sstruct`, `\M`… du volume II ; `\vth`, `\eps`, `\D`… des compagnons) ; mode mathématique.

| Macro | Rendu | Décisions | Origine |
|---|---|---|---|
| `\IWSRes` | 𝔯 | C1, C2 | demandée (C1) |
| `\IWSReal` | 𝔛 | S1, C2 | demandée (C2) |
| `\IWSProbe`, `\IWSProbeDom` | 𝔲, 𝔘 | C8–C10 | demandées |
| `\IWSRespMap` | \mathcal Q (symbole de famille) | C8–C10 | demandée |
| `\IWSFront` | \mathcal F (symbole de famille) | C7 | « éventuelle » (C7) |
| `\IWSDiag` | θ_D | C9 | demandée |
| `\IWSResp[r]{X}{H}`, `\IWSGlobResp[B]` | \mathcal R_X^𝔯(\mathcal H), \mathcal R^{𝔅,𝔯} | S4, C1, D-A1 | demandées (D-A1) |
| `\IWSMem`, `\IWSContents` | \mathbf s, \mathcal C | D-A3 | « éventuelles » (D-A3) |
| `\IWSClass` | 𝔅 | C3 | **proposée en G0.6** |
| `\IWSObs[r]` | \mathcal Y_𝔯 | C1 | **proposée en G0.6** |
| `\IWSEquiv[B]` | ∼_{𝔅,𝔯} (relation) | C1, D-A4 | **proposée en G0.6** |
| `\IWSSepDepth[B]`, `\IWSSepDist[B]` | ℓ_{c,𝔅,𝔯}, d_{c,𝔅,𝔯} | S6, C6, S3, C1 | **proposées en G0.6** |

- **Macros proposées en G0.6 :** les cinq macros marquées en gras n'ont été demandées par aucune décision. Je les propose parce que ce sont des familles indexées par la résolution : la macro garantit la propagation de 𝔯 (C1). Elles sont à valider ou à retirer.
- **Pas de macro**, car ce sont des notations locales : R_∞, \widehat R, a_g, a_x, D_r, d_𝔯, j_0, \mathcal A_1, K_e, ainsi que les notations conservées sans changement.
- **Monoïde d'histoires :** il n'y a pas d'alias croisé. Le volume I garde \mathfrak M et le volume II `\M`, conformément à C3, même si X013 est une identité établie.

**Règles d'emploi fixées par les contrôles :**
- **Groupement :** chaque macro se développe en un groupe. Une macro sans argument s'emploie donc telle quelle en indice, en exposant et sous un accent (`x_\IWSRes`, `\widehat\IWSRespMap`).
- **Macros à arguments :** comme toute commande à arguments, elles s'écrivent entre accolades en indice et en exposant (`x_{\IWSObs}`).
- **Relations :** une macro de relation est un atome `\mathrel{…}`, ce qui conserve l'espacement de relation (`X\IWSEquiv Y`).

## 4. Contrôles LaTeX (document de test isolé)

`notations/scripts/check_macros_latex.py` travaille dans un répertoire temporaire ; aucune sortie n'est écrite dans le dépôt.

| Contrôle | pdflatex | lualatex | xelatex |
|---|---|---|---|
| 89 comparaisons de rendu (largeur, hauteur, profondeur) entre chaque macro et sa notation cible : seule, en indice, en exposant, sous accent, avec arguments optionnels, en composition et en contexte (relations, flèches, quotients) | 89 / 89 | 89 / 89 | 89 / 89 |
| 3 témoins négatifs (relation groupée, glyphe différent, indice différent) : le contrôle doit détecter la différence | 3 / 3 | 3 / 3 | 3 / 3 |
| Compatibilité avec les macros du préambule du volume II, chargées avant ou après la feuille de style | conforme | conforme | conforme |

**Défauts détectés puis corrigés pendant la construction :**
1. Une définition `\newcommand{\X}{…}` consommait les accolades du corps : `x_\IWSDiag` donnait un double indice. Le générateur produit désormais `{{…}}`.
2. Une macro à argument optionnel ne peut pas s'employer sans accolades en indice. C'est devenu une règle d'emploi.
3. Une relation enveloppée dans un groupe perd son espacement. `\IWSEquiv` est défini avec `\mathrel`, et un témoin négatif couvre ce cas.

Un défaut de même nature avait été relevé en G0.5e : écrire `a_xx` au lieu de `a_{x}x`. Il est désormais couvert par la convention CONV-12 et par les contrôles de `consolidate_G05e.py`.

## 5. Contrôles lexicaux des manuscrits

`notations/scripts/check_notations.py` lit les manuscrits sans les modifier et applique les 20 motifs de `forbidden_patterns.yaml`.

- **Portées :** fichiers ; bornes textuelles par étiquette de section (et non par numéro de ligne, qui changerait en G0.7) ; bornes Unicode, pour ne pas capter les lettres des mots français (« reçu », « qu'il », « Définissons »).
- **Codes de sortie :** 0 conforme ; 1 occurrences restantes ou écart d'inventaire ; 2 erreur de configuration.
- **Mode `--inventaire`** [CTRL] : sur l'état actuel des manuscrits, les 20 motifs retrouvent exactement les inventaires des décisions.

  | Motifs | Inventaires retrouvés |
  |---|---|
  | ρ, Ω (livre III), Ω (annexes H–K), u (livre III), u (livre II) | 395, 28, 72, 53, 4 |
  | ϑ, Σ_ext, Σ (annexes I–K) | 40, 6, 34 |
  | \boldsymbol s, \mathcal S, D (annexe J) | 6, 3, 12 |
  | C (livre I, annexe B), a_1 et a_2 (annexe D, livre II) | 4 et 5 ; 8 et 5 |
  | R_b, \mathcal G_N, \mathcal A (livre II) | 14, 1, 3 |
  | « profondeur comportementale », « K = 7 » | 1, 3 |

  Pour a_1, a_2 dans l'annexe D, il y a 8 occurrences sur les 7 sites de D-B4 : la l. 721 en porte deux. Après G0.7, chaque motif doit retomber à 0.
- **Limites :** un motif borne une portée sans prouver l'identité de chaque occurrence. Les dix contrôles non lexicaux (terminologie, j_0, qualifications de θ, définition de l'application globale…) restent manuels ; ils sont listés dans `forbidden_patterns.yaml`.

## 6. Contrôles

| Contrôle | Résultat |
|---|---|
| Politique | [CTRL] décisions citées existantes ; objets existants ; noms de macros uniques, conformes et sans collision ; motifs compilables ; exemples interdits détectés et autorisés ignorés |
| Reproductibilité | [CTRL] `render_registry.py --check` : fichiers identiques à la régénération |
| Identifiants | [CTRL] les 305 identifiants du registre, dans le même ordre |
| LaTeX | [CTRL] § 4, trois moteurs |
| Inventaire lexical | [CTRL] § 5 : 20 / 20 conformes |
| Tests | [CTRL] 59 tests OK (47 antérieurs, 12 nouveaux : `tests/test_canonical.py`, compilation pdflatex comprise) |
| Non-régression | [CTRL] `consolidate_G05e.py --check`, `build_collisions.py`, `build_crosswalk.py`, `check_regression.py` : conformes ; registre, table et catalogue inchangés depuis `7765739` |
| Sources et dépôts | [CTRL] manuscrits, figures, compagnons inchangés ; iws-lean, IWS_minimality_package, IWS_1 propres |

**Contrôle impossible à ce stade :** la compilation des volumes avec les macros appliquées relève de G0.7.

## 7. Points soumis à validation

1. Architecture : une source de politique et des livrables générés ; `notation_canonique` du registre laissé vide (§ 1).
2. Les cinq macros proposées sans demande explicite : `\IWSClass`, `\IWSObs`, `\IWSEquiv`, `\IWSSepDepth`, `\IWSSepDist` (§ 3).
3. Les noms des macros (préfixe `\IWS` et casse mixte) et les règles d'emploi (§ 3).
4. Le statut `conservee_sans_arbitrage` des 128 objets qu'aucune décision n'a touchés (§ 2).

## 8. Validation et clôture (30/11/2026)

L'auteur valide :
1. l'architecture de génération depuis `policy_G06.yaml` et le registre consolidé, et `canonical.yaml` comme référentiel canonique généré ;
2. le champ `notation_canonique` du registre **laissé vide** pour éviter la duplication. Ce champ vide ne signifie pas l'absence de notation canonique : la précision figure dans la politique (`meta.notation_canonique_registre`), dans l'en-tête de `canonical.yaml` et dans `NOTATIONS.md` ;
3. les cinq macros supplémentaires (`\IWSClass`, `\IWSObs`, `\IWSEquiv`, `\IWSSepDepth`, `\IWSSepDist`). Leur rôle est **strictement notationnel** : une règle ajoutée à la politique précise qu'une macro n'introduit aucune hypothèse, identification ni relation scientifique, et que deux objets rendus par des macros voisines ne sont pas identifiés pour autant ;
4. les conventions de nommage, de groupement des arguments et de classe typographique des relations ;
5. le statut `conservee_sans_arbitrage` des 128 objets non touchés, qui ne sont pas présentés comme individuellement arbitrés ;
6. les contrôles de génération, les compilations sur les trois moteurs, les 89 comparaisons positives et les trois témoins négatifs.

Modifications de clôture : deux champs ajoutés à `meta` de la politique (`notation_canonique_registre`, `validation`) et une règle sur le rôle des macros ; livrables régénérés. Aucune macro, convention, aucun motif ni statut d'objet n'est modifié. Les contrôles du § 6 ont été rejoués après régénération : tous conformes.

G0.6 est clôturée. G0.7 est en préparation (`G0_07_application_plan.md`) ; aucune transformation n'est engagée avant validation.
