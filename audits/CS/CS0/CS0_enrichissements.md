# CS0 — Arbitrage proposé des enrichissements analytiques

Statut : **validé** (validation de CS0, 8 décembre 2026 ; arbitrages : `CS0_conception.md`, § 9). Aucun résultat Lean n'est considéré comme devant
figurer automatiquement dans le manuscrit. Critères : **apport scientifique** (le résultat
change-t-il ce que le lecteur peut affirmer ?), **nécessité** (comble-t-il une insuffisance ou
évite-t-il une lecture fautive ?), **coût rédactionnel** (longueur, notations nouvelles,
propagation).

Traitements : **CORPS** (corps d'un livre), **ANN** (annexe), **MENTION** (mention synthétique
avec renvoi à Lean, sous réserve de A-CS-08), **LEAN** (corpus formel seul), **RES** (réserve).

## 1. Tableau d'arbitrage

| CS0 | Enrichissement | Traitement | Apport | Nécessité | Coût | Justification |
|---|---|---|---|---|---|---|
| 043 | E-E-cyc : existence d'un cycle ⇔ `g > g_K` | **CORPS** (livre II) + **ANN** (E) | élevé | élevée | faible | Requalifie une observation numérique d'existence en théorème ; le livre II peut séparer existence (démontrée), unicité et attractivité (ouvertes / numériques) |
| 048 | Trois caractérisations de `g_K` | **MENTION** (livre II) + ANN (E) | élevé | moyenne | faible | Justifie l'interprétation de `g_K` comme seuil d'activité |
| 042 | E-E-seq : suite infinie d'événements | **ANN** (E) | moyen | élevée (appui de PD-E-χ) | faible | Donne un contenu exact à « activité soutenue » |
| 041 | E-E-R1dyn : transport dynamique local de `g_c` | **ANN** (E) + phrase livre II | moyen | moyenne | moyen | Distingue les trois transports (quasi-statique, dynamique, spectral) |
| 045, 046 | Déterminant de la monodromie, forme exacte | **ANN** (E) | moyen | moyenne | moyen | Contrôle analytique des calculs de Floquet ; avertissement « det < 1 n'est pas la stabilité » indispensable |
| 049 | Décroissance, critère de Jury réduit | **ANN** (E) | moyen | faible | moyen | Couvre les conventions pré/post-saut ; utile à F |
| 044 | Identité de bilan | **LEAN** (mention dans 046) | faible | — | — | Conséquence immédiate |
| 050 | Enrichissements mineurs de E | **LEAN** | faible | — | — | Sans incidence sur le texte |
| 047 | E-E-int | aucun (déjà présent) | — | — | — | Certification, non enrichissement |
| 017 | E-B-S : `(S)` ⇔ ε admissible | **ANN** (B) | moyen | moyenne | faible | Clarifie le statut algébrique de `(S)` |
| 018 | E-B-nonvac : témoin `λ = 0` | **ANN** (B) | élevé | élevée | faible | Montre que la région de bornitude n'est pas vide ; le livre I parle de « région explicite » |
| 013 | E-B-ε | **MENTION** (B) | faible | faible | très faible | Redondance d'une clause |
| 016 | E-B-comb | **MENTION** (B) | faible | faible | faible | Constantes exactes non exploitées |
| 014, 015 | E-B-c±, E-B-saut | **LEAN** | faible | nulle | — | Non utilisés |
| 065 | S1 : E1, E3, E6 (maximalité, coïncidence, stricte) | **ANN** (G), complément facultatif de N1 | élevé | moyenne | faible | Situe exactement la correction N1 |
| 065 | S1 : E4 (projection) | **ANN** (G), une phrase | moyen | moyenne | très faible | Relie le quotient ancré au quotient d'observation |
| 065 | S1 : E2, E5 | **MENTION** | faible | faible | faible | Variantes techniques |
| 066 | G6 (antitonie de `ℓ`) | **MENTION** (G, utile à L) | moyen | faible | faible | Déjà employé en L (PR-L-mon) |
| 066 | G7–G9 | **LEAN** | faible | — | — | Structure interne |
| 075 | G11b B1–B2 : existence-unicité sous forçage constant | **ANN** (D) | élevé | élevée | faible | Comble une insuffisance de démonstration des expositions |
| 076, 077 | B3–B5 : semi-flot, expositions, non-vacuité de `A` | **MENTION** (D) | moyen | moyenne | faible | Bonne définition de l'appropriation |
| 078 | B6 (invariance pour tout `β`) | **LEAN** | — | — | — | Propre à la formalisation ; aucune proposition manuscrite |
| 079 | B7 : exemple de lecture du bassin | **ANN** (G) | moyen | faible | faible | Exemple calculable du cadre abstrait |
| 094 | H–K : compression sans linéarité | **ANN** (H) + phrase livre III (§ compression) | élevé | moyenne | moyen | Le livre III attribue la compression à la linéarité (prop:t3-compression-sous-critique) ; le résultat montre que l'hypothèse n'est pas nécessaire à la compression |
| 094 | H–K : invariance sans suffisance ; activités ; couture sans transition ; comparaisons non fidèles | **ANN** (témoins brefs) | moyen | moyenne (délimitent CN-I-act, CN-J4, PR-K-comp) | faible | Contre-exemples qui justifient les corrections |
| 094 | H–K : I6(b), condition différentielle, frontières relatives, B-H1, B-H2 | **MENTION** | faible | faible | faible | — |
| 105 | L : jauges, quotient métrique, filtration, profondeurs infinie/nulle | **ANN** (L), section compacte | moyen | moyenne (appui de PR-L-c, PR-L-can) | moyen | Rend explicite la dépendance à la jauge |
| 105 | L : monotonie en coût, budgets non emboîtés, critère d'équivalence | **MENTION** | faible | faible | faible | — |
| 024 | C : extinction pour tout signe de `ζ` | aucun | — | — | — | Conforme au manuscrit |

Aucun enrichissement n'est proposé en **RES** : les réserves de recherche (CS0-111 à 119) ne sont
pas des enrichissements certifiés et restent hors CS.

## 2. Règles d'intégration (CS3)

1. Chaque enrichissement intégré cite ses **hypothèses exactes** (recopiées des déclarations Lean)
   et ses **limites** (colonne « non revendiqué » des dossiers).
2. Un enrichissement intégré dans un livre a sa démonstration ou son renvoi dans une annexe.
3. Aucun nom de déclaration Lean dans le corps des livres ; dans les annexes, seulement si A-CS-08
   le retient.
4. Chaque ajout est inscrit dans la table des énoncés avec son statut, et dans `JOURNAL_FR.csv`.
