"""CS4 : corrections minimales de cohérence transversale (volume I, FR).

Chaque correction est (identifiant, fichier, ancien, nouveau). L'ancien texte
doit apparaître exactement une fois (ou la correction être déjà appliquée : nouveau texte
présent une fois, ancien absent) ; sinon rien n'est écrit. Les textes « nouveaux » sont ceux de
l'état de clôture (formulations CS4-02 et CS4-09 révisées après validation, § 3).
Usage : python3 -I cs4_corrections.py [--appliquer]
"""
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[4] / 'Volume_I'

CORRECTIONS = [
 ('CS4-01', 'IWS_PART_I.tex',
  r"La table des énoncés applique cette taxonomie aux énoncés numérotés des annexes.",
  r"La table des énoncés applique cette taxonomie aux énoncés numérotés des trois tomes et des annexes."),
 ('CS4-02', 'IWS_PART_I.tex',
  r"\cite{sontag1989smooth}. Les états restent bornés.",
  r"\cite{sontag1989smooth}. Le long du flot, l'état reste ainsi contrôlé par sa valeur initiale et par la taille de l'entrée. Les sauts peuvent toutefois accroître l'énergie ; la bornitude du système hybride complet relève du résultat conditionnel de l'Annexe~\ref{annexe-energie-flots-sauts}, dont les hypothèses admettent un forçage non nul, mais dont la non-vacuité n'est établie par un témoin qu'en l'absence de forçage."),
 ('CS4-03', 'IWS_PART_I.tex',
  r"""  La dynamique continue possède une solution unique au sens de Carathéodory.
""",
  r"""  La dynamique continue possède une solution unique au sens de Carathéodory ; avec \(r_P<1\), les sauts ne s'accumulent pas en temps fini, et l'exécution hybride est unique pour tout temps continu positif (Proposition~\ref{prop:t1-absence-zenon}).
"""),
 ('CS4-04', 'IWS_PART_II.tex',
  r"""Cette réduction est exacte tant que la trajectoire reste sur la
diagonale.""",
  r"""Cette réduction est exacte tant que la trajectoire reste sur la
diagonale (Annexe~\ref{annexe-reduction-homogene-paysage},
section~\ref{annexe-reduction-scalaire-tome-ii})."""),
 ('CS4-05', 'IWS_PART_II.tex',
  r"""est le seuil auquel la branche résistante perd sa stabilité. Il ne""",
  r"""est le seuil auquel la branche résistante perd sa stabilité. Cette
valeur est celle du balayage historique ; la racine de la condition
spectrale, recalculée aux paramètres de référence, vaut \(0{,}12856\)
(Annexe~\ref{annexe-methodes-validations-numeriques},
section~\ref{annexe-num-continuation-resistance}). Il ne"""),
 ('CS4-06', 'IWS_PART_II.tex',
  r"""Le couplage aligné stabilise donc les états actifs communs dans ce
sous-espace.""",
  r"""Le couplage aligné élargit donc, dans ce sous-espace, le domaine
d'existence des états actifs communs ; leur stabilité n'est pas
examinée par ce calcul."""),
 ('CS4-07', 'IWS_PART_II.tex',
  r"""Les valeurs prédites et mesurées concordent à environ \(10^{-4}\) sur
les quatre intensités testées.""",
  r"""Les valeurs prédites et mesurées concordent à \(10^{-4}\) près sur
trois des quatre intensités testées, et à \(5\cdot10^{-4}\) près sur la
plus faible (Annexe~\ref{annexe-interfaces-r1-r2},
section~\ref{annexe-r2-verification-moyenne})."""),
 ('CS4-08', 'IWS_PART_II.tex',
  r"""Nous parlerons ici d'\textbf{inhibition directionnelle} plutôt que""",
  r"""L'inhibition repose sur l'écart \(1/12<2/12\), soit une seule durée
appropriante sur douze valeurs testées ; elle décrit le résultat de ce
protocole et n'est assortie d'aucune estimation de robustesse.

Nous parlerons ici d'\textbf{inhibition directionnelle} plutôt que"""),
 ('CS4-09', 'IWS_PART_II.tex',
  r"""Les protocoles numériques soutenant les valeurs \textnormal{[PROP-NUM]}""",
  r"""Ces douze points n'ont pas le même statut. Selon la table des énoncés,
les points~1, 2 et~6 sont démontrés ou relèvent d'une définition ; les
points~3, 4, 7 et~8 associent un résultat analytique à des localisations
ou à des valeurs numériques ; les points~5 et~9 à~12 reposent sur des
protocoles numériques déclarés. Pour le point~8, l'existence d'une
activité événementielle soutenue et celle d'un cycle de l'interface si
et seulement si \(g>g_K\), ainsi que le critère de stabilité linéaire du
repos périodique dans la réduction, sont démontrées ; la localisation
numérique des seuils \(g_F\) et \(g_{\mathrm{app}}^{R2}\), l'attractivité
observée du cycle et les résultats d'appropriation sont numériques.

Les protocoles numériques soutenant les valeurs \textnormal{[PROP-NUM]}"""),
 ('CS4-10', 'IWS_PART_III.tex',
  r"""Deux histoires qui conduisent à l'extinction exacte avec le même contenu, suivies d'une regraine commune, ont la même réponse à toute sonde de la classe déclarée dès que""",
  r"""Deux histoires qui conduisent à l'extinction exacte avec le même contenu, suivies d'une regraine commune, ont la même réponse à toute sonde de la classe déclarée, pour une lecture terminale ou pour la lecture ancrée d'une lecture de chemin compatible au suffixe, dès que"""),
 # A-CS-32 — g_K selon le paramétrage P4 (w = 0,98006) : 0,03607467 ; 0,03608 réservé aux scripts historiques
 ('CS4-11', 'Annexes/IWS_ANNEXE_E.tex',
  r"""\boxed{
g_K=0{,}03608.
}
\]""",
  r"""\boxed{
g_K=0{,}03607.
}
\]

Cette valeur correspond à \(w=0{,}98006\), paramétrage du protocole de
référence de l'Annexe~\ref{annexe-methodes-validations-numeriques} ; la
même formule donne \(0{,}03608\) avec la valeur \(w=\tanh(2{,}2959)\)
des scripts historiques."""),
 ('CS4-12', 'Annexes/IWS_ANNEXE_E.tex',
  r"""valeur \(g_K=0{,}03608\) n'est qu'une évaluation""",
  r"""valeur \(g_K=0{,}03607\) n'est qu'une évaluation"""),
 ('CS4-13', 'Annexes/IWS_ANNEXE_E.tex',
  r"""&
0{,}03608
&""",
  r"""&
0{,}03607
&"""),
 ('CS4-14', 'Annexes/IWS_ANNEXE_F.tex',
  r"""\(0{,}03607\) avec \(0{,}98006\), \(0{,}03608\) avec la valeur des
scripts.""",
  r"""\(0{,}03607\) avec \(0{,}98006\), valeur retenue pour les résultats
consolidés, \(0{,}03608\) avec la valeur des scripts, conservée pour la
description des expériences historiques."""),
 ('CS4-15', 'Annexes/IWS_ANNEXE_F.tex',
  r"""g_K=0{,}03608
\]""",
  r"""g_K=0{,}03607
\]"""),
 ('CS4-16', 'IWS_PART_II.tex',
  r"""\(g_K\) & 0,03608 &""",
  r"""\(g_K\) & 0,03607 &"""),
 # A-CS-33 — θ phase intermédiaire (H–K) distincte de la composante de trace θ (Tome II, C–F)
 ('CS4-17', 'IWS_PART_III.tex',
  r"""  un épisode modifie le bassin ou l'organisation depuis lesquels les épisodes suivants seront reçus (le bassin autonome atteint et l'accessibilité des réponses futures).
\end{itemize}
""",
  r"""  un épisode modifie le bassin ou l'organisation depuis lesquels les épisodes suivants seront reçus (le bassin autonome atteint et l'accessibilité des réponses futures).
\end{itemize}

Dans ce tome, comme dans les Annexes~\ref{annexe-reduction-contenu-survivant} à~\ref{annexe-equivalence-presentation-plasticite}, $\theta$ désigne la phase intermédiaire du modèle canonique, que ces annexes appellent aussi horloge intermédiaire : une variable dotée de sa propre échelle de temps, éteinte au repos, et non une paramétrisation monotone du temps ou de l'histoire. Elle partage sa notation avec la composante de trace $\theta$ du Tome~II et des Annexes~\ref{annexe-reduction-homogene-paysage} à~\ref{annexe-methodes-validations-numeriques}. L'identité des deux objets n'est pas établie dans ce volume ; la proximité de leurs échelles de temps ne suffit pas à l'établir, et tout rapprochement entre elles reste illustratif.
"""),
 ('CS4-18', 'IWS_PART_III.tex',
  r"""  de l'horloge interne $\theta$ ;""",
  r"""  de la phase intermédiaire $\theta$ ;"""),
]

def main(appliquer):
    textes = {}
    ok = True
    for cid, f, a, n in CORRECTIONS:
        t = textes.setdefault(f, (RACINE / f).read_text(encoding='utf-8'))
        c = t.count(a)
        if t.count(n) == 1 and (c == 0 or a in n):
            print(f'{cid} {f}: déjà appliquée'); continue
        if c != 1:
            print(f'{cid} {f}: {c} occurrence(s) — ÉCHEC'); ok = False; continue
        textes[f] = t.replace(a, n)
        print(f'{cid} {f}: ok')
    if ok and appliquer:
        for f, t in textes.items():
            (RACINE / f).write_text(t, encoding='utf-8')
        print('écrit')
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main('--appliquer' in sys.argv))
