# CS7c — Écarts bilingues résiduels (français 461e28e / anglais CS7c)

Statut : **validé** (10 décembre 2026 ; arbitrages A-CS-53 à A-CS-57). Chaque écart est listé un par un, avec sa justification. Les contrôles
structurels (`sorties/ctrl_cs7c.txt`) ne remplacent pas la validation sémantique.

## 1. Écarts du squelette (C2 : 39 blocs non concordants, `sorties/cs7c_ecarts_squelettes.csv`)

Référence CS7b : 33 blocs. CS7c en ajoute 11 et en fait disparaître 5 (§1.4).

### 1.1 Indices et texte en mode mathématique traduits (DH-04, DH-05, DH-07)

| # | fichier, lignes FR / EN | écart | justification |
|---|---|---|---|
| 1 | Partie I, 1165 / 1164 | `\mathcal L_{\mathrm{suivante}}` → `\mathrm{next}` | indice textuel traduit (DH-04) |
| 2 | Partie I, 1194 / 1193 | idem | DH-04 |
| 3 | Annexe K, 378 / 378 | `\gamma=\mathrm{constante}` → `\mathrm{constant}` | DH-05 |
| 4 | Partie III, 1265–1266 | `\text{l'épisode précédent …}` traduit | DH-07 |
| 5 | Annexe A, 953–954 | `\text{le graphe reste simple …}` traduit | DH-07 |
| 6 | Annexe C, 1962 | texte d'une planche en mode mathématique traduit | DH-07 |
| 7 | Annexe D, 2252–2259 / 2255–2262 | texte de la planche de synthèse (« signature spectrale de Hopf ») traduit | DH-07 (CS7b) |
| 8 | Annexe F, 1557–1565 | texte de planche traduit | DH-07 |
| 9 | Annexe H, 466 | « , la continuité de … en » → *, the continuity of … at* | DH-07 (CS7b) |
| 10 | Annexe H, 911 / 910 | `\text{(Théorème~\ref…)}` → *Theorem* | DH-07 ; renvoi identique |
| 11 | Annexe F, 574 | `d'ordre~\(4\)` → *fourth-order* | le nombre passe en toutes lettres (CS7b) |
| 12 | Annexe F, 589 | \([1{,}02\,g_K;0{,}16]\) → \([1.02\,g_K,0.16]\) | convention décimale et séparateur anglais ; valeurs identiques (CS7b) |

### 1.2 Reflux de lignes (DH-08) — aucun contenu en cause

| # | fichier, lignes FR / EN | catégorie |
|---|---|---|
| 13 | Partie I, 567 / après 566 | texte_suppression |
| 14 | Partie II, 1565 / après 1567 | texte_suppression |
| 15 | Annexe B, 14 / après 13 | texte_suppression |
| 16 | Annexe B, 146–148 / 145–146 | ordre |
| 17 | Annexe B, 658 / après 656 | texte_suppression |
| 18 | Annexe C, après 1900 / 1901 | insertion (`J_-`) |
| 19 | Annexe C, 1902 / après 1902 | suppression (`J_-`) — même symbole déplacé d'une ligne, paire avec 18 |
| 20 | Annexe D, 1952–1953 / 1955–1956 | ordre |
| 21 | Annexe E, 326–327 | ordre |
| 22 | Annexe E, après 1648 / 1649 | texte_insertion |
| 23 | Annexe G, 1073–1074 | ordre |
| 24 | Annexe G, 1229–1230 | ordre |
| 25 | Annexe H, 598 / après 597 | texte_suppression (*Assume:* fusionné, CS7b) |
| 26 | Annexe K, 428 / après 427 | texte_suppression |
| 27 | Annexe K, 539 / après 537 | texte_suppression |
| 28 | Annexe L, après 3 / 4 | texte_insertion (le français a joint deux lignes, CS7b) |

### 1.3 Écarts introduits par CS7c (mise en page et figures)

| # | fichier, lignes EN | écart | justification |
|---|---|---|---|
| 29–31 | Partie II, 99–108 | chaîne causale en `aligned` sur deux lignes (`&`, `\\`, `\end{aligned}`) | overfull de 62,9 pt ; texte et flèches identiques (CS7c-E-02) |
| 32–34 | Annexe D, 1896–1903 | encadré en `array{c}` sur deux lignes | overfull de 31,6 pt ; contenu identique (CS7c-E-03) |
| 35–39 | Partie II 633, 789 ; Partie III 1705, 2180, 2394 | `fig/scientifiques/…` → `fig/scientifiques/en/…` | figures anglaises (A-CS-45) ; originaux conservés |

### 1.4 Blocs disparus en CS7c (écarts résolus)

- Partie III l. 441 : `X_0\in\mathfrak X,` — la virgule est rétablie (DH-06, CS7c-E-01).
- `main.tex` : 4 blocs (texte_suppression et texte_insertion) liés à l'encadrement des planches, désormais identique au français (DH-01, CS7c-P-01, P-02).

## 2. Écarts hors squelette

| # | lieu | français | anglais | justification |
|---|---|---|---|---|
| 40 | couverture | `\title{IWS}` | `IWS --- Inner World System`, puis *Volume I* | demande CS7c.4 ; français inchangé avant CS8 ; sous-titre traduit conservé (structure des trois Tomes) |
| 41 | planches, tomes, table | Tome~I … | Book I … | G-16 |
| 42 | Partie II, tableaux | virgule décimale nue (`24,8`) | point (`24.8`) | C4 : valeurs identiques après normalisation (CS7b) |
| 43 | table des énoncés | colonnes 0,075 / 0,46 | 0,085 / 0,45 (largeur totale inchangée) | en-tête *Statement* plus long que *Énoncé* (CS7c-E-05) |
| 44 | Annexe B, B.12 | en-tête courant = titre | `\sectionmark` abrégé : *Difference from the abbreviated formulation* | en-tête trop large de 64,6 pt ; titre et table des matières inchangés (CS7c-E-04) |
| 45 | cinq figures | libellés français | libellés anglais | A-CS-45 ; données identiques (`figures/README.md`) |
| 46 | légende `fig:t3-frontiere-reponse` | *histoires reelles* | *real histories* | cite le libellé interne de la figure (CS7c-F-06) |
| 47 | « non-vacuité » | un seul mot | *non-vacuity* (conditions) / *non-emptiness* (ensembles) | sens mathématique exact en anglais (G-46) |
| 48 | K l. 353, III l. 2277 | « sous-déterminé », « sous-détermination » | *underdetermined*, *underdetermination* | traduction fidèle ; à distinguer de « indécidable » (A-CS-49) |
| 49 | K.6, K l. 239 | « indécidabilité de son support », « interdit seulement de décider si » | *undecidability of its support*, *only prevents deciding whether* | aligné en CS7c (AN-CS7b-08) |
| 50 | G l. 975 | « profondeur de séparation » | *separation depth* | le français dit « séparation » ; seule occurrence conservée (G-09) |
| 51 | III l. 438–441 | « Soit … \(X_0\in\mathfrak X\), soumise à » | *Consider … \(X_0\in\mathfrak X\), and subject it to* | virgule rétablie (DH-06) ; *it* désigne sans ambiguïté la réalisation \(X_0\) (A-CS-55) |
| 52 | bibliographie | titres et champs | identiques ; `\doilink` → `\href` | 13 DOI identiques (C7) |
| 53 | `iws-notations.sty`, `iws-unsrt-doi.bst` | — | identiques au français 461e28e | C3–C6 |

Les numéros de page diffèrent (337 pages dans les deux langues, pagination interne différente) ; les 541 labels et leurs
numéros imprimés sont identiques.
