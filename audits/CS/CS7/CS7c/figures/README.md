# CS7c.3 — Traçabilité des figures scientifiques anglaises (A-CS-45, DH-13)

Aucune simulation n'a été lancée et aucun dépôt historique de calcul n'a été modifié (`IWS_1` lu à `4240233`, arbre propre).
Les cinq originaux restent en place, octet pour octet, dans `Volume_I/fig/scientifiques/` et `Volume_I/_EN_/fig/scientifiques/`,
avec les empreintes du manifeste G0 (`audits/G0/G0_09_final_manifest.md`, l. 72–76). Les versions anglaises sont de nouveaux
fichiers dans `Volume_I/_EN_/fig/scientifiques/en/` ; seuls les `\includegraphics` de l'anglais pointent vers eux.

## Méthodes

| figure | lieu | méthode | données |
|---|---|---|---|
| `figure_trois_seuils.pdf` | Partie II, `fig:t2-trois-seuils` | A : retrait des blocs de texte français du flux PDF original, libellés anglais composés par-dessus | flux original conservé hors des 6 blocs retirés |
| `figure_duree_appropriation.pdf` | Partie II, `fig:t2-duree-appropriation` | A (4 blocs : légende ×2, axe x, axe y) | idem |
| `figure_separabilite_budgets.png` | Partie III, `fig:t3-separabilite-budgets` | B : nouveau rendu par le code de tracé historique (`fiii3_stabilite.py`) sur les données archivées `fiii3_report.json` | identiques |
| `figure_frontiere_reponse.png` | Partie III, `fig:t3-frontiere-reponse` | B (`fiii9_frontiere.py`, `fiii9_report.json`) | identiques |
| `figure_raccord_frontiere.png` | Partie III, `fig:t3-raccord-frontiere` | B (`fiii10_raccord.py`, `fiii10_report.json`) | identiques |

**A (Tome II).** Ni script ni données de ces deux figures ne sont archivés (CS5 : `fii01_report.json` jamais versionné) ;
un nouveau rendu est donc exclu. `cs7c_figures_II.py` décompresse le flux de contenu, retire exactement les blocs
`q … cm BT … ET Q` qui portent le texte français (liste dans `tome_II/*_blocs_retires.txt`), réécrit le PDF (table xref
recalculée, `tome_II/*_sans_texte_fr.pdf`), puis compose les libellés anglais en DejaVu Sans (police des originaux), même
corps, même ligne de base, même ancrage, dans un document `standalone` (`tome_II/*_en.tex`), en unités bp. Les symboles
mathématiques non traduits (\(g_c=0.0327\), \(g_{\mathrm{ign}}\simeq0.0556\), \(g_H=0.1285\), \(g_c<g_{\mathrm{ign}}<g_H\), \(g\), graduations) restent ceux de l'original.

**B (Tome III).** `cs7c_figures_III.py` recopie à l'identique le code de tracé des trois scripts historiques et ne change
que les chaînes de libellés (dictionnaires FR / EN). Critère de fidélité : le rendu FR (matplotlib 3.10.9) est identique
**pixel pour pixel** (RGBA) aux trois PNG originaux ; le rendu EN ne diffère donc que par le texte.

## Libellés

Les libellés français des PNG historiques sont écrits sans accents ; ils sont cités tels quels.

| figure | français | anglais |
|---|---|---|
| trois seuils | repos stable ; résistance ; capture possible / selon le protocole ; branche résistante / instable | stable rest ; resistance ; capture possible / depending on the protocol ; resistant branch / unstable |
| durée | prédiction linéarisée ; dyade complète ; durée critique T*(g) ; intensité g | linearized prediction ; complete dyad ; critical duration T*(g) ; intensity g |
| séparabilité | contenu mnesique s (le long de u₁) ; titre F-III.3 « partition de la droite des contenus par budget … » | mnesic content s (along u₁) ; partition of the content line by history budget (classes = intervals; ticks = thresholds b_H) |
| frontière | branche inferieure / superieure (fibre bornee) ; histoires reelles (F-III.6, D≥15) ; frontiere en s ; titre F-III.9 « trois sections de la frontiere d'appropriation Σ_P (sonde 80) » | lower / upper branch (bounded fiber) ; real histories (F-III.6, D≥15) ; boundary in s ; three sections of the appropriation boundary Σ_P (probe 80) |
| raccord | bord noir = approprie ; plafond s_c^+ (pli C) ; fermeture de bande (candidat fronce, C) ; ligne morte (C) ; raccords K (flanc droit) ; titre F-III.10 « la region de reorganisation : calendrier n … » | black border = appropriated ; ceiling s_c^+ (fold C) ; band closure (cusp candidate, C) ; dead line (C) ; K junctions (right flank) ; the reorganization region: schedule n (color) and outcome (border) / do the sheets of Σ_P join the cell boundaries? |

Les termes suivent le corps anglais (*resistant branch*, *stable rest*, *complete dyad*, *linearized prediction*, *critical duration*, *mnesic content*, *schedule*, *ceiling*).
La légende de `fig:t3-frontiere-reponse`, qui cite le libellé interne, passe de *histoires reelles* à *real histories* (CS7c-F-06).
Distinctions CS5 vérifiées : \(g_{\mathrm{ign}}\) reste « capture possible *selon le protocole* » ; aucune figure n'emploie \(g_F\) ; « prédiction linéarisée » / « dyade complète » restent distincts.

## Contrôles (`cs7c_ctrl_figures.py`, sortie `cs7c_figures_controle.txt`)

- originaux : empreintes G0 vérifiées ;
- Tome III : rendu FR identique pixel pour pixel aux trois originaux ;
- Tome II : rasters 300 dpi de l'original et du PDF réduit : **0 pixel modifié hors des boîtes des mots français retirés** (pdftotext -bbox, marge 1 pt) ; taille de page conservée (écart < 0,01 pt) ;
- reproductibilité : deux exécutions complètes de `cs7c_figures.sh` donnent les mêmes cinq fichiers anglais (sha256).

## Contrôle final des PDF anglais définitifs (A-CS-57)

Ce contrôle porte sur les PDF anglais **après** pose des libellés. Il est distinct du contrôle (b) ci-dessus, qui porte sur les
PDF intermédiaires privés du texte français.

| vérification | trois seuils | durée critique |
|---|---|---|
| occultation des courbes et modification du dessin : pixels d'encre du PDF réduit changés par les libellés (300 dpi) | 0 | 0 |
| graduations et annotations mathématiques de l'original présentes à la même position (pdftotext -bbox, 0,05 pt) | 20/20 | 10/10 |
| chevauchement entre libellés anglais | aucun | aucun |
| distance minimale entre libellés anglais et dessin | > 2,9 pt | > 2,9 pt |
| examen visuel (220 et 160 dpi) | lisible, aucun recouvrement | lisible, aucun recouvrement |

Les annotations \(g_c=0.0327\), \(g_{\mathrm{ign}}\simeq0.0556\), \(g_H=0.1285\), qui touchent les traits verticaux, sont celles de
l'original (dessin matplotlib historique), non modifiées. **Les expériences numériques du Tome II n'ont pas été reproduites** :
seule la couche textuelle a été remplacée.

## Rejouer

```
sh audits/CS/CS7/CS7c/figures/cs7c_figures.sh CHEMIN_IWS_1 PYTHON_AVEC_MATPLOTLIB_3.10.9 REPERTOIRE_TEMPORAIRE
```
(depuis la racine du dépôt ; `SOURCE_DATE_EPOCH` du commit `ae032a1`.)

## Empreintes des fichiers anglais (sha256)

```
ffc75d078e793bdf137f97817b5d0dbd2c0089c3390e47283293a804220209bc  en/figure_duree_appropriation.pdf
19b476ed995c0b92796310f3a63ed97af07e8d88be92f866f524f700d76cc0c8  en/figure_frontiere_reponse.png
65d74da371c43e8a68d570d0e3bcdf83dbdd231a7cb5879bf315a1ef3e91163b  en/figure_raccord_frontiere.png
d6fafb2038b09d38449df0d6f740ec08096404ed0be8fd708e775acdd644844f  en/figure_separabilite_budgets.png
1a36cdcde9cff42fd90ce84ebe328bffb38d202fe2de9d65a45600e5003421e7  en/figure_trois_seuils.pdf
```

**Limite.** La méthode A garantit l'identité du dessin hors texte, pas l'identité typographique des libellés : DejaVu Sans
composé par pdfTeX remplace le Type 3 DejaVu de matplotlib, même police et même corps. Le contrôle visuel a été fait sur
les rendus à 150 et 300 dpi.
