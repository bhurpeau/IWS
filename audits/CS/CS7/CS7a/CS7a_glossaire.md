# CS7a — Glossaire bilingue (état validé et compléments de CS7a)

Ce glossaire remplace la version provisoire de CS7.0 (`../CS7_0/CS7_0_glossaire.md`, conservée).

Les arbitrages rendus à la validation de CS7.0 sont appliqués :

- A-CS-42 : θ ;
- A-CS-43 : glossaire ;
- A-CS-44 : statuts.

L'orthographe est l'anglais américain : *behavioral*, *neighborhood*. Les trois occurrences de *behaviour* seront harmonisées en CS7c.

## Termes validés (A-CS-43)

| id | français | anglais retenu | remarque |
|---|---|---|---|
| G-01 | équivalence observationnelle | observational equivalence | |
| G-02 | congruence comportementale | behavioral congruence | |
| G-03 | équivalence ancrée | anchored equivalence | terme apparu en CS ; employé en CS7b |
| G-04 | lecture terminale / lecture de chemin | terminal readout / path readout | « readout » rend aussi la lecture ρ |
| G-05 | cycle de l'interface | interface cycle | la forme historique *cycle of the interface* (3 occurrences) sera remplacée en CS7c |
| G-06 | (état de) repos périodique | periodic rest state | |
| G-07 | trace | trace | variable dynamique (A-CS-42) |
| G-08 | phase intermédiaire (θ, Tome III et annexes concernées) | intermediate phase | A-CS-42 : *clock* seulement là où le texte parle d'une horloge. Aucune identité entre la trace dynamique et la phase abstraite ne doit être établie par la traduction |
| G-09 | profondeur de séparabilité | separability depth | les 13 occurrences historiques de *separation depth* seront remplacées en CS7c ; CS7a l'applique à `main.tex`, où G0 a introduit le terme |
| G-10 | activité locale | local activity | |
| G-11 | accessibilité | accessibility | |
| G-12 | frontière relative | relative boundary | |
| G-13 | quotient observationnel | observational quotient | |
| G-14 | couture, pli, sonde, contenu survivant, état lent, appropriation, Kairos | seam, fold, probe, surviving content, slow state, appropriation, Kairos | |
| G-15 | Annexe | Appendix / Appendices | |
| G-16 | volume, Tome I–III | Volume I, Book I–III | |
| G-17 | balises de statut | CHOICE, OPEN pour CHOIX, OUVERT ; CTRL conservé dans les deux langues (A-CS-44) ; autres sigles inchangés | la définition de CTRL sera traduite en CS7b depuis la nomenclature française stabilisée |
| G-18 | résolution d'observation 𝔯 | observation resolution | appliqué en CS7a (Partie III, Annexe L) |

## Termes fixés en CS7a (changements G0)

Ces termes sont tirés du français à `iws-notations-v1.0`. Ils sont validés (A-CS-48).

| id | français (v1.0) | anglais employé | justification |
|---|---|---|---|
| G-19 | équivalence de présentations état--loi (de la plasticité) | state--law presentation equivalence (for plasticity) | prolonge l'usage historique *presentation equivalence for plasticity*. Le qualificatif est placé en tête, comme en anglais mathématique usuel |
| G-20 | application globale de réponse \(\IWSGlobResp\) | global response map | parallèle à *response map* (historique) |
| G-21 | domaine déclaré de réalisations | declared domain of realizations | « réalisation » est rendu par *realization* dans l'usage historique |
| G-22 | non-commutativité des Kairos | non-commutativity of the Kairos events | « Kairos » est rendu par *Kairos events* dans l'usage historique |
| G-23 | régime d'extinction exacte | exact-extinction regime | usage historique (Annexe H) |
| G-24 | point de bascule | switch point | usage historique |
| G-25 | frontière relative à \(\Lambda\) ; domaine scalaire des contenus alignés | boundary relative to \(\Lambda\) ; scalar domain of aligned contents | cohérent avec G-12 |
| G-26 | composante de trace | trace component | cohérent avec G-07 |
| G-27 | horloge intermédiaire (Annexe H l. 63, état v1.0) | intermediate clock | A-CS-42 : le texte de v1.0 parle d'une horloge. Le passage à « phase intermédiaire » relève de CS4 (A-CS-33), donc de CS7b, et n'est pas anticipé |
| G-28 | espace de lecture \(\mathcal Y_{\IWSRes}\), distance déclarée | readout space, declared distance | cohérent avec G-04 |

## Règles d'emploi

- **Nombres.** L'anglais garde le point décimal (DH-04 à DH-08 de CS7.0). Les valeurs sont identiques au français.
- **Renvois en milieu de phrase.** On écrit `section~\ref`, `chapter~\ref` et `Appendix~\ref`, comme dans l'usage historique.
- **Libellés de figure cités dans les légendes.** Ils sont cités tels qu'ils figurent dans l'image (*histoires reelles*). La légende sera adaptée en CS7c avec la figure (A-CS-45).

## Précisions d'emploi (A-CS-48)

- *state--law presentation equivalence* (G-19) est un nom de relation. Il ne préjuge pas du statut conditionnel des résultats de l'Annexe K, qui reste celui du français.
- *switch point* (G-24) désigne le point de bascule. Il ne signifie pas *bifurcation point*.
- *intermediate clock* (G-27) est conservé là où la référence parle effectivement d'une horloge.
- *intermediate phase* (G-08) est introduit lors du report des corrections CS4 correspondantes (CS7b).
- L'anglais américain et les arbitrages A-CS-42 à A-CS-47 restent en vigueur.
