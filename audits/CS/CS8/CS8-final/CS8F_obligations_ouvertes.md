# Volume I, version 1.0 — Obligations et questions ouvertes

Aucune de ces obligations n'a été résolue, généralisée ou reformulée par CS8 ni par CS8-final. Les lieux sont donnés par label ou par annexe ;
ils valent pour les deux langues.

## Preuves et identifications ouvertes

| id | objet | statut | lieu |
|---|---|---|---|
| O-1 | identité des exécutions des deux présentations état–loi | [OUVERT] ; K.2, K.3 (ii), K.5 et L (cas de l'Annexe K) en dépendent et restent [PROP-COND] | Annexe K, `lem:K-identite-executions` |
| O-2 | identification canonique des états des deux présentations (homéomorphisme requis pour les frontières ambiantes) | ouverte | Annexe K |
| O-4 | extinction approchée : bornes de stabilité (QO-74) | [PROP-COND], jamais employée comme théorème acquis | Annexe H, `prop:H-extinction-approchee` |
| O-17 | bornitude du système hybride complet | [PROP-COND] ; voir la précision ci-dessous | Partie I, `prop:t1-bornitude-conditionnelle` ; Annexe B |

**Précision sur la bornitude (O-17).** Le théorème conditionnel **admet un forçage non nul** dans ses hypothèses. La non-vacuité des conditions
suffisantes n'est établie, par un témoin explicite, qu'en l'absence de forçage (λ = 0, γ₁ = 0, u_max = 0 ; `prop:B-temoin-non-vacuite`). Aucun témoin n'est établi pour
B > 0 ni pour λ = 2. Cette absence de témoin **ne signifie pas que le théorème exclut tout forçage** : elle signifie que le volume ne montre pas de jeu de paramètres
forcé satisfaisant toutes les conditions. Par ailleurs, (S) est suffisante et non nécessaire.

## Instanciations à faire dans le modèle canonique

| id | objet | lieu |
|---|---|---|
| O-7 | cadre G : (O1)–(O4), classe des exécutions, attracteur de référence, convention avant/après saut | Annexe G |
| O-3 | cadre H : (E1), (E3), exactitude de l'extinction, carte d'écriture | Annexe H |
| O-5 | cadre I : (A3) complète, invariance des transitions par alignement, raccord exact avec H | Annexe I |
| O-6 | cadre J : coût, cellules, domaine relatif, factorisation, accessibilité | Annexe J |
| O-8 | jonction des Tomes II et III : instanciation hybride des cadres G à L sur le réseau du Tome I | Annexe G, Partie III |

## Questions ouvertes

| id | objet | lieu |
|---|---|---|
| O-9 | unicité du cycle de l'interface | Annexe E |
| O-10 | attractivité du cycle | Annexe E |
| O-11 | stabilité non linéaire du repos périodique | Annexe E |
| O-12 | franchissement spectral (g_F) | Annexe E |
| O-13 | monotonie du rayon spectral | Annexe E |
| O-14 | ordre analytique des quatre seuils (constaté numériquement seulement) | Annexe E |
| O-15 | bords des bandes, habituation scalaire, valeur exacte de g_H^R2, mémoire du partenaire | Annexe F |
| O-16 | plasticités non réalisables ; spectre minimal invariant des horloges actives | Annexe K |

Deux énoncés restent numériques ([PROP-NUM]) : les valeurs sur la branche résistante et la perte de stabilité à g_H.

La numérotation O-1 à O-17 est celle du bilan établi en CS8 (`../CS8_procedure_publication.md`, §8).
