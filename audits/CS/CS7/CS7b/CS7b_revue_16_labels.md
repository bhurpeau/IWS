# CS7b — Revue des 16 labels introduits par CS1–CS6

Les labels viennent de `../CS7a/CS7a_inventaire_labels_CS.csv`. La revue est faite indépendamment du journal : chaque label est cherché dans les sources anglaises et dans les fichiers `main.aux` compilés (`compilation_cs7b.sh`), anglais et français 461e28e.

Colonnes :

- « défini (EN) » : fichier où le label est défini, par `\resultstep`, `\resultheading` ou `\label` ;
- « renvois EN » : nombre de `\ref` ou `\eqref` vers ce label dans l'anglais ;
- « table » : présence d'une ligne dans `TABLE_ENONCES.tex`, avec son statut ;
- « numéro / page » : valeurs anglaises, puis françaises.

| label | type | défini (EN) | renvois EN | table | numéro EN = FR | page EN / FR |
|---|---|---|---|---|---|---|
| `annexe-energie-non-vacuite` | section | Annexe B | 0 | — | B.13 = B.13 | 164 / 166 |
| `annexe-resistance-solutions-forcees` | section | Annexe D | 1 | — | D.17 = D.17 | 203 / 205 |
| `annexe-r2-monodromie-analytique` | section | Annexe E | 0 | — | E.8.12 = E.8.12 | 231 / 233 |
| `eq:annexe-G-equivalence-ancree` | équation | Annexe G | 0 | — | G.6 = G.6 | 265 / 267 |
| `annexe-L-jauges` | section | Annexe L | 0 | — | L.6 = L.6 | 318 / 320 |
| `prop:B-temoin-non-vacuite` | proposition | Annexe B, l. 1087 | 1 | PROP | B.2 = B.2 | 164 / 166 |
| `prop:D-solutions-forcees` | proposition | Annexe D, l. 1464 | 1 | PROP | D.3 = D.3 | 203 / 205 |
| `prop:E-transport-dynamique-R1` | proposition | Annexe E, l. 340 | 3 | PROP | E.2 = E.2 | 217 / 219 |
| `prop:E-gK-premiers-passages` | proposition | Annexe E, l. 980 | 6 | PROP | E.3 = E.3 | 224 / 226 |
| `prop:E-existence-cycle-R2` | proposition | Annexe E, l. 1213 | 5 | PROP | E.4 = E.4 | 226 / 228 |
| `prop:E-determinant-monodromie` | proposition | Annexe E, l. 1693 | 5 | PROP | E.6 = E.6 | 231 / 233 |
| `prop:E-decroissance-monodromie` | proposition | Annexe E, l. 1768 | 4 | PROP | E.7 = E.7 | 232 / 234 |
| `prop:G-ancree-maximalite` | proposition | Annexe G | 2 | PROP | G.3 = G.3 | 267 / 269 |
| `prop:H-compression-structurelle` | proposition | Annexe H | 2 | PROP | H.5 = H.5 | 282 / 284 |
| `prop:L-jauges-filtration` | proposition | Annexe L | 1 | PROP | L.5 = L.5 | 318 / 320 |
| `prop:t2-existence-cycle` | proposition | Partie II, l. 1132 | 1 | PROP | 23.1 = 23.1 | 66 / 67 |

**Bilan** :

- les 16 labels sont définis dans l'anglais ;
- chaque proposition est créée avant les renvois et la ligne de table qui l'emploient ;
- aucun renvoi indéfini ;
- les numéros imprimés sont identiques au français ;
- l'écart de pages, constant de 1 à 2 pages, tient à la pagination. Ce n'est pas une divergence (§8).

## Contenu vérifié par proposition

Pour chaque proposition, on a relu sur le français 461e28e :

- l'énoncé ;
- les hypothèses, avec leurs bornes et leurs cas d'égalité ;
- la conclusion ;
- la démonstration complète ;
- les remarques de portée et de limite ;
- la ligne de table.

| label | points vérifiés |
|---|---|
| `prop:B-temoin-non-vacuite` | Le témoin vaut à \(\lambda=0\), \(\gamma_1=0\), \(u_{\max}=0\). La table dit « nothing for \(\lambda=2\) or \(B>0\) ». Aucune extension au cas général. |
| `prop:D-solutions-forcees` | Existence et unicité sur tout horizon fini et sur \([a,+\infty)\), pour \(\lambda\geq0\). La démonstration passe par la réduction bidimensionnelle et Grönwall. |
| `prop:E-transport-dynamique-R1` | Transport local de \(g_c\) par R1 : stabilité et instabilité. **Rien n'est affirmé au seuil.** |
| `prop:E-gK-premiers-passages` | Caractérisations de \(g_K\) par la pression et par le premier passage. Suite de premiers passages à instants divergents. |
| `prop:E-existence-cycle-R2` | Cycle de l'interface si et seulement si \(g>g_K\) (\(g\geq0\)). **Ni unicité ni attractivité ; aucune sélection canonique** (§6, CS2). |
| `prop:E-determinant-monodromie` | Déterminant de la monodromie réduite, critère de Schur--Jury, multiplicateurs critiques. La remarque « \(\det\mathcal M<1\) is not stability » est conservée. |
| `prop:E-decroissance-monodromie` | Décroissance pré- et post-saut sous \(\rho_{\mathrm{sp}}(\mathcal M)<1\). Instabilité linéaire. |
| `prop:G-ancree-maximalite` | Points (i) à (iv) : maximalité, coïncidence, projection, inclusion stricte. La démonstration est complète. La remarque finale est conservée : trois relations distinctes, aucun nouvel opérateur de congruence. |
| `prop:H-compression-structurelle` | Quatre hypothèses, dont (E3) sous forme de réponses. Lecture terminale ou lecture de chemin compatible au suffixe. Compression **exacte**, rien sous extinction approchée. La compression sans linéarité n'est pas une compression sans hypothèse structurelle (§6, CS3). |
| `prop:L-jauges-filtration` | (i) Pseudo-ultramétrique sur \(\mathfrak X\) ; seul le quotient porte une ultramétrique. (ii) Intersection de la filtration. (iii) Profondeurs nulle et infinie. Portée : jauges sans continuité ; topologie non invariante ; une profondeur nulle n'exige pas de séparatrice de complexité nulle. |
| `prop:t2-existence-cycle` | Hypothèses \(0\leq r_\chi\leq1\), \(r_P<1\), \(g\geq0\). Le cycle existe si et seulement si \(g>g_K\). Ni unicité ni attractivité. |
