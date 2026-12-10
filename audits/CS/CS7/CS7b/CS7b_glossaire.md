# CS7b — Glossaire bilingue (compléments de CS7b)

Ce glossaire prolonge `../CS7a/CS7a_glossaire.md`, qui reste en vigueur sans modification. Les termes G-01 à G-28 restent ceux de CS7a, validés par A-CS-43 et A-CS-48. Les arbitrages A-CS-42 à A-CS-48 s'appliquent. La langue est l'anglais américain.

Les termes ci-dessous sont tirés du français à `461e28e` (`iws-volI-fr-cs6`). Ils sont **validés** (10 décembre 2026), avec les ajustements de G-35, G-42, G-44, G-50 et G-52. Les ajustements et les harmonisations générales sont appliqués au texte anglais en CS7c, pas en CS7b.

## Application des termes validés en CS7b

| id | application en CS7b |
|---|---|
| G-08 / A-CS-42 | *intermediate phase* est introduit dans la Partie III (l. 806 de l'anglais), là où le français CS4 dit « phase intermédiaire ». La phrase précise que les annexes l'appellent aussi *intermediate clock* (« que ces annexes appellent aussi horloge intermédiaire »). |
| G-27 | *intermediate clock* est conservé dans l'Annexe H (l. 7, 56, 63), car le français à 461e28e y dit toujours « horloge ». |
| G-09 | *separation depth* est employé là où le français dit « profondeur de séparation » (G l. 975, nouvelle phrase CS7b). Ailleurs, la forme historique est conservée dans les lignes retouchées (L l. 10, 657), alors que le français dit « séparabilité ». L'harmonisation générale vers *separability depth* reste en CS7c (§3). |
| G-17 | Les balises OUVERT et CHOIX deviennent OPEN et CHOICE ; CTRL est conservé. La définition de CTRL est traduite depuis la nomenclature française (Partie I, l. 28). |
| G-24 | *switch point* rend « point de bascule », défini en H (Cor. `cor:H-equation-seuil`), en I (Cor. `cor:I-localisation-bascules`) et en J. Ce n'est jamais *bifurcation point*. |
| G-05, G-06 | Les formes *interface cycle* et *periodic rest state* sont distinguées partout dans le nouveau texte (CS2, CS3, CS5). |

## Termes nouveaux (validés, A-CS de clôture de CS7b)

| id | français (461e28e) | anglais employé | remarque |
|---|---|---|---|
| G-29 | Note de certification | Certification note | Partie I, l. 40 |
| G-30 | certification concrète / abstraite | concrete / abstract certification | |
| G-31 | obligation (de preuve) ouverte ; obligation d'instanciation ouverte | open (proof) obligation; open instantiation obligation | paragraphes « Instanciation » de H à J |
| G-32 | argument de correspondance | correspondence argument | Lemme K.1, dont le statut est OPEN |
| G-33 | volet structurel / volet conditionnel | structural part / conditional part | Cor. `cor:K-horloge-ontologie` ; voir aussi L |
| G-34 | indiscernabilité | indistinguishability | K (ii), non étendue à toute expérience |
| G-35 | point adhérent ; être adhérent à | point in the closure; lie in the closure of | H, I, J, L. Validé avec ajustement (CS7b emploie encore *adherent point*). Adhérence ≠ accumulation : ne jamais rendre par *accumulation point* ou *limit point* |
| G-36 | intérieur relatif | relative interior | J, \(C^\circ\) |
| G-37 | accessibilité bilatérale | two-sided accessibility | I |
| G-38 | jauge admissible ; changement de jauge | admissible gauge; change of gauge | L, `annexe-L-jauges` |
| G-39 | pseudo-ultramétrique (sur les états) / ultramétrique (sur le quotient) | pseudo-ultrametric / ultrametric | la distinction est conservée (§6, CS3) |
| G-40 | quotient métrique | metric quotient | L |
| G-41 | seuil de séparation | separation threshold | L. À ne pas confondre avec une histoire séparatrice minimale |
| G-42 | regraduation | regrading | L, \(c'=g\circ c\). Validé avec ajustement. La définition et ses hypothèses (\(g\) croissante ; continuité au point de profondeur et \(g(+\infty)=+\infty\), ou infimum atteint, ou absence de séparateur avec \(g(+\infty)=+\infty\)) sont conservées |
| G-43 | injection isométrique | isometric injection | L, Cor. `cor:L-invariance-rebapteme` |
| G-44 | quotient d'observation complet ; quotient comportemental complet ancré | complete observation quotient; complete anchored behavioral quotient | G. Validé avec ajustement |
| G-45 | témoin d'existence autonome | self-contained existence witness | L, exemple à trois systèmes |
| G-46 | non-vacuité | non-vacuity | B, `annexe-energie-non-vacuite` |
| G-47 | solutions forcées | forced solutions | D, `annexe-resistance-solutions-forcees` |
| G-48 | premier passage ; temps de premier passage | first passage; first-passage time | E, Partie II |
| G-49 | monodromie réduite ; rayon spectral | reduced monodromy; spectral radius | E |
| G-50 | écart de période | period discrepancy | CS5. Validé avec ajustement |
| G-51 | protocole historique ; recalculé sous le protocole P4 | historical protocol; recomputed under the P4 protocol | CS5. Les deux ne sont jamais confondus |
| G-52 | compression sans hypothèse de linéarité | compression without a linearity assumption | H. Validé avec ajustement. Ce n'est pas « sans hypothèse structurelle » (§6, CS3) |
| G-53 | regraine ; état regrainé | reseeding; reseeded state | forme historique de H et I |

## Règles d'emploi reconduites

- **Nombres.** L'anglais garde le point décimal. Dans les intervalles, le point-virgule français est rendu par une virgule : \([1.02\,g_K,0.16]\).
- **Renvois.** On écrit `section~\ref` en minuscule en milieu de phrase. On écrit aussi `Appendix~\ref`, `Book~I–III` et, dans les tables, Prop., Def., Cor., App.
- **Conventions françaises.** Les conventions typographiques françaises ne sont pas transposées : pas d'espace avant le deux-points, pas de `~:`.

## Arbitrages de clôture appliqués en CS7b

- **A-CS-49.** Titre de `cor:K-horloge-ontologie` : *Detectable as a clock, ontologically undecidable* ; *active* est supprimé, car absent du titre français. La même expression française « indécidable comme ontologie » est rendue de même dans la table des énoncés et dans le registre de statut de K ; *active clock* y est conservé, car le français dit « horloge active ». L'indécidabilité est située dans le cadre observationnel déclaré (volet (ii), conditionnel) ; aucune portée algorithmique ou logique ne lui est attribuée.
- **A-CS-50.** Conclusion de K : *is not observable as soon as the two presentations produce the same executions*.
