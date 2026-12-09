# CS7.0 — Glossaire bilingue provisoire (volume I)

Statut : **provisoire**. Aucun terme n'est fixé avant la validation de CS7.0. Les termes marqués « à arbitrer »
attendent une décision.

Pour chaque terme, la table donne :

- le terme français de l'état de référence `iws-volI-fr-cs6` ;
- l'usage dans l'anglais historique (`e6d9c77:Volume_I/_EN_`), avec le nombre d'occurrences, insensible à la casse ;
- la proposition pour CS7.

L'adéquation a été vérifiée de trois façons : usage historique, cohérence avec les termes voisins, et collisions
avec le volume II (registre `notations/registry.yaml`).

Orthographe : l'anglais historique est en anglais américain (*behavior* 35, *neighborhood* 29). On compte trois
occurrences isolées de *behaviour*. La proposition est de garder l'anglais américain et d'harmoniser ces trois
occurrences en CS7c. La forme « behavioural » du programme est rendue par « behavioral ».

| id | français (référence) | anglais historique | proposition CS7 | statut | justification |
|---|---|---|---|---|---|
| G-01 | équivalence observationnelle | observational equivalence (1, table de G) | observational equivalence | confirmé | usage historique ; distinct de la congruence |
| G-02 | congruence comportementale | behavioral congruence (5) | behavioral congruence | confirmé | usage historique, orthographe américaine |
| G-03 | équivalence ancrée (16 ; ajout CS3) | — (absent) | anchored equivalence | proposé | terme nouveau ; calque sans collision |
| G-04 | lecture terminale (26) / lecture de chemin (31) | terminal readout (15) / path readout (11) | **à arbitrer** : *terminal readout / path readout* (recommandé) ou *terminal reading / path reading* (programme) | à arbitrer | « readout » rend partout la lecture ρ (133 occurrences) et coïncide avec II.PRES.READOUT ; une lecture terminale est une lecture au sens de ρ. *Reading* romprait cette famille et se confond avec la lecture du texte (« would interrupt the reading of the main text ») |
| G-05 | cycle de l'interface (expression réservée à l'orbite, Annexe E) | cycle of the interface (3) | **à arbitrer** : *interface cycle* (programme) ou *cycle of the interface* (historique) | à arbitrer | les deux sont adéquats ; la réservation définitionnelle de l'Annexe E plaide pour une forme figée et brève (*interface cycle*) |
| G-06 | repos périodique, état de repos périodique (19) | periodic rest state (2) | periodic rest state | confirmé | usage historique |
| G-07 | trace (197) | trace (160) | trace | confirmé | — |
| G-08 | phase intermédiaire / horloge intermédiaire θ (A-CS-33) | intermediate clock or slow phase (H 56), intermediate clocks (H 7), internal clock (III) | **à arbitrer** : *intermediate phase* pour θ, *intermediate clock* là où le français dit « horloge » | à arbitrer | A-CS-33 a fixé « phase intermédiaire » en français ; l'anglais historique dit d'abord « clock ». Il faut une forme unique pour θ. Concerne CS4-III-02 et CS4-III-03 |
| G-09 | profondeur de séparabilité (12) | separation depth (13) | **à arbitrer** : *separability depth* (programme, recommandé) | à arbitrer | « séparabilité » est rendu par *separability* (12, y compris le titre « Ultrametric and separability ») ; *separation depth* rompt la famille. Changement de 13 occurrences en CS7c |
| G-10 | activité locale ; localement actif | local activity (2) ; locally active (1) | local activity ; locally active | confirmé | usage historique (I, paragraphe défini) |
| G-11 | accessibilité (28) ; accessible | accessibility (20) ; accessible (48) | accessibility ; accessible | confirmé | vérifier en CS7b les ajouts CS (28 contre 23 occurrences françaises en g0) |
| G-12 | frontière relative (6) | relative boundary (4) | relative boundary | confirmé | usage historique ; deux ajouts CS à traduire |
| G-13 | quotient observationnel (1 ; ajout CS) | — | observational quotient | proposé | parallèle à G-01 |
| G-14 | profondeur, couture, pli, sonde, contenu survivant, état lent, appropriation, Kairos | depth, seam (17), fold (34), probe (206), surviving content (30), slow state (28), appropriation (90), Kairos (53) | inchangés | confirmé | usage historique stable |
| G-15 | Annexe | Appendix (107), Appendices (10) ; aucun « Annex » hors noms de fichiers | Appendix | confirmé | conforme au programme et à l'usage ; CS6-TERM-01..05 déjà couverts |
| G-16 | volume ; Tome I–III | this volume ; Book I–III (70) | Volume I, composed of three Books | confirmé | « Book » est l'usage historique (macro `\tome`, planches) ; aucune page de titre ne dit « Volume I » dans les deux langues |
| G-17 | balises de statut CHOIX, OUVERT ; PROP, PROP-COND, PROP-NUM, DEF, NUM, CONJ, INTERP ; CTRL (ajout CS) | CHOICE, OPEN ; mêmes sigles pour les autres | CHOICE, OPEN ; sigles identiques ; **CTRL à confirmer** | confirmé, sauf CTRL | les 86 balises historiques correspondent une à une ; CTRL est apparu après G0 |
| G-18 | résolution d'observation 𝔯 (G0, C1) | resolution (64), observation resolution (2) | observation resolution | proposé | désignation G0 (C1) ; à harmoniser en CS7a avec la macro sémantique |

## Termes à arbitrer avant CS7a ou CS7c

G-04, G-05, G-08 et G-09 (voir AN-CS7-05). G-08 conditionne deux lignes du journal (CS4-III-02 et CS4-III-03), classées
« nécessitant un arbitrage » dans `CS7_0_correspondance_journal.csv`. G-17 (CTRL) peut être tranché en CS7c.
